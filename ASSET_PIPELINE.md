# PROJECT CODEX — Asset Acquisition Pipeline

**Status:** The Poly Haven resolver and dependency-complete acquisition flow have passed live GitHub Actions. The first three environment models and the first CC0 humanoid animation pack are staged in a review artifact. No asset has yet passed Godot import, retargeting or target-device acceptance.

## Licence policy

The first pipeline accepts CC0-1.0 only. Each entry requires an exact HTTPS download URL and source page, allowed redirect hosts, author, exact licence evidence, SHA-256 digest, archive type and safe destination. CC-BY, GPL, custom terms and Quaternius Asset License (QAL) are rejected and need separate review. Quaternius publishes both CC0 packs and QAL assets. Check the exact pack page. QAL permits game use but prohibits redistribution of raw assets as standalone assets, so QAL files must not enter this public repository or downloadable asset bundle.

## Candidate sources

- [Poly Haven](https://polyhaven.com): models, textures and HDRIs are CC0. Its public API provides asset metadata, file URLs, sizes and file hashes. When using the live API in a product/service, include a clear Poly Haven credit and unique User-Agent.
- [Kenney](https://kenney.nl/assets): asset-page downloads are stated to be CC0. Verify the included licence file for each pack.
- [ambientCG](https://ambientcg.com): downloadable assets are CC0. Verify each asset page and preserve source metadata.
- [Quaternius](https://quaternius.com): use only packs whose individual page explicitly identifies CC0.
- OpenGameArt: licence varies by submission; review each item individually.
- [KinemIQ Free Game Animations](https://huggingface.co/datasets/Kinemiq/free-game-animations): the selected 35-clip GLB archive is labelled CC0-1.0 and includes a bundled README licence statement. Do not use the separate mixed-licence 460-clip library as though it were all CC0.
- [Mint realistic soldier catalogue](https://mint.gg/free-3d-models/collection/warriors-and-soldiers/realistic): model pages report CC0-1.0 and downloadable GLB files. Inspect each individual model's rig and mesh facts; the inspected Special Forces Soldier is static/unrigged.
- [CodeLove Character Soldier](https://models.codelove.in/models/mini-arena-character-soldier/): CC0 rigged GLB, but extremely low-poly/stylised. Engineering candidate only, not final tactical art.

## First curated shortlist

See [assets/CANDIDATES.md](assets/CANDIDATES.md) for industrial/environment assets and [assets/CANDIDATES-CHARACTERS-WEAPONS.md](assets/CANDIDATES-CHARACTERS-WEAPONS.md) for character, animation and weapon candidates. Candidate status is not approval. Each item needs exact archive retrieval, licence-file inspection, SHA-256 pinning, archive inspection, mobile suitability review and Godot import testing before it can enter the production asset set.

## Workflow

1. Select a candidate and inspect its source page and exact licence evidence.
2. Obtain its exact downloadable file URL and publisher metadata.
3. In a trusted review environment, download once, calculate SHA-256, inspect archive contents and confirm the included licence evidence.
4. Add the pinned entry to assets/manifest.json.
5. Add the exact Poly Haven asset ID and requested file format to assets/polyhaven-selection.json.
6. GitHub Actions resolves Poly Haven selections against the live catalogue and file API, checks the model type, downloads the exact selected file, verifies the publisher-reported byte size and MD5 when supplied, and calculates SHA-256 from the actual bytes.
7. The resolver writes a generated checksum-pinned manifest and resolution report into the workflow staging directory. The generated manifest is an artifact for review; it does not silently rewrite the committed manifest.
8. The existing downloader validates the committed and generated manifests, reuses only cached archives whose SHA-256 matches, safely extracts ZIPs, and writes provenance records.
9. The workflow uploads the assets, generated manifest and resolution report as a 14-day artifact for review and deliberate import into Godot.

The Poly Haven API's file metadata hash is not a substitute for the pipeline's required SHA-256 digest. Do not put an unverified or guessed digest into the manifest.

## Safety

- HTTPS only; every download redirect hop must remain on an explicit source host allowlist.
- CC0-1.0 only; SHA-256 required; no floating latest URLs without a pinned content digest.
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

- Manifest contains one checksum-pinned CC0 animation archive.
- Downloader implements checksum verification and safe extraction.
- Normal CI validates the manifest without downloading assets.
- Successful combined asset workflow: [run 49119848284](https://github.com/Nahiyan-WAE-Teams/Project-Codex/actions/runs/49119848284).
- Review artifact: project-codex-asset-batch-12, 7,725,203 bytes, expires 2026-12-27.
- KinemIQ archive downloaded and checksum-verified; bundled CC0 README and 35 GLB animation clips inspected.
- First environment batch contains Modular Industrial Pipes 01, Barrel 02 and Barrel 03. Dependency-complete extraction was verified in earlier successful asset runs.
- Additional tactical soldier sources researched. Mint's inspected Special Forces Soldier is CC0 but static/unrigged; CodeLove's inspected Character Soldier is rigged but too stylised/low-poly for final art direction. Neither was added to the production manifest.
- Character/animation/weapon shortlist documented. Character model and firearm/first-person animation acquisition remain open.
- Godot import, material review, collision setup, rig retargeting, optimisation and target-device performance remain untested.
