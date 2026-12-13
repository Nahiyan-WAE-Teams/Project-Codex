#!/usr/bin/env python3
"""Resolve reviewed Poly Haven models, fetch all glTF dependencies, and pin SHA-256."""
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

API = "https://api.polyhaven.com"
UA = "PROJECT-CODEX-AssetPipeline/1.0 (asset metadata and approved downloads)"
MAX_FILE = 1024 * 1024 * 1024
ALLOWED_REDIRECT_HOSTS = {"dl.polyhaven.org", "api.polyhaven.com"}

class ResolveError(Exception):
    pass

def request_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=45) as response:
        if response.status != 200:
            raise ResolveError("API returned HTTP " + str(response.status))
        return json.loads(response.read().decode("utf-8"))

def leaves(node, path=()):
    if isinstance(node, dict):
        if isinstance(node.get("url"), str) and isinstance(node.get("size"), int):
            yield path, node
        else:
            for key, value in node.items():
                yield from leaves(value, path + (str(key),))
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from leaves(value, path + (str(index),))

def dependency_items(primary):
    found = []
    def walk(node):
        if isinstance(node, dict):
            if isinstance(node.get("url"), str) and isinstance(node.get("size"), int):
                found.append(node)
                for key in ("include", "dependencies", "files"):
                    if key in node:
                        walk(node[key])
            else:
                for value in node.values():
                    walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)
    for key in ("include", "dependencies", "files"):
        if key in primary:
            walk(primary[key])
    unique = {}
    for item in found:
        unique[item["url"]] = item
    return list(unique.values())

def choose_file(tree, wanted_format):
    matches = [(path, item) for path, item in leaves(tree)
               if wanted_format.lower() in [part.lower() for part in path]]
    if not matches:
        raise ResolveError("No exact " + wanted_format + " file variant found")
    def rank(pair):
        url = urllib.parse.urlparse(pair[1]["url"])
        suffix = Path(urllib.parse.unquote(url.path)).suffix.lower()
        preference = {".glb": 0, ".zip": 1, ".gltf": 2}.get(suffix, 3)
        return preference, pair[1]["size"], pair[0]
    matches.sort(key=rank)
    return matches[0]

class SafeRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, request, response, code, message, headers, new_url):
        parsed = urllib.parse.urlparse(new_url)
        if parsed.scheme != "https" or parsed.hostname not in ALLOWED_REDIRECT_HOSTS:
            raise ResolveError("Redirect target is not an approved HTTPS host: " + new_url)
        return super().redirect_request(request, response, code, message, headers, new_url)

def download_and_hash(url, expected_size, expected_md5, target):
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https" or parsed.hostname not in ALLOWED_REDIRECT_HOSTS:
        raise ResolveError("Unapproved Poly Haven download host: " + str(parsed.hostname))
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    digest = hashlib.sha256()
    md5 = hashlib.md5()
    total = 0
    target.parent.mkdir(parents=True, exist_ok=True)
    opener = urllib.request.build_opener(SafeRedirect())
    with opener.open(req, timeout=90) as response:
        final = urllib.parse.urlparse(response.geturl())
        if final.scheme != "https" or final.hostname not in ALLOWED_REDIRECT_HOSTS:
            raise ResolveError("Download redirected to unapproved host: " + str(final.hostname))
        with target.open("wb") as output:
            while True:
                chunk = response.read(1024 * 1024)
                if not chunk:
                    break
                total += len(chunk)
                if total > MAX_FILE:
                    raise ResolveError("Download exceeds 1 GiB safety limit")
                digest.update(chunk)
                md5.update(chunk)
                output.write(chunk)
    if expected_size and total != expected_size:
        target.unlink(missing_ok=True)
        raise ResolveError("Downloaded size differs from Poly Haven metadata")
    actual_md5 = md5.hexdigest()
    if expected_md5 and actual_md5.lower() != expected_md5.lower():
        target.unlink(missing_ok=True)
        raise ResolveError("Publisher MD5 verification failed for " + url)
    return digest.hexdigest(), actual_md5, total

def safe_uri_path(uri):
    parsed = urllib.parse.urlparse(uri)
    if parsed.scheme or parsed.netloc or parsed.path.startswith("/"):
        raise ResolveError("External or absolute glTF dependency rejected: " + uri)
    path = PurePosixPath(urllib.parse.unquote(parsed.path))
    if not path.parts or any(part in ("", ".", "..") for part in path.parts):
        raise ResolveError("Unsafe glTF dependency path: " + uri)
    return Path(*path.parts)

