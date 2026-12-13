# PROJECT CODEX — Asset Acquisition Pipeline

**Status:** Pipeline foundation added; first GitHub Actions execution pending. No game assets have been downloaded or approved yet.

## Licence policy

The first pipeline accepts CC0-1.0 only. Each entry requires an exact HTTPS download URL and source page, allowed redirect hosts, author, exact licence evidence, SHA-256 digest, archive type and safe destination. CC-BY, GPL, custom terms and Quaternius Asset License (QAL) are rejected and need separate review. Quaternius publishes both CC0 packs and QAL assets. Check the exact pack page. QAL permits game use but prohibits redistribution of raw assets as standalone files, so QAL files must not enter this public repository or downloadable asset bundle.

## Candidate sources

- [Kenney](https://kenney.nl/assets): asset-page downloads are stated to be CC0. Verify the included licence file for each pack.
- [Poly Haven](https://polyhaven.com): models, textures and HDRIs are CC0. Its public API provides exact file URLs, sizes and hashes. When using the live API in a product/service, include a clear Poly Haven credit and unique User-Agent.
- [ambientCG](https://ambientcg.com): downloadable assets are CC0. Verify each asset page and preserve source metadata.
- [Quaternius](https://quaternius.com): use only packs whose individual page explicitly identifies CC0.
- OpenGameArt: licence varies per submission; review each item individually.

## Workflow

1. Add a reviewed entry to assets/manifest.json.
2. Obtain its direct download URL from the publisher or official API.
3. In a trusted review environment, download once, calculate SHA-256, inspect archive and licence file, then pin the digest.
4. Push the manifest change or manually run PROJECT CODEX Asset Acquisition.
5. GitHub Actions validates the manifest, downloads listed entries, checks SHA-256, enforces HTTPS host allowlists, safely extracts ZIP archives and writes provenance records.
6. The workflow uploads a 14-day artifact for review and deliberate import into Godot.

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

- Manifest created and empty.
- Downloader is the next implementation item.
- Workflow created; first run pending.
- Candidate sources identified; individual assets still need selection and review.
