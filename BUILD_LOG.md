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


## 2026-12-13 — Strict realistic and commercial-safe asset policy

**Status:** Implemented in repository documentation, manifest validation and the GitHub asset workflow. Existing asset workflow and CI both passed after the complete policy update.

### Changes
- Added ASSET_QUALITY_STANDARD.md defining the mandatory realistic art direction across all asset categories.
- Updated AGENTS.md with global visual exclusions, commercial-safe licence rules and evidence-based asset acceptance stages.
- Expanded the asset manifest allowlist from CC0-only to CC0-1.0, CC BY 4.0, MIT, Apache-2.0, BSD-2-Clause and BSD-3-Clause.
- Updated scripts/assets/fetch_assets.py to fail closed unless each asset explicitly records commercial use, redistribution permission, modification permission and attribution requirements. Required attribution text is mandatory when attribution applies.
- Updated the Poly Haven resolver to emit the new permission metadata and accepted licence policy.
- Updated ASSET_PIPELINE.md, CI.md, the character/weapon shortlist and environment candidate shortlist.
- Updated PR #1 description to reflect the new policy and global visual standard.

### Research findings
- Mint's Army Soldier in Desert Camouflage is realistic and CC0-1.0, 19,266 triangles, 2.3 MB GLB with three embedded textures. Its page explicitly confirms it is static/unrigged with no skeleton, weights or animations. It is a visual/rigging-base candidate only, not a production-ready animated character.
- Mint's Attack Helicopter is realistic and CC0-1.0, 19,600 triangles, 2 MB GLB, but is a static mesh. Rotor/flight animation would need to be authored.
- Mint's realistic military props, vehicle, helicopter and soldier catalogues are useful discovery sources, but each exact model requires individual visual, licence and technical inspection.
- Vinish's rigged soldier source is CC BY 4.0 and provides a 17-bone skeleton with idle/walk/run, but its sci-fi appearance does not meet the grounded military art direction without substantial redesign.

### Verification
- Asset workflow run 49121185228 completed successfully. All nine steps passed, including committed manifest validation, asset extraction, Poly Haven resolution, generated-manifest validation, Poly Haven extraction and artifact upload.
- Artifact: project-codex-asset-batch-15, 7,725,590 bytes; SHA-256 7c677a9c6787ef6c1e8f87eaaeb3a1d37343caef7565c3a4f56a8545c53b8817; expires 2026-12-27.
- Repository CI run 49121293578 completed successfully.
- No newly researched Mint character/vehicle binary was downloaded. No new asset checksum was generated.
- No asset has yet passed Godot import, animation retargeting, integration or target Android device acceptance.
- No APK was built.

### Known limitation
The public repository is currently public. The strict intake policy blocks known non-commercial and unapproved terms, but future non-CC0 files must be staged privately where required by their redistribution terms. Licence metadata is a diligence record, not a legal warranty.


## 2026-12-13 — Selectable protagonist identity

**Status:** Design and architecture requirements recorded; not implemented.

- Approved male/female protagonist selection at new-campaign start.
- Both choices have identical gameplay attributes, collision/hitbox rules, equipment capacity, campaign missions, objectives and progression.
- Campaign save persists a stable selected-character ID across checkpoints, reloads and mission transitions.
- Each option requires realistic full-body and first-person arms/hands assets, compatible animation mapping and correctly fitted equipment.
- Voice/dialogue presentation may vary where authored, without changing mission information or gameplay advantages.
- No character models have been acquired or integrated specifically for this feature. No selection UI, save logic or runtime behaviour has been implemented or tested.

## 2026-12-13 — Matched male/female protagonist asset research

**Status:** Research completed; no qualifying pair acquired or approved.

