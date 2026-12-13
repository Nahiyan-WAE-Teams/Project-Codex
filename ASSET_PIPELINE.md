# PROJECT CODEX — Asset Acquisition Pipeline

**Status:** Manifest validator and GitHub Actions acquisition workflow have passed CI validation. The workflow has not yet completed a real asset download because the manifest remains empty.

## Licence policy

The first pipeline accepts CC0-1.0 only. Each entry requires an exact HTTPS download URL and source page, allowed redirect hosts, author, exact licence evidence, SHA-256 digest, archive type and safe destination. CC-BY, GPL, custom terms and Quaternius Asset License (QAL) are rejected and need separate review. Quaternius publishes both CC0 packs and QAL assets. Check the exact pack page. QAL permits game use but prohibits redistribution of raw assets as standalone assets, so QAL files must not enter this public repository or downloadable asset bundle.

## Candidate sources

- [Poly Haven](https://polyhaven.com): models, textures and HDRIs are CC0. Its public API provides asset metadata, file URLs, sizes and file hashes. When using the live API in a product/service, include a clear Poly Haven credit and unique User-Agent.
- [Kenney](https://kenney.nl/assets): asset-page downloads are stated to be CC0. Verify the included licence file for each pack.
- [ambientCG](https://ambientcg.com): downloadable assets are CC0. Verify each asset page and preserve source metadata.
- [Quaternius](https://quaternius.com): use only packs whose individual page explicitly identifies CC0.
- OpenGameArt: licence varies by submission; review each item individually.

## First curated shortlist

See [assets/CANDIDATES.md](assets/CANDIDATES.md). These are research candidates, not approved downloads. Each candidate still needs exact API file selection, SHA-256 pinning, archive inspection, mobile suitability review and import testing before it can enter the manifest.

## Workflow

1. Select a candidate and inspect its source page and exact licence evidence.
2. Obtain its exact downloadable file URL and publisher metadata.
3. In a trusted review environment, download once, calculate SHA-256, inspect archive contents and confirm the included licence evidence.
4. Add the pinned entry to assets/manifest.json.
5. Push the manifest change or manually run PROJECT CODEX Asset Acquisition.
6. GitHub Actions validates the manifest, downloads listed entries, checks SHA-256, enforces HTTPS host allowlists, safely extracts ZIP archives and writes provenance records.
7. The workflow uploads a 14-day artifact for review and deliberate import into Godot.

The Poly Haven API's file metadata hash is not a substitute for the pipeline's required SHA-256 digest. Do not put an unverified or guessed digest into the manifest.

## Safety

- HTTPS only; every redirect host must be allowlisted.
- CC0-1.0 only; SHA-256 required; no floating latest URLs.
- Download and extraction size limits.
- ZIP path traversal, symlink and suspicious compression-ratio checks.
- Existing output destinations are never overwritten.
- Read-only repository permissions; no secrets, APK build, Android export or release action.
- No website scraping or uncontrolled bulk downloads.

## Categories to source

Player/enemy models, rigs and animations; weapons and attachments; vehicles; modular military, industrial and civilian environments; architecture and interiors; vegetation and terrain; PBR materials; sky/HDRI/weather resources; UI fonts/icons; sound effects, ambience and music. Audio requires the same licence/provenance review.

Prioritise coherent art direction, scale, rig quality, mobile polycount and texture budgets. Do not choose assets merely to fill categories.

## Storage

Assets are staged as a downloadable workflow artifact, not silently committed as binaries. Later decide between Git LFS and a versioned asset store after checking storage/bandwidth limits. Keep source archives separate from optimised runtime assets; do not ship unused source files.

## Status

- Manifest exists and is intentionally empty pending checksum-pinned entries.
- Downloader implements checksum verification and safe extraction.
- CI and asset workflow validation have passed on the current blueprint branch.
- Actual remote asset download and Godot import remain untested.