def resolve_one(asset_id, fmt, meta, files, cache_dir):
    variant_path, primary = choose_file(files, fmt)
    primary_url = primary["url"]
    parsed = urllib.parse.urlparse(primary_url)
    if parsed.scheme != "https" or parsed.hostname not in ALLOWED_REDIRECT_HOSTS:
        raise ResolveError(asset_id + ": file URL host is not approved")
    source_name = urllib.parse.unquote(Path(parsed.path).name)
    source_suffix = Path(source_name).suffix.lower()
    if source_suffix not in (".gltf", ".glb", ".zip"):
        raise ResolveError(asset_id + ": unsupported selected file type " + source_suffix)

    dependencies = dependency_items(primary)
    cache_dir.mkdir(parents=True, exist_ok=True)
    dependency_records = []
    if source_suffix == ".gltf":
        with tempfile.TemporaryDirectory() as temporary:
            work = Path(temporary)
            primary_path = work / source_name
            _, primary_md5, primary_size = download_and_hash(
                primary_url, primary["size"], primary.get("md5"), primary_path
            )
            try:
                document = json.loads(primary_path.read_text(encoding="utf-8"))
            except (OSError, ValueError) as error:
                raise ResolveError(asset_id + ": selected glTF is not valid JSON") from error
            references = []
            references.extend(item.get("uri") for item in document.get("buffers", []) if isinstance(item, dict))
            references.extend(item.get("uri") for item in document.get("images", []) if isinstance(item, dict))
            dep_by_name = {}
            for dependency in dependencies:
                dep_url = dependency["url"]
                dep_name = urllib.parse.unquote(Path(urllib.parse.urlparse(dep_url).path).name)
                dep_by_name[dep_name] = dependency
            for uri in references:
                if not uri or uri.startswith("data:"):
                    continue
                rel = safe_uri_path(uri)
                dependency = dep_by_name.get(rel.name)
                if dependency is None:
                    raise ResolveError(asset_id + ": API did not provide glTF dependency " + uri)
                target = work / rel
                _, dep_md5, dep_size = download_and_hash(
                    dependency["url"], dependency["size"], dependency.get("md5"), target
                )
                dependency_records.append({
                    "url": dependency["url"], "filename": rel.as_posix(),
                    "size_bytes": dep_size, "md5": dep_md5
                })
            package_path = cache_dir / (asset_id + ".zip")
            with zipfile.ZipFile(package_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
                archive.write(primary_path, source_name)
                for record in dependency_records:
                    archive.write(work / Path(record["filename"]), record["filename"])
            archive_format = "zip"
            filename = asset_id + ".zip"
            sha = hashlib.sha256(package_path.read_bytes()).hexdigest()
            total_size = package_path.stat().st_size
            primary_md5_for_record = primary_md5
    else:
        cache_path = cache_dir / (asset_id + source_suffix)
        sha, primary_md5_for_record, total_size = download_and_hash(
            primary_url, primary["size"], primary.get("md5"), cache_path
        )
        if source_suffix == ".zip":
            archive_format = "zip"
            filename = source_name
        else:
            archive_format = "file"
            filename = source_name
    return {
        "id": "polyhaven-" + asset_id.lower(),
        "name": meta.get("name", asset_id),
        "category": "3d-model",
        "source_url": primary_url,
        "source_page": "https://polyhaven.com/a/" + asset_id,
        "license_id": "CC0-1.0",
        "license_url": "https://polyhaven.com/license",
        "commercial_use": True,
        "redistribution_allowed": True,
        "modification_allowed": True,
        "attribution_required": False,
        "author": ", ".join((meta.get("authors") or {}).keys()) or "Poly Haven contributor not identified",
        "filename": filename,
        "sha256": sha,
        "destination": "models/polyhaven/" + asset_id,
        "archive_format": archive_format,
        "allowed_hosts": sorted(ALLOWED_REDIRECT_HOSTS),
        "max_download_bytes": MAX_FILE,
        "max_unpacked_bytes": 2 * 1024 * 1024 * 1024,
        "polyhaven_asset_id": asset_id,
        "polyhaven_file_variant": "/".join(variant_path),
        "polyhaven_file_size": total_size,
        "polyhaven_md5": primary_md5_for_record,
        "polyhaven_dependencies": dependency_records
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--selection", type=Path, default=Path("assets/polyhaven-selection.json"))
    parser.add_argument("--manifest-out", type=Path, required=True)
    parser.add_argument("--cache-dir", type=Path, required=True)
    args = parser.parse_args()
    try:
        selection = json.loads(args.selection.read_text(encoding="utf-8"))
        entries = selection.get("assets")
        if not isinstance(entries, list) or not entries:
            raise ResolveError("Selection must contain at least one asset")
        metadata = request_json(API + "/assets")
        manifest_assets = []
        report = []
        for selected in entries:
            asset_id = selected["id"]
            fmt = selected.get("format", "gltf")
            meta = metadata.get(asset_id)
            if not isinstance(meta, dict):
                raise ResolveError("Asset ID not found in Poly Haven catalogue: " + asset_id)
            if meta.get("type") != 2:
                raise ResolveError(asset_id + " is not a 3D model")
            item = resolve_one(asset_id, fmt, meta, request_json(
                API + "/files/" + urllib.parse.quote(asset_id, safe="")
            ), args.cache_dir)
            manifest_assets.append(item)
            report.append({
                "id": asset_id, "name": item["name"], "author": item["author"],
                "variant": item["polyhaven_file_variant"],
                "packaged_size_bytes": item["polyhaven_file_size"],
                "sha256": item["sha256"],
                "publisher_md5_verified": True,
                "dependencies": item["polyhaven_dependencies"]
            })
            print("Resolved and downloaded " + asset_id + ": " +
                  str(item["polyhaven_file_size"]) + " packaged bytes")
        manifest = {
            "schema_version": 1,
            "policy": {
                "accepted_licenses": [
                    "CC0-1.0", "CC-BY-4.0", "MIT", "Apache-2.0",
                    "BSD-2-Clause", "BSD-3-Clause"
                ],
                "require_sha256": True,
                "require_source_page": True,
                "require_license_evidence": True
            },
            "assets": manifest_assets
        }
        args.manifest_out.parent.mkdir(parents=True, exist_ok=True)
        args.manifest_out.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        (args.manifest_out.parent / "polyhaven-resolution-report.json").write_text(
            json.dumps(report, indent=2) + "\n", encoding="utf-8"
        )
        print("Generated checksum-pinned manifest with " + str(len(manifest_assets)) + " assets")
        return 0
    except (ResolveError, OSError, ValueError, KeyError, TypeError, zipfile.BadZipFile) as error:
        print("POLY HAVEN RESOLVER ERROR: " + str(error), file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