### Research
- Inspected the public listing for [gamedesignsxdx Realistic Human Characters](https://gamedesignsxdx.itch.io/realistic-human-characters): matched male/female rigged models, six GLB variants, 53-joint skin, no animation clips, approximately 96,708–154,660 triangles per full variant, civilian clothing, $24.99 minimum. The listing refers to a bundled licence but does not expose its complete commercial terms in the public description. Not purchased or downloaded; no licence approval or hash.
- Inspected [DevallAssets Diverse Rigged Character Pack Vol. 1](https://devallassets.itch.io/diverse-rigged-character-pack-vol-1-9-game-ready-humans): paid $19.99 CC0 claim, nine male/female GLB/Blend characters, 53-bone rigs, embedded PBR textures, 15K–22K vertices. Civilian clothing; actual appearance still needs inspection. Not purchased/downloaded; no hash.
- Inspected [akuyzer Rigged Characters Sampler](https://akuyzer.itch.io/rigged-characters-sampler-free): free male-only sampler, PBR GLB/FBX, skeleton and skin weights, game-use permission with raw-file redistribution prohibited. No female counterpart in the pack. AI-assisted disclosure. Not downloaded.
- Inspected EvonX free CC0 rigged characters: 24-bone skeleton and 12 clips, but explicitly mannequin-style segmented rigid skinning. Rejected for playable protagonists because it fails the realistic-human art standard.
- Inspected Grab3D CC0 male base mesh listing: high-detail 262K-triangle model with separate rigged version and walk/run, but no compatible female pair verified; substantial mobile optimisation required.

### Decision
- No candidate currently passes all required gates: matched male/female realism, tactical presentation, compatible rigging/deformation, first-person arms/hands, Android suitability and verified commercial rights.
- Do not buy paid packs without explicit budget approval. Do not assume marketplace licence labels or search snippets prove rights.
- Added detailed protagonist selection and asset requirements to CHARACTER_SELECTION_SPEC.md.
- Added the research table and rejection rationale to assets/CANDIDATES-CHARACTERS-WEAPONS.md.
- The feature remains design-approved but not implemented. No character binaries were downloaded; no hashes generated; no Godot import or Android test performed.
- No APK was built.


## 2026-12-13 — Free realistic character pipeline research

**Status:** Research documented on branch `docs/free-character-pipeline`; no character binaries acquired and no game implementation performed.

### New findings
- Identified [Ara 3D Gen](https://github.com/Jijjy/humanoid-maker), a self-hosted MIT character generator using MakeHuman-derived CC0-1.0 character data. Its documented feature set includes male/female generation, detailed human morphs, clothing options, game-rig export, a weapon socket and 117 animations including a shooter set. The bundled asset licence file was inspected and identifies MakeHuman-derived character data as CC0-1.0; CMU motion-capture data has separate terms and acknowledgement requirements.
- Ara setup is documented as Node 20+ with approximately 420 MB of source character data and approximately 85 MB generated public assets. GitHub Actions is a plausible evaluation environment, but runner feasibility, exact upstream revision, dependency licences and reproducibility remain untested.
- Identified [Marrow](https://marrowrig.com/characters/) as a free source of male/female rigged human base bodies and a large animation library. Its commercial-use guide permits game use and modification but prohibits standalone redistribution. Human base bodies are underwear-clad and require proper clothing.
- Identified [Vinish.Dev rigged people](https://vinish.dev/free-3d-models/people): 17-bone CC BY 4.0 GLBs with Idle/Walk/Run; includes a male soldier and female civilian models. Kept as a secondary NPC/technical candidate because the rig is limited and it is not a matched tactical protagonist pair.
- Rechecked Mint realistic CC0 catalogues. Their realistic-character category states that these are static meshes without skeletons, so they are not animation-ready player characters.

### Repository changes
- Added `assets/CHARACTER-PIPELINE-RESEARCH.md` with source findings, licence boundaries, candidate decisions and a staged evaluation plan.
- Updated `ASSET_PIPELINE.md` with free character-generation sources and the zero-budget rule.
- Updated `progress/DECISIONS.md` with the user's confirmed ৳0 asset-budget constraint.

### Explicit limitations
- No Ara/Marrow/Vinish/Mint model file was downloaded.
- No new SHA-256 hashes were generated.
- No character was visually approved, imported into Godot, rig-tested, retargeted, equipped or profiled on Android.
- The male/female protagonist feature remains design-approved but unimplemented.
- No APK/AAB was built.


## 2026-12-13 — Ara male/female candidate generation workflow

**Status:** Workflow implemented; first run failed before asset acquisition and was corrected; second generation run is still in progress at the MakeHuman asset-library setup step.

### Implementation
- Pinned the generator to upstream `olatunde85/3d-gen` commit `c89f63078333b91d98b051aeebdf931015e0b374`.
- Added `assets/character-generation/operative_male.params.json` and `operative_female.params.json`. Both use the same soldier clothing/equipment configuration, with the female file setting the generator's female gender parameter and a compatible hairstyle.
- Added `.github/workflows/character-candidates.yml`. It checks out the pinned generator in an isolated runner directory, installs dependencies, builds the MakeHuman CC0 asset library, exports two rigged animated GLBs, retains source licence/provenance files and uploads a 14-day artifact. It does not build APK/AAB files.
- Added `scripts/assets/validate_character_glb.py` to check GLB 2.0 integrity, mesh geometry, skin weights, skeleton size, animation presence and the `WeaponR` socket. This is a structural check only, not a visual or gameplay approval.
- The upstream README and source parameter file were inspected. The selected `The Soldier` preset includes fatigue shirt/trousers, combat boots, tactical vest, helmet and belt; the generator supports gender values 0 (female) and 1 (male). The CLI supports parameter-file exports and high-detail GLB output.

### Workflow evidence
- First run [49122327302](https://github.com/Nahiyan-WAE-Teams/Project-Codex/actions/runs/49122327302) failed at Node setup because the npm cache path referred to the second checkout before it existed. No generator download or asset generation occurred in that attempt.
- Removed the premature npm cache path.
- Second run [49122381577](https://github.com/Nahiyan-WAE-Teams/Project-Codex/actions/runs/49122381577): Node/Python setup, pinned upstream checkout, source revision check and npm dependency installation passed. MakeHuman asset-library setup is still running; candidate exports, GLB validation and artifact upload have not completed.
- Ordinary repository CI passed on commit `f69f2b328560522219c6937065d80086cab78d56` (run 127).

### Acceptance boundary
- No generated GLB has been received or visually reviewed yet.
- Even after structural validation, the pair remains unapproved until face/anatomy quality, tactical clothing fit, animation/weapon hand contact, first-person arms, Godot import, LODs and Android performance are reviewed.
- No new character binary is currently recorded as acquired or production-approved.
- No APK/AAB was built.


### Follow-up hardening
- Added `scripts/assets/validate_character_params.py` and wired it into the generation workflow before model export. It verifies male/female generator gender values and requires shared age, tactical outfit, boots, vest/helmet/belt, rifle, game rig and animation settings.
- Extended artifact provenance to record the exact MakeHuman Git revision and SHA-256 checksums of downloaded ZIP inputs, rather than relying only on the Ara source pin.
- These checks improve reproducibility and configuration parity; they do not replace visual or in-engine acceptance.
