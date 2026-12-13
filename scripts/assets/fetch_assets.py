#!/usr/bin/env python3
"""Fetch exact, SHA-256-pinned assets under the approved commercial-use policy."""
import argparse
import hashlib
import json
import shutil
import sys
import tempfile
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[2]
MAX_DOWNLOAD = 1024 * 1024 * 1024
MAX_UNPACKED = 2 * 1024 * 1024 * 1024
MAX_FILES = 20000
CHUNK = 1024 * 1024
ACCEPTED_LICENSES = {
    "CC0-1.0", "CC-BY-4.0", "MIT", "Apache-2.0",
    "BSD-2-Clause", "BSD-3-Clause"
}

class AssetError(Exception):
    pass

def safe_relative(value, label):
    if not isinstance(value, str) or not value.strip():
        raise AssetError("Missing path: " + label)
    normalized = value.replace(chr(92), "/")
    path = PurePosixPath(normalized)
    if path.is_absolute() or not path.parts or any(p in ("", ".", "..") for p in path.parts):
        raise AssetError("Unsafe relative path: " + label)
    if ":" in normalized:
        raise AssetError("Colon is not allowed in path: " + label)
    return Path(*path.parts)

def validate_manifest(data):
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise AssetError("Manifest schema_version must be 1")
    policy = data.get("policy", {})
    accepted = policy.get("accepted_licenses")
    if not isinstance(accepted, list) or not accepted or set(accepted) - ACCEPTED_LICENSES:
        raise AssetError("Manifest requests a licence outside the approved commercial-use allowlist")
    assets = data.get("assets")
    if not isinstance(assets, list):
        raise AssetError("Manifest assets must be a list")
    seen = set()
    for index, item in enumerate(assets):
        label = "assets[" + str(index) + "]"
        if not isinstance(item, dict):
            raise AssetError(label + " must be an object")
        for field in ("id", "name", "category", "source_url", "source_page",
                      "license_url", "author", "filename", "sha256", "destination"):
            if not isinstance(item.get(field), str) or not item[field].strip():
                raise AssetError("Missing field " + label + "." + field)
        if item["id"] in seen:
            raise AssetError("Duplicate asset id: " + item["id"])
        seen.add(item["id"])
        license_id = item.get("license_id")
        if license_id not in ACCEPTED_LICENSES or license_id not in accepted:
            raise AssetError(item["id"] + ": licence is not in the approved manifest allowlist")
        for field in ("commercial_use", "redistribution_allowed", "modification_allowed"):
            if item.get(field) is not True:
                raise AssetError(item["id"] + ": " + field + " must be explicitly verified true")
        if not isinstance(item.get("attribution_required"), bool):
            raise AssetError(item["id"] + ": attribution_required must be explicitly recorded")
        if item["attribution_required"] and not str(item.get("attribution_text", "")).strip():
            raise AssetError(item["id"] + ": required attribution_text is missing")
        digest = item["sha256"].lower()
        if len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest):
            raise AssetError(item["id"] + ": invalid SHA-256")
        parsed = urllib.parse.urlparse(item["source_url"])
        if parsed.scheme != "https" or not parsed.hostname:
            raise AssetError(item["id"] + ": source URL must use HTTPS")
        hosts = item.get("allowed_hosts")
        if not isinstance(hosts, list) or not hosts:
            raise AssetError(item["id"] + ": allowed_hosts must be a non-empty list")
        allowed = {str(host).lower().strip() for host in hosts}
        if parsed.hostname.lower() not in allowed:
            raise AssetError(item["id"] + ": source host is not allowlisted")
        if item.get("archive_format") not in ("zip", "file"):
            raise AssetError(item["id"] + ": archive_format must be zip or file")
        safe_relative(item["destination"], "destination")
        if item["archive_format"] == "file":
            safe_relative(item["filename"], "filename")
        for key, maximum in (("max_download_bytes", MAX_DOWNLOAD), ("max_unpacked_bytes", MAX_UNPACKED)):
            value = item.get(key, maximum)
            if not isinstance(value, int) or value < 1 or value > maximum:
                raise AssetError(item["id"] + ": invalid " + key)
    return assets

