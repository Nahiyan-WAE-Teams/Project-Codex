#!/usr/bin/env python3
"""Resolve a reviewed Poly Haven selection, download exact files, and pin SHA-256."""
import argparse
import hashlib
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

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

def choose_file(tree, wanted_format):
    matches = [(path, item) for path, item in leaves(tree)
               if wanted_format.lower() in [part.lower() for part in path]]
    if not matches:
        raise ResolveError("No exact " + wanted_format + " file variant found")
    matches.sort(key=lambda pair: (pair[1]["size"], pair[0]))
    path, item = matches[0]
    return path, item

class SafeRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, request, response, code, message, headers, new_url):
        parsed = urllib.parse.urlparse(new_url)
        if parsed.scheme != "https" or parsed.hostname not in ALLOWED_REDIRECT_HOSTS:
            raise ResolveError("Redirect target is not an approved HTTPS host: " + new_url)
        return super().redirect_request(request, response, code, message, headers, new_url)

def download_and_hash(url, expected_size, target):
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
    return digest.hexdigest(), md5.hexdigest(), total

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
            authors = meta.get("authors") or {}
            author = ", ".join(authors.keys()) if authors else "Poly Haven contributor not identified"
            files = request_json(API + "/files/" + urllib.parse.quote(asset_id, safe=""))
            file_path, file_meta = choose_file(files, fmt)
            url = file_meta["url"]
            parsed = urllib.parse.urlparse(url)
            if parsed.scheme != "https" or parsed.hostname not in ALLOWED_REDIRECT_HOSTS:
                raise ResolveError(asset_id + ": file URL host is not approved")
            size = file_meta["size"]
            if size < 1 or size > MAX_FILE:
                raise ResolveError(asset_id + ": file size outside approved limit")
            filename = urllib.parse.unquote(Path(parsed.path).name)
            if not filename:
                raise ResolveError(asset_id + ": download URL has no filename")
            suffix = Path(filename).suffix.lower()
            archive_format = "zip" if suffix == ".zip" else "file"
            cache_file = args.cache_dir / (asset_id + suffix)
            sha256, md5, actual_size = download_and_hash(url, size, cache_file)
            expected_md5 = file_meta.get("md5")
            if expected_md5 and md5.lower() != expected_md5.lower():
                cache_file.unlink(missing_ok=True)
                raise ResolveError(asset_id + ": publisher MD5 verification failed")
            item = {
                "id": "polyhaven-" + asset_id.lower(),
                "name": meta.get("name", asset_id),
                "category": "3d-model",
                "source_url": url,
                "source_page": "https://polyhaven.com/a/" + asset_id,
                "license_id": "CC0-1.0",
                "license_url": "https://polyhaven.com/license",
                "author": author,
                "filename": filename,
                "sha256": sha256,
                "destination": "models/polyhaven/" + asset_id,
                "archive_format": archive_format,
                "allowed_hosts": sorted(ALLOWED_REDIRECT_HOSTS),
                "max_download_bytes": MAX_FILE,
                "max_unpacked_bytes": 2 * 1024 * 1024 * 1024,
                "polyhaven_asset_id": asset_id,
                "polyhaven_file_variant": "/".join(file_path),
                "polyhaven_file_size": actual_size,
                "polyhaven_md5": md5
            }
            manifest_assets.append(item)
            report.append({
                "id": asset_id, "name": item["name"], "author": author,
                "variant": item["polyhaven_file_variant"], "size_bytes": actual_size,
                "sha256": sha256, "publisher_md5_verified": bool(expected_md5)
            })
            print("Resolved and downloaded " + asset_id + ": " + str(actual_size) + " bytes")
        manifest = {
            "schema_version": 1,
            "policy": {
                "accepted_licenses": ["CC0-1.0"],
                "require_sha256": True,
                "require_source_page": True,
                "require_license_evidence": True
            },
            "assets": manifest_assets
        }
        args.manifest_out.parent.mkdir(parents=True, exist_ok=True)
        args.manifest_out.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        report_path = args.manifest_out.parent / "polyhaven-resolution-report.json"
        report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print("Generated checksum-pinned manifest with " + str(len(manifest_assets)) + " assets")
        return 0
    except (ResolveError, OSError, ValueError, KeyError, TypeError) as error:
        print("POLY HAVEN RESOLVER ERROR: " + str(error), file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
