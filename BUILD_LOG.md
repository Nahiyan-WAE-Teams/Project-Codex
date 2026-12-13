# PROJECT CODEX — Build Log

This log records verified repository and implementation work. It must not be used as a wish list.

## Status legend

- **Planned:** documented, not started.
- **In progress:** work has begun.
- **Implemented, unverified:** files/code exist but acceptance criteria are not yet proven.
- **Verified:** tests were run and passed; evidence is recorded.
- **Blocked:** progress depends on a documented issue or decision.

## 2026-12-13 — Documentation baseline

**Status:** Documentation created on branch `docs/project-blueprint`; game implementation has not started.

### Repository setup
- Confirmed repository: `Nahiyan-WAE-Teams/Project-Codex`.
- Confirmed default branch: `main`.
- Confirmed repository is public and connected GitHub integration has push permission.
- Initial repository had no committed files.
- Created `AGENTS.md` on `main` as the initial commit.
- Created branch `docs/project-blueprint` from `main` for the remaining project documentation.

### Documentation scope
- [x] AI agent operating rules.
- [x] Master development roadmap.
- [x] Product goals and completion criteria.
- [x] Game design baseline.
- [x] Technical architecture proposal.
- [x] Build log initialization.
- [x] Architecture/product decision register (`progress/DECISIONS.md`).
- [x] Detailed phase execution plans (Phases 00–10).
- [ ] Review documentation branch and merge to main.
- [ ] Phase 00 technical validation on target Android device.

### Important technical caveat
Godot Android editor support and export behaviour are version-dependent. The exact installed editor version, renderer compatibility, export templates and APK installation workflow have not yet been tested on the target phone. Do not report the Android production pipeline as verified.

### Game implementation status
No player controller, weapon system, enemy AI, tablet, radio, hacking, mission, vehicle or environment gameplay system is implemented or verified by this documentation commit.

## 2026-12-13 — GitHub CI baseline

**Status:** CI workflow and repository validation added on branch `docs/project-blueprint`; execution on GitHub Actions has not yet been observed. No Godot project exists yet, so the Godot validation job is intentionally conditional and will remain skipped until `project.godot` is committed.

### Changes
- Added `.github/workflows/ci.yml` for push, pull-request and manual validation.
- Added `scripts/ci/validate_repository.py` for required-document and phase-plan checks.
- Added `CI.md` documenting CI policy, test growth and the final-release boundary.
- Added a pinned Godot-version requirement at `.ci/godot-version.txt` once Phase 00 selects the engine version.
- Updated roadmap, architecture and Phase 00 requirements to use CI during development and defer Android packaging.

### Build restriction
- No APK/AAB export, Android build artifact upload or release publishing is present in the development workflow.
- Final Android packaging requires a separate, manually authorised release workflow after all 20 missions, integrated systems, optimisation and device acceptance tests pass.

### Verification
- Repository files and workflow configuration were reviewed before commit.
- The first GitHub Actions run failed during initial workflow validation. The conditional Godot check was revised so project detection occurs in a step and engine setup is skipped when no project.godot exists. A successful run of the revised workflow is still pending; do not mark CI as verified.
- Godot headless validation is pending creation of `project.godot` and selection of the exact Godot version.

## Entry template

### YYYY-MM-DD — Short task name
- **Status:**
- **Branch/commit:**
- **Files changed:**
- **Implementation:**
- **Tests run:**
- **Results/evidence:**
- **Known limitations:**
- **Next approved action:**

## 2026-12-13 — Asset acquisition pipeline

**Status:** Implemented on docs/project-blueprint; remote asset retrieval and GitHub Actions execution are pending verification.

### Changes
- Added assets/manifest.json with a CC0-1.0-only policy; no assets have been selected yet.
- Added scripts/assets/fetch_assets.py for pinned SHA-256 downloads, HTTPS host allowlists, size limits and safe ZIP extraction.
- Added .github/workflows/assets.yml for manual or manifest-change asset staging.
- Added ASSET_PIPELINE.md with source, licence, storage and import policy.
- Updated ordinary CI to validate the asset manifest without downloading anything.