class AllowlistRedirect(urllib.request.HTTPRedirectHandler):
    def __init__(self, hosts):
        super().__init__()
        self.hosts = hosts

    def redirect_request(self, request, response, code, message, headers, new_url):
        parsed = urllib.parse.urlparse(new_url)
        if parsed.scheme != "https" or not parsed.hostname or parsed.hostname.lower() not in self.hosts:
            raise AssetError("Redirect target is not an allowlisted HTTPS host: " + new_url)
        return super().redirect_request(request, response, code, message, headers, new_url)


def download(item, target):
    allowed = {str(host).lower().strip() for host in item["allowed_hosts"]}
    request = urllib.request.Request(item["source_url"], headers={
        "User-Agent": "PROJECT-CODEX-AssetPipeline/1.0",
        "Accept": "*/*"
    })
    digest = hashlib.sha256()
    total = 0
    limit = item.get("max_download_bytes", MAX_DOWNLOAD)
    target.parent.mkdir(parents=True, exist_ok=True)
    opener = urllib.request.build_opener(AllowlistRedirect(allowed))
    with opener.open(request, timeout=60) as response:
        final = urllib.parse.urlparse(response.geturl())
        if final.scheme != "https" or not final.hostname or final.hostname.lower() not in allowed:
            raise AssetError(item["id"] + ": redirected host is not allowlisted")
        length = response.headers.get("Content-Length")
        if length and int(length) > limit:
            raise AssetError(item["id"] + ": declared download exceeds size limit")
        with target.open("wb") as output:
            while True:
                chunk = response.read(CHUNK)
                if not chunk:
                    break
                total += len(chunk)
                if total > limit:
                    raise AssetError(item["id"] + ": download exceeds size limit")
                digest.update(chunk)
                output.write(chunk)
    actual = digest.hexdigest()
    if actual != item["sha256"].lower():
        target.unlink(missing_ok=True)
        raise AssetError(item["id"] + ": SHA-256 mismatch; received " + actual)
    return actual

def extract_zip(archive, destination, limit):
    destination.mkdir(parents=True, exist_ok=True)
    root = destination.resolve()
    total = 0
    count = 0
    with zipfile.ZipFile(archive) as bundle:
        entries = bundle.infolist()
        if len(entries) > MAX_FILES:
            raise AssetError("Archive contains too many entries")
        for entry in entries:
            name = entry.filename.replace(chr(92), "/")
            rel = PurePosixPath(name)
            if rel.is_absolute() or any(p in ("", ".", "..") for p in rel.parts):
                if entry.is_dir() and name.endswith("/"):
                    continue
                raise AssetError("Unsafe archive path: " + name)
            mode = (entry.external_attr >> 16) & 0o170000
            if mode == 0o120000:
                raise AssetError("Archive symlink rejected: " + name)
            if entry.is_dir():
                continue
            count += 1
            total += entry.file_size
            if count > MAX_FILES or total > limit:
                raise AssetError("Archive extraction limit exceeded")
            if entry.file_size and not entry.compress_size:
                raise AssetError("Suspicious archive member: " + name)
            if entry.compress_size and entry.file_size / entry.compress_size > 1000:
                raise AssetError("Suspicious compression ratio: " + name)
            output = (destination / Path(*rel.parts)).resolve()
            if root not in output.parents:
                raise AssetError("Archive path escapes destination: " + name)
            output.parent.mkdir(parents=True, exist_ok=True)
            with bundle.open(entry) as source, output.open("wb") as target:
                shutil.copyfileobj(source, target, CHUNK)

