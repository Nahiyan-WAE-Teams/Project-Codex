# PROJECT CODEX — Build Log

This log records verified repository and implementation work. It must not be used as a wish list.

## Status legend

- **Planned:** documented, not started.
- **In progress:** work has begun.
- **Implemented, unverified:** files/code exist but acceptance criteria are not yet proven.
- **Verified:** tests were run and passed; evidence is recorded.
- **Blocked:** progress depends on a documented issue or decision.

## 2026-12-13 — Documentation baseline

**Status:** Documentation created on branch docs/project-blueprint; game implementation has not started.

### Repository setup
- Confirmed repository: Nahiyan-WAE-Teams/Project-Codex.
- Confirmed default branch: main.
- Confirmed repository is public and connected GitHub integration has push permission.
- Initial repository had no committed files.
- Created AGENTS.md on main as the initial commit.
- Created branch docs/project-blueprint from main for the remaining project documentation.

### Documentation scope
- [x] AI agent operating rules.
- [x] Master development roadmap.
- [x] Product goals and completion criteria.
- [x] Game design baseline.
- [x] Technical architecture proposal.
- [x] Build log initialization.
- [x] Architecture/product decision register (progress/DECISIONS.md).
- [x] Detailed phase execution plans (Phases 00–10).
- [ ] Review documentation branch and merge to main.
- [ ] Phase 00 technical validation on target Android device.

### Important technical caveat
Godot Android editor support and export behaviour are version-dependent. The exact installed editor version, renderer compatibility, export templates and APK installation workflow have not yet been tested on the target phone. Do not report the Android production pipeline as verified.

### Game implementation status
No player controller, weapon system, enemy AI, tablet, radio, hacking, mission, vehicle or environment gameplay system is implemented or verified by this documentation commit.

## 2026-12-13 — GitHub CI baseline

**Status:** CI workflow and repository validation added on branch docs/project-blueprint; execution on GitHub Actions has not yet been observed. No Godot project exists yet, so the Godot validation job is intentionally conditional and will remain skipped until project.godot is committed.

### Changes
- Added .github/workflows/ci.yml for push, pull-request and manual validation.
- Added scripts/ci/validate_repository.py for required-document and phase-plan checks.
- Added CI.md documenting CI policy, test growth and the final-release boundary.
- Added a pinned Godot-version requirement at .ci/godot-version.txt once Phase 00 selects the engine version.
- Updated roadmap, architecture and Phase 00 requirements to use CI during development and defer Android packaging.

### Build restriction
- No APK/AAB export, Android build artifact upload or release publishing is present in the development workflow.
- Final Android packaging requires a separate, manually authorised release workflow after all 20 missions, integrated systems, optimisation and device acceptance tests pass.

### Verification
- Repository files and workflow configuration were reviewed before commit.
- The first GitHub Actions run failed during initial workflow validation. The conditional Godot check was revised so project detection occurs in a step and engine setup is skipped when no project.godot exists.
- Later CI run 63 completed successfully on the asset-manifest update. Godot headless validation remains pending creation of project.godot and selection of the exact Godot version.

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

**Status:** Implemented and verified for the first Poly Haven batch and one committed CC0 animation archive.

### Changes
- Added assets/manifest.json with a CC0-1.0-only policy and a checksum-pinned KinemIQ GLB animation archive.
- Added scripts/assets/fetch_assets.py for pinned SHA-256 downloads, HTTPS host allowlists, size limits and safe ZIP extraction.
- Added .github/workflows/assets.yml to stage committed CC0 assets and resolve/download selected Poly Haven assets.
- Added ASSET_PIPELINE.md with source, licence, storage and import policy.
- Updated ordinary CI to validate the asset manifest without downloading anything.

### Restrictions
- No blanket scraping or automatic catalogue mirroring.
- Quaternius QAL, CC-BY, GPL and unclear licences are not accepted by this first pipeline.
- Downloaded assets are uploaded as a 14-day workflow artifact, not silently committed as binary files.
- No APK/AAB export or Android packaging was added.

### Verification
- Manifest validation passed.
- First attempt blocked an unrecognised Hugging Face CDN redirect. The workflow correctly rejected it. Added the exact observed CDN hostname to the allowlist without disabling redirect validation.
- Successful combined asset workflow: [run 49119848284](https://github.com/Nahiyan-WAE-Teams/Project-Codex/actions/runs/49119848284).
- Artifact: project-codex-asset-batch-12, 7,725,203 bytes, expires 2026-12-27. Artifact ZIP SHA-256: aa816d29f7d181be61fd91fee09276cac792a11e91388dc66add23c1f09767a7.
- KinemIQ source archive SHA-256 verified by the downloader: 64ca5ab4a92c9da079c5e88ca509391b0a58a24ccf2a1307b16e2f0fc6b23ffc.
- Extracted KinemIQ pack includes 35 individual GLB animation clips, a mannequin GLB with a 66-joint skeleton and three skins, and a bundled README stating CC0-1.0. Each clip GLB passed structural header validation and exposes one animation.
- Existing Poly Haven batch remains included in the same artifact: Modular Industrial Pipes 01, Barrel 02 and Barrel 03, with dependency-complete GLTF payloads.
- No Godot import, retargeting, material review, collision setup, optimisation or target-device performance test has been completed.

## 2026-12-13 — Character, animation and weapon asset research

- Documented the KinemIQ animation pack and its acquisition evidence in assets/CANDIDATES-CHARACTERS-WEAPONS.md.
- Confirmed the 35-clip set provides useful movement, crouch, climb, hit-reaction and death coverage.
- Confirmed it does not solve the first-person firearm animation requirement: no dedicated first-person arms/hand rig or firearm fire/reload/aim/inspect/switch/malfunction clips.
- Researched Mint's Special Forces Soldier: CC0 static GLB, 19,148 triangles, three embedded textures, no skeleton or skin weights. Rejected as an animation-ready character; retained as a visual/rigging reference only.
- Researched CodeLove's Character Soldier: CC0 rigged GLB with 513 triangles and a stylised presentation. Rejected for final art direction; optional engineering-only fixture, not required because KinemIQ already supplies a richer humanoid rig.
- Neither candidate was downloaded or added to assets/manifest.json. No hashes were invented.
- Character model and firearm model archives remain open acquisition tasks.
- No Godot import, retargeting, or target-device tests have been completed.