### Restrictions
- No blanket scraping or automatic catalogue mirroring.
- Quaternius QAL, CC-BY, GPL and unclear licences are not accepted by this first pipeline.
- Downloaded assets are uploaded as a 14-day workflow artifact, not silently committed as binary files.
- No APK/AAB export or Android packaging was added.

### Verification
- Manifest and workflow configuration have been committed.
- A real remote asset download and successful GitHub Actions run have not yet been observed.
- The manifest is empty, so no game assets have been downloaded.


## 2026-12-13 — Poly Haven live asset resolver

- Added `scripts/assets/prepare_polyhaven.py` to resolve explicitly selected model IDs against Poly Haven's public catalogue and file APIs.
- Added `assets/polyhaven-selection.json` with the first three model candidates: Modular Industrial Pipes 01, Barrel 02 and Barrel 03.
- Resolver selects an explicit GLTF variant, checks the publisher-reported download size and MD5 when supplied, computes SHA-256 from the downloaded bytes, and emits a generated checksum-pinned manifest plus resolution report.
- Added per-redirect HTTPS host allowlisting for Poly Haven downloads.
- Updated the existing downloader to reuse only cached files whose SHA-256 matches the generated manifest before safe extraction.
- Updated the asset workflow to resolve, pin, validate, extract and upload a 14-day review artifact. It does not commit downloaded binaries or generate APKs.
- The first live workflow run is queued. No asset download or import is claimed complete until that run and artifact are inspected.


## 2026-12-13 — First complete Poly Haven asset batch verified

- The first resolver run correctly exposed that a GLTF JSON file alone was incomplete because its external binary buffer was missing. That run was not accepted as a usable asset batch.
- Updated the resolver to discover and download external GLTF buffers/textures from Poly Haven's dependency metadata, verify each source file's publisher size and MD5, and package the complete GLTF set into a deterministic ZIP.
- Updated the downloader to validate GLTF JSON, reject missing external dependencies and validate GLB headers/lengths.
- Updated provenance records to preserve Poly Haven variant and dependency metadata.
- Successful workflow: [run 49119372272](https://github.com/Nahiyan-WAE-Teams/Project-Codex/actions/runs/49119372272).
- Verified complete extracted payload sizes: Modular Industrial Pipes 01 — 4,823,938 bytes; Barrel 02 — 421,518 bytes; Barrel 03 — 574,136 bytes.
- SHA-256 of packaged archives:
  - Modular Industrial Pipes 01: `ea070193af040c93dfa4ec8acd6123fc7a7e0cf4fc745bf6164ce8a500ec8591`
  - Barrel 02: `7a3d6fa56662e273b1569cf3a8cb4ec4930c53637dde285669e252da215f816e`
  - Barrel 03: `5ef6e2ac5bd11dcd82b90c5043c7b0b0c950bfeb1bebde11880b9f3871acf70f`
- Uploaded review artifact: `project-codex-polyhaven-batch-8`, 5,458,474 bytes, expires 2026-12-27.
- Status boundary: files are downloaded and structurally validated as complete glTF sets. They have not yet been imported into a Godot project, optimised, collision-configured or tested on the target Android device.


## 2026-12-13 — Character, animation and weapon asset research

- Added `assets/CANDIDATES-CHARACTERS-WEAPONS.md` with official publisher pages and per-pack CC0 evidence for Universal Base Characters, Ultimate Modular Men, Universal Animation Library, Universal Animation Library 2, Kenney Animated Characters 3, Ultimate Guns Pack and Animated Guns Pack.
- Added explicit rig, skeleton, animation, first-person viewmodel, weapon pivot, texture, polycount and Android import acceptance gates.
- Identified the missing first-person asset family: a verified arm/hand rig with complete weapon-specific fire, reload, aim, inspect, switch and malfunction clips.
- No character/weapon binaries were downloaded in this step. Official Quaternius pages expose download controls but not stable direct archive URLs in the available source view; no guessed URL or checksum was committed.
- Existing environment asset acquisition remains successful. Character/weapon acquisition is now a separately tracked intake batch.