def validate_gltf_tree(root):
    """Reject incomplete glTF downloads whose external buffers/textures are absent."""
    candidates = list(root.rglob("*.gltf")) + list(root.rglob("*.glb"))
    if not candidates:
        raise AssetError("Selected model download contains no .gltf or .glb model")
    for model in candidates:
        if model.suffix.lower() == ".glb":
            with model.open("rb") as source:
                header = source.read(12)
            if len(header) != 12 or header[:4] != b"glTF":
                raise AssetError("Invalid GLB header: " + str(model))
            version = int.from_bytes(header[4:8], "little")
            declared_length = int.from_bytes(header[8:12], "little")
            if version != 2 or declared_length != model.stat().st_size:
                raise AssetError("Invalid GLB version or length: " + str(model))
            continue
        try:
            document = json.loads(model.read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            raise AssetError("Invalid glTF JSON: " + str(model)) from error
        references = []
        references.extend(item.get("uri") for item in document.get("buffers", []) if isinstance(item, dict))
        references.extend(item.get("uri") for item in document.get("images", []) if isinstance(item, dict))
        for uri in references:
            if not uri or uri.startswith("data:"):
                continue
            parsed = urllib.parse.urlparse(uri)
            if parsed.scheme or parsed.netloc or parsed.path.startswith(("/", "\\\\")):
                raise AssetError("External or absolute glTF dependency rejected: " + uri)
            dependency = (model.parent / Path(urllib.parse.unquote(parsed.path))).resolve()
            if root.resolve() not in dependency.parents and dependency != root.resolve():
                raise AssetError("glTF dependency escapes asset directory: " + uri)
            if not dependency.is_file():
                raise AssetError("Missing glTF dependency: " + uri + " referenced by " + str(model))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, default=ROOT / "assets" / "manifest.json")
    parser.add_argument("--output", type=Path, default=ROOT / "asset-staging")
    parser.add_argument("--validate-only", action="store_true")
    parser.add_argument("--cache-dir", type=Path, default=None,
                        help="Reuse verified pre-downloaded archives from this directory")
    args = parser.parse_args()
    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
        assets = validate_manifest(data)
        print("Manifest valid: " + str(len(assets)) + " commercially eligible approved entries.")
        if args.validate_only:
            return 0
        if not assets:
            print("No assets selected yet.")
            return 0
        args.output.mkdir(parents=True, exist_ok=True)
        records = []
        for item in assets:
            destination = args.output / safe_relative(item["destination"], "destination")
            if destination.exists():
                raise AssetError(item["id"] + ": refusing to overwrite existing destination")
            cached = None
            if args.cache_dir is not None and item.get("polyhaven_asset_id"):
                suffix = Path(item["filename"]).suffix.lower()
                cached = args.cache_dir / (item["polyhaven_asset_id"] + suffix)
            if cached is not None and cached.is_file():
                digest = hashlib.sha256()
                with cached.open("rb") as source:
                    for chunk in iter(lambda: source.read(CHUNK), b""):
                        digest.update(chunk)
                checksum = digest.hexdigest()
                if checksum != item["sha256"].lower():
                    raise AssetError(item["id"] + ": cached archive SHA-256 mismatch")
                archive = cached
            else:
                temporary = tempfile.TemporaryDirectory()
                archive = Path(temporary.name) / "download"
                checksum = download(item, archive)
            try:
                if item["archive_format"] == "zip":
                    extract_zip(archive, destination, item.get("max_unpacked_bytes", MAX_UNPACKED))
                else:
                    destination.mkdir(parents=True, exist_ok=True)
                    target = destination / safe_relative(item["filename"], "filename")
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(archive, target)
                if item.get("polyhaven_asset_id"):
                    validate_gltf_tree(destination)
                    total_bytes = sum(path.stat().st_size for path in destination.rglob("*") if path.is_file())
                    print("Validated complete glTF model " + item["polyhaven_asset_id"] +
                          ": " + str(total_bytes) + " extracted bytes")
            finally:
                if cached is None:
                    temporary.cleanup()
            record = {key: item.get(key) for key in (
                "id", "name", "category", "author", "source_page",
                "license_id", "license_url", "commercial_use",
                "redistribution_allowed", "modification_allowed",
                "attribution_required", "attribution_text", "sha256",
                "polyhaven_asset_id", "polyhaven_file_variant",
                "polyhaven_file_size", "polyhaven_md5", "polyhaven_dependencies"
            )}
            (destination / "ASSET_SOURCE.json").write_text(
                json.dumps(record, indent=2) + "\n", encoding="utf-8"
            )
            records.append(record)
            print("Fetched and verified " + item["id"] + " (" + checksum + ")")
        lines = [
            "# PROJECT CODEX — Third-party asset register", "",
            "| Asset | Category | Author | Source | Licence | Attribution | SHA-256 |",
            "|---|---|---|---|---|---|---|"
        ]
        for record in records:
            lines.append(
                "| " + record["name"] + " | " + record["category"] + " | " +
                record["author"] + " | [source](" + record["source_page"] +
                ") | [" + record["license_id"] + "](" + record["license_url"] +
                ") | " + ("Required: " + record["attribution_text"] if record["attribution_required"] else "No") +
                " | `" + record["sha256"] + "` |"
            )
        (args.output / "THIRD_PARTY_ASSETS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        return 0
    except (AssetError, OSError, ValueError, KeyError, zipfile.BadZipFile) as error:
        print("ASSET PIPELINE ERROR: " + str(error), file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
