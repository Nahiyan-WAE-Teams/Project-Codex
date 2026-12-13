# PROJECT CODEX — Free Character Asset Pipeline Research

**Research date:** 2026-12-13  
**Budget constraint:** ৳0. No paid assets, subscriptions, purchases or credit-based services.  
**Status:** Candidate research only. No new character files downloaded, hashed, imported or approved.

## Decision context

The playable protagonist must be selectable as male or female. Both variants must meet the same realistic modern-military visual standard and support equivalent gameplay. The project must not lower its art bar to obtain a convenient free rig.

The strongest route found so far is to generate or assemble two compatible realistic human bases, then fit a shared tactical equipment system and validate both. A model generator is a pipeline candidate, not proof that its output is production-ready.

## Candidate A — Ara 3D Gen / MakeHuman pipeline

- Project: [Jijjy/humanoid-maker](https://github.com/Jijjy/humanoid-maker), forked from [olatunde85/3d-gen](https://github.com/olatunde85/3d-gen).
- Public README describes a self-hosted, MIT-licensed generator with MakeHuman CC0 character data.
- The documented data includes 900+ morph targets, 219 detail sliders, 20 photo-based skin options, male/female body generation and three detail levels from approximately 5K to 120K triangles.
- The tool documents clothing/outfit components, recolourable camo fabric, hair, facial hair, facial expressions, a game skeleton with Mixamo-style bone names, a WeaponR socket and 117 animations including a shooter set.
- Export formats include GLB, FBX and OBJ. The README states generated character exports may be used commercially without attribution.
- The bundled `scripts/ASSETS_LICENSE.txt` explicitly identifies the MakeHuman-derived base mesh, morph targets, skeleton, skins, eyes, hair and clothing as CC0-1.0. It separately describes CMU motion-capture terms and required acknowledgement for the underlying database; exported characters are stated to be usable commercially without attribution.
- The README reports automated tests for character generation, GLTF bone/clip checks and headless UI. These are upstream project claims, not tests run by PROJECT CODEX.
- Setup requires Node 20+, Git and a one-time download/build of approximately 420 MB of MakeHuman data, producing roughly 85 MB of generated public assets. This is a strong fit for a controlled GitHub Actions asset-generation job, subject to runner limits, reproducibility and licence checks.

**Assessment:** Highest-potential path for a matched male/female pair because it can generate both identities from the same data, rig family and export pipeline. Its advertised clothing options and camo fabric do not yet prove the existence of a credible modern tactical uniform, plate carrier, pouches, gloves, boots, helmet or first-person arms. The output's face quality, anatomy, clothing fit, rig deformation, animation coverage and Godot import must be inspected. The repository is a small, recently active fork and must be reviewed before relying on it.

**Decision:** Advance to controlled technical evaluation. Do not call it a production protagonist asset yet. No generated output has been acquired.

## Candidate B — Marrow rigging and animation

- Source: [Marrow character library](https://marrowrig.com/characters/).
- The character page lists 41 free rigged characters and 1,249 animations, with GLB export containing mesh, textures, skeleton, skin weights and selected animation takes at 30 fps.
- The human characters include male and female base bodies with different faces, hair, skin tones and ages. The page explicitly describes these as underwear-clad base bodies intended to be dressed in Blender or an engine.
- Commercial terms: [Marrow commercial-use guide](https://marrowrig.com/guides/free-animations-for-commercial-games/). It allows use of ready-made characters and animations in commercial games, modification and rigging of a user's own model. It prohibits standalone redistribution or resale of the ready-made characters/animations. Credit is appreciated, not required.
- The library includes a sword-and-gun animation category, but exact clip names, firearm handling quality, hand contacts, root motion and compatibility with PROJECT CODEX weapons remain uninspected.

**Assessment:** Strong animation/rigging candidate and potential alternate route for dressing male/female base bodies. Not yet a tactical character solution. Underwear base bodies need complete production clothing and equipment; no claim is made that a complete military outfit is included.

**Decision:** Keep as a secondary rig/animation evaluation path. No files downloaded or approved.

## Candidate C — Vinish.Dev rigged people

- Source: [Free Rigged People](https://vinish.dev/free-3d-models/people).
- The page lists eight GLB models with 17-bone humanoid rigs and Idle/Walk/Run clips, 13,372–15,884 triangles, approximately 757 KB–1.2 MB each.
- Includes one male soldier in woodland camouflage with helmet, plate vest, pouches and boots; it also includes female civilian characters.
- Licence is CC BY 4.0. The page provides the required credit line: "Casual Man" by vinish.dev (https://vinish.dev/free-3d-models/), CC BY 4.0. Each asset has its own credit line in GLTF metadata and the ZIP includes CREDITS.txt.
- The page describes painted faces and real cloth textures. The actual model appearance, skinning, mesh topology and clip quality still need direct inspection.

**Assessment:** Potential low-cost source for a basic soldier NPC/engineering reference, not a matched playable pair. A 17-bone skeleton is limited for advanced weapon handling, finger poses, facial animation and detailed hit reactions. Do not assume the female civilian models can be converted into a matching tactical protagonist without substantial clothing and rig work.

**Decision:** NPC/technical candidate only pending visual and technical inspection. Not approved for protagonists.

## Candidate D — Mint realistic CC0 human catalogue

- Sources: [realistic human models](https://mint.gg/free-3d-models/collection/realistic-humans), [realistic male models](https://mint.gg/free-3d-models/collection/men/realistic), [realistic female models](https://mint.gg/free-3d-models/collection/women/realistic), [T-pose characters](https://mint.gg/free-3d-models/collection/t-pose-characters).
- Catalogue pages claim CC0-1.0 and commercial use, with many realistic male/female models around 18K–20K triangles and downloadable GLB files.
- The realistic-character catalogue explicitly states that its models are static posed meshes without skeletons. Individual pages must be checked because not every catalogue item is necessarily equivalent.
- This gives useful visual/base-mesh candidates but does not provide an animation-ready pair by itself.

**Assessment:** Useful source for static body/visual references and possible rigging inputs. It is not a shortcut around skeleton creation, skin weights, facial quality checks, clothing fit or animation validation.

**Decision:** Retain as a secondary CC0 source. No model downloaded or approved.

## Candidate E — EvonX rigged characters

- Source: [EvonX free rigged characters](https://evonx.ai/free-game-assets/rigged-3d-characters).
- Page states CC0, 24-bone humanoid skeleton and 12 clips in one GLB.
- The presentation is mannequin/segmented and does not meet the project's final realistic-human art direction.

**Decision:** Rejected for production protagonists. Do not use as final art.

## Current recommended route

1. Evaluate Ara 3D Gen in GitHub Actions, not on the Android phone. Pin an upstream commit/tag and Node version; inspect its package scripts and all dependency licences before executing.
2. Generate two reproducible test identities, one male and one female, using matched settings, detail level and a common game skeleton.
3. Export GLB with the full skeleton and a carefully selected animation subset. Preserve the upstream source commit, MakeHuman CC0 evidence, CMU attribution obligations where applicable, generator settings, generated file hashes and toolchain versions.
4. Inspect actual rendered outputs at close range. Reject waxy faces, poor hands, distorted anatomy, clipping garments, weak topology, low-quality textures or visible gender quality disparity.
5. Evaluate whether the generated outfit system can produce credible modern tactical clothing. If it cannot, do not pretend recoloured generic clothing is a plate carrier. Source or create separately licensed tactical garments and fit them properly.
6. Retarget the existing KinemIQ clips and/or Marrow/Ara shooter clips. Compare skeleton mapping, hand/finger support, root motion, reload/aim/fire poses and deformation. Do not merge animation libraries without clip-by-clip validation.
7. Keep first-person arms/hands as a distinct deliverable. Neither a full-body rig nor a WeaponR socket proves that an FPS viewmodel is ready.
8. Import into Godot and run the same animation, weapon, equipment, save/load and Android profiling tests for both variants.
9. Only after every gate passes, promote the generated assets from candidate to approved and add exact files/hashes to the asset manifest.

## Zero-budget rule

The project asset budget is currently ৳0. No paid packs, subscriptions, credits, marketplace purchases or donations are to be proposed as dependencies. Free tiers that require paid credits for export are not acceptable. If a required production asset cannot be found or generated within this constraint and the quality gate, leave the slot open and continue research rather than lowering the visual standard.

## Evidence boundary

All information above comes from public project/source pages and their published licence descriptions. No Ara, Marrow, Vinish or Mint model binary was downloaded during this research. No file hashes, generated outputs, Godot imports, animation retarget tests or Android performance results exist for these candidates.