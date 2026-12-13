# PROJECT CODEX — Free Character Asset Pipeline Research

**Research date:** 2026-12-13  
**Budget constraint:** ৳0. No paid assets, subscriptions, purchases or credit-based services.  
**Status:** Candidate research only. No new character files downloaded, hashed, imported or approved.

## Decision context

The playable protagonist must be selectable as male or female. Both variants must meet the same realistic modern-military visual standard and support equivalent gameplay. The project must not lower its art bar to obtain a convenient free rig.

The strongest route found so far is to generate or assemble two compatible realistic human bases, then fit a shared tactical equipment system and validate both. A model generator is a pipeline candidate, not proof that its output is production-ready.

## Candidate A — Ara 3D Gen / MakeHuman pipeline

- Primary upstream: [olatunde85/3d-gen](https://github.com/olatunde85/3d-gen), pinned for the first PROJECT CODEX evaluation to commit [c89f630](https://github.com/olatunde85/3d-gen/commit/c89f63078333b91d98b051aeebdf931015e0b374). The separately inspected [Jijjy/humanoid-maker](https://github.com/Jijjy/humanoid-maker) is a fork and is not the source pinned by our workflow.
- Code licence: MIT. Character data: MakeHuman-derived CC0-1.0, as stated in the upstream README and bundled `scripts/ASSETS_LICENSE.txt`. The licence file separately describes CMU motion-capture terms and acknowledgement requirements.
- The pinned upstream source documents 900+ morph targets, 219 detail sliders, 20 photo-based skin options, male/female body controls, and low/medium/high mesh detail levels from approximately 5K to 120K triangles.
- The pinned source documents 78 character presets, 44 outfit styles, and 261 animations. The `The Soldier` preset includes a fatigue shirt, fatigue pants, combat boots, tactical vest, helmet and belt. The source parameter model defines gender as 0=female and 1=male, so the same soldier outfit/gear configuration can be exported with a female body parameter. This is a generation hypothesis that must be visually tested, not an approved character pair.
- The CLI supports deterministic export from JSON parameter files, including GLB, rigged modes, animation clips and detail-level overrides. The project documentation states that Godot 4 loads its rigged animated GLB directly. Upstream test claims are not PROJECT CODEX test results.
- The game rig is documented as 65 bones with Mixamo-style names, optional facial bones and a `WeaponR` socket. The shooter set includes pistol and rifle idle/aim/fire, rifle reload, aiming locomotion, sprint, crouch aim, grenade throw and death clips. This is a much closer fit than the earlier 24-bone or 17-bone candidates, but actual weapon hand contact and animation quality remain to be reviewed.
- Setup requires Node 20+, Git and approximately 420 MB of MakeHuman source data, with a generated asset library. We can run it in GitHub Actions and keep generated GLBs as temporary workflow artifacts rather than building assets on the Android phone.
- No first-person arms/viewmodel are proven by the full-body generator export. A `WeaponR` socket is not a first-person weapon rig.

**Assessment:** Highest-potential route for a matched male/female tactical pair. It has a dedicated soldier preset, a gender parameter and the same rig/export system for both variants. Risks remain: face realism, hands, anatomy, female tactical gear deformation, vest/helmet clipping, texture quality, high-detail mesh cost, actual shooter animation quality and first-person arms. Generated outputs must be inspected before any production approval.

**Decision:** Advance to controlled GitHub Actions generation. The source revision and parameters are pinned in PROJECT CODEX. Generated outputs remain candidates until visual review, animation checks, Godot import and Android profiling pass.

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