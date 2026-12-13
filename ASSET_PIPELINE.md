# PROJECT CODEX — Asset Acquisition Pipeline

**Status:** Commercial-safe asset intake policy adopted. Existing CC0 assets remain eligible. The downloader enforces licence allowlisting, explicit commercial-use/redistribution/modification flags, attribution records, SHA-256 pinning and safe archive handling. Visual and Godot/device acceptance remain separate gates.

## Global visual standard

All production 3D assets must be realistic and visually coherent with a grounded modern military game. This requirement applies to characters, civilians, weapons, attachments, vehicles, helicopters, buildings, interiors, terrain, vegetation, rocks, water, props, equipment, electronics, debris and effects.

Reject Minecraft-like block forms, Roblox-like proportions, toy-like/cartoon presentation, deliberately simplistic low-poly art and assets that visibly clash with the realistic art direction. "Low-poly" is not automatically a rejection if it is merely an optimised realistic mesh, but the final rendered result must remain realistic. Optimisation must preserve silhouette, material response and close-range credibility.

## Licence policy

The production pipeline accepts only individually verified licences from this allowlist:

- **CC0-1.0:** preferred.
- **CC BY 4.0:** allowed only with exact attribution text and a retained attribution record.
- **MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause:** allowed only when the exact asset's licence file/source evidence is verified and all notices are preserved.

Reject non-commercial licences (including CC BY-NC), personal-use-only terms, unknown or ambiguous licences, unapproved custom licences, and share-alike licences unless a separate legal review explicitly approves the asset and its downstream obligations. A marketplace label such as "free" is not licence evidence. A model's page, its bundled licence and any dependencies must agree. Do not assume a whole pack shares one licence.

For each asset, explicitly record and verify commercial use, redistribution, modification, attribution requirements, author, source page, exact licence URL/evidence, and SHA-256. The pipeline must fail closed if any required permission is missing or false. Do not treat a licence ID alone as proof that the specific uploader had authority to grant those rights. This is an engineering intake policy, not a legal opinion or warranty of title.

## Candidate sources

- [Poly Haven](https://polyhaven.com): models, textures and HDRIs are CC0. Preserve source metadata and required API credit when using the live API in a product/service.
- [Kenney](https://kenney.nl/assets): asset-page downloads are stated to be CC0. Verify the included licence file for each pack.
- [ambientCG](https://ambientcg.com): downloadable assets are CC0. Verify each asset page and preserve source metadata.
- [Quaternius](https://quaternius.com): use only packs whose individual page explicitly identifies an accepted licence. Quaternius Asset License (QAL) is not automatically accepted.
- OpenGameArt: licence varies by submission; review each item individually.
- [KinemIQ Free Game Animations](https://huggingface.co/datasets/Kinemiq/free-game-animations): the selected 35-clip GLB archive is labelled CC0-1.0 and includes a bundled README licence statement. Do not use the separate mixed-licence 460-clip library as though it were all CC0.
- [Mint realistic soldier catalogue](https://mint.gg/free-3d-models/collection/warriors-and-soldiers/realistic): individual pages report CC0-1.0; inspect each model's actual mesh, rig, weights and licence evidence. The inspected Special Forces Soldier is static/unrigged and is not an animation-ready production character.
- [CodeLove Character Soldier](https://models.codelove.in/models/mini-arena-character-soldier/): CC0 rigged GLB, but its extremely stylised/low-poly appearance fails the global production visual standard. Do not use as final game art.

## Quality and acceptance gates

Every candidate passes all gates before production approval:

1. **Visual:** realistic appearance, credible proportions/silhouette, material quality, consistent scale and no stylised mismatch. Inspect the actual model/render, not just a marketing thumbnail.
2. **Licence:** exact source and licence evidence; verified commercial use, redistribution and modification permissions; attribution obligations recorded; dependencies checked individually.
3. **Integrity:** exact HTTPS URL, explicit redirect-host allowlist, pinned SHA-256 calculated from downloaded bytes, archive inspection and provenance record.
4. **Technical:** format, dependencies, geometry, normals, UVs, pivots, scale, skeleton, skin weights, animation tracks, material count, texture dimensions and collision needs checked as relevant.
5. **Mobile:** LOD/mesh and texture budgets, memory and rendering cost reviewed for the Android target.
6. **Engine:** imported into the selected Godot version, materials and skeleton checked, then tested in the actual game context.
7. **Replacement:** stable asset IDs, documented interfaces, skeleton/material conventions and references so an asset can be replaced without breaking gameplay.

Candidate discovery is not approval. Downloaded is not inspected. Inspected is not imported. Imported is not device-tested. Do not promote status without evidence.

## Workflow

1. Select a candidate and inspect its exact source page, licence evidence and actual rendered asset.
2. Obtain exact downloadable file URL and publisher metadata.
3. Verify rights for the asset and every included dependency; record permissions and attribution.
4. Download once in a trusted review environment, calculate SHA-256, inspect archive contents and retain licence evidence.
5. Add a pinned entry to assets/manifest.json. Do not add an asset with guessed metadata or hashes.
6. For Poly Haven, add the exact asset ID and requested format to assets/polyhaven-selection.json.
7. GitHub Actions resolves selected Poly Haven assets, checks model type, downloads the selected file and dependencies, verifies publisher byte size/MD5 when supplied, and calculates SHA-256 from actual bytes.
8. The resolver writes a generated checksum-pinned manifest and report into staging; it does not silently rewrite the committed manifest.
9. The downloader validates licence permissions and manifest data, reuses only checksum-matching cache files, safely extracts archives and writes provenance records.
10. Review the staged asset artifact before deliberate Godot import and acceptance.

The publisher/API hash is not a substitute for the pipeline SHA-256. Never invent a digest or assume a redirect host.

## Safety and repository handling

- HTTPS only; every redirect hop must remain on an explicit source-host allowlist.
- SHA-256 required; no floating unpinned binary URLs.
- Download/extraction size limits; ZIP traversal, symlink and suspicious compression-ratio protections.
- Existing output destinations are never overwritten.
- No uncontrolled scraping or catalogue mirroring.
- Do not commit restricted raw asset packs to a public repository. Keep approved runtime files and licence notices in a controlled, versioned asset store or private repository as appropriate.
- CI uses read-only repository permissions. No APK/AAB export, Android packaging, signing or release action.
- Keep source archives separate from optimised runtime assets; do not ship unused source formats.

## Categories to source

Realistic player/enemy/civilian characters, rigs and animations; weapons and attachments; cars/trucks/helicopters; modular military, industrial and civilian environments; architecture and interiors; vegetation and terrain; PBR materials; sky/HDRI/weather resources; UI fonts/icons; sound effects, ambience and music. Audio requires the same licence and provenance review. UI visuals must also match the serious military-cyber art direction.

## Storage

Assets are staged as workflow artifacts for review, not silently committed as binaries. Later choose Git LFS, a versioned asset store or private object storage after checking storage/bandwidth limits and licence redistribution terms. Retain source archives, optimised runtime files, licence notices and a machine-readable provenance register.

## Current verified status

- Existing committed KinemIQ animation archive is CC0-1.0, checksum-verified, and includes a bundled licence statement. It remains eligible under the updated policy.
- Existing Poly Haven environment batch contains Modular Industrial Pipes 01, Barrel 02 and Barrel 03. Dependency-complete GLTF payloads were verified in prior asset workflow runs.
- Previous successful combined asset workflow: [run 49119848284](https://github.com/Nahiyan-WAE-Teams/Project-Codex/actions/runs/49119848284). Its artifact was time-limited; do not assume it remains downloadable.
- KinemIQ clips have not been imported, retargeted or device-tested.
- Environment models have not passed Godot import, material review, optimisation or target-device testing.
- No realistic rigged tactical character or final-quality first-person weapon/arms set has yet been acquired.


## Additional free character-generation sources (2026-12-13)

- [Ara 3D Gen](https://github.com/olatunde85/3d-gen): pinned evaluation source is commit [`c89f630`](https://github.com/olatunde85/3d-gen/commit/c89f63078333b91d98b051aeebdf931015e0b374). Upstream describes MIT code, MakeHuman-derived CC0-1.0 character data, male/female generation, 65-bone game rig, `WeaponR` socket, 78 presets and 261 animations including a shooter set. The `The Soldier` preset supplies fatigue clothing, combat boots, tactical vest, helmet and belt. The bundled `scripts/ASSETS_LICENSE.txt` documents MakeHuman CC0-1.0 data and separate CMU motion-capture terms. The PROJECT CODEX workflow generates matched male/female candidates from parameter files; neither output is approved until actual visual, animation, Godot and Android checks pass. Setup requires Node 20+ and approximately 420 MB of MakeHuman data.
- [Marrow characters](https://marrowrig.com/characters/): free male/female rigged human base bodies and animation exports. The [commercial-use guide](https://marrowrig.com/guides/free-animations-for-commercial-games/) allows use and modification in commercial games but prohibits standalone redistribution of ready-made characters/animations. Human base bodies are described as underwear-clad and must be dressed. Candidate for rig/animation evaluation, not a complete tactical protagonist.
- [Vinish.Dev rigged people](https://vinish.dev/free-3d-models/people): eight 17-bone GLB people with Idle/Walk/Run and CC BY 4.0 attribution. Includes a male soldier and female civilian models. Potential NPC/technical candidate only; limited skeleton and no matched tactical protagonist pair.
- [Mint realistic human catalogue](https://mint.gg/free-3d-models/collection/realistic-humans): catalogue pages claim CC0-1.0, but the realistic-character category explicitly describes static meshes without skeletons. Useful as possible base-mesh/visual references, not animation-ready characters.

See `assets/CHARACTER-PIPELINE-RESEARCH.md` for detailed findings, decisions and the proposed evaluation sequence.

## Zero-budget constraint

The current project asset budget is **৳0**. Do not propose paid asset packs, subscriptions, credit-based exports, marketplace purchases or donations as project dependencies. Use only free sources with verified commercial game-use rights. A candidate that fails the visual or technical acceptance gate remains rejected even if free. Leave an asset slot open rather than lowering the art standard.

No new character candidate in this research round was downloaded, hashed, imported, integrated or approved.
