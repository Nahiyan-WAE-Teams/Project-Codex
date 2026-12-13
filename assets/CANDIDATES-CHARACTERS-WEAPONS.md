# PROJECT CODEX — Character, Animation and Weapon Asset Candidates

**Status:** One animation pack has been downloaded through the checksum-pinned pipeline and structurally inspected. It is approved for the next Godot import/retarget evaluation only, not yet accepted as a production runtime asset. Other entries remain candidates.

## Art-direction constraint

PROJECT CODEX is a grounded tactical first-person shooter. The final art direction must not drift into fantasy, toy-like low-poly, or brightly stylised shooter aesthetics. Free packs may be used for rig/animation validation, greybox enemies, weapon-system integration, and selective final use only if the visual bar is met. Otherwise they are reference/engineering assets and will be replaced or heavily reworked.

## Character and rig candidates

| Candidate | Source | Verified source facts | Intended evaluation | Risk / decision |
|---|---|---|---|---|
| KinemIQ Free Humanoid Animations (GLB) | [Hugging Face dataset](https://huggingface.co/datasets/Kinemiq/free-game-animations) | CC0-1.0; 35 individual GLB animation clips; 66-joint Quaternius Universal skeleton; 30 fps; includes a mannequin GLB with three skins; archive SHA-256 pinned in the manifest | First animation import fixture; test skeleton mapping, retargeting, movement state transitions, hit reactions and death | **Downloaded and structurally inspected.** GLB v2 headers and 35 animation clips verified. No Godot import, retarget or Android performance test yet. Not a first-person weapon animation set. |
| Universal Base Characters | [Official Quaternius page](https://quaternius.com/packs/universalbasecharacters) | CC0; 6 base humanoids; humanoid rig; average 13k triangles; FBX/glTF; compatible with Universal Animation Library | Primary rig compatibility candidate for player and enemy skeleton pipeline | Stylised proportions. Not a final tactical soldier without substantial outfit/gear work. Page says only a portion is free. |
| Ultimate Modular Men Pack | [Official Quaternius page](https://quaternius.com/packs/ultimatemodularcharacters.html) | CC0; 11 characters; 24 animations; four swappable parts per character; FBX/OBJ/Blend | Evaluate soldier-like outfit options, enemy variation and animation coverage | Official page's format list does not show glTF. Confirm FBX skeleton consistency, clips, and whether the free download contains the required models. |
| Universal Animation Library | [Official Quaternius page](https://quaternius.com/packs/universalanimationlibrary.html) | CC0; 120+ humanoid animations; universal humanoid rig; tested exports for Godot, Unity and Unreal; includes root-motion and in-place variants | Compare its free standard pack with the downloaded KinemIQ retargeted set if additional clips are needed | Do not duplicate clips or pull a paid tier into the project without a separate decision. |
| Universal Animation Library 2 | [Official Quaternius page](https://quaternius.com/packs/universalanimationlibrary2.html) | CC0; 130+ additional humanoid animations; includes armed combos and parkour; tested engine exports | Secondary animation library, only if the first library lacks needed clips | Avoid duplicate clips and unnecessary animation payload. |
| Animated Characters 3 | [Kenney itch.io page](https://kenney-assets.itch.io/animated-characters-3) | CC0 1.0; one rigged animated model; four skins; idle, jump-pose and run clips; ZIP listed as 689 kB | Small comparison fixture for FBX skeleton/import and texture handling | Stylised low-poly. Useful for pipeline test, not final soldier art. |

## Weapons and first-person animation candidates

| Candidate | Source | Verified source facts | Intended evaluation | Risk / decision |
|---|---|---|---|---|
| Ultimate Guns Pack | [Official Quaternius page](https://quaternius.com/packs/ultimategun.html) | CC0; 40 gun models; FBX/OBJ/Blend | Weapon silhouette, attachment points, scale and mesh optimisation evaluation | Official page marks pack as not animated. Treat as static weapon meshes, not functioning viewmodels. |
| Animated Guns Pack | [Official Quaternius page](https://quaternius.com/packs/animatedguns.html) | CC0; six animated gun models, including P90, revolver, pistol, shotgun and sniper rifle; FBX/OBJ/Blend | Inspect animation tracks and determine whether they cover useful weapon mechanisms | “Animated” does not prove suitable first-person reload/fire/inspect animations. Must inspect tracks before acceptance. |
| Sci-Fi Modular Gun Pack | [Official Quaternius page](https://quaternius.com/packs/scifimodularguns.html) | CC0; 78 modular/assembled sci-fi gun assets; FBX/OBJ/glTF/Blend | Only consider for fictional advanced equipment or hacking-related set dressing | Futuristic style may conflict with grounded military art direction. Not a default weapon source. |

## Technical intake gates

Before a candidate can enter a production asset manifest:

1. Obtain the exact free downloadable archive or direct file from the publisher's official page.
2. Preserve the source page, publisher, exact licence evidence and the licence text included in the archive.
3. Record archive filename, byte size and SHA-256 calculated from the downloaded bytes.
4. Inventory archive contents. Exclude irrelevant formats and redundant source files from the runtime import.
5. For character rigs, record skeleton hierarchy, bone names, rest pose, scale, root bone, animation names, clip lengths, loop flags and root-motion behaviour.
6. Retarget a small animation set to one common humanoid skeleton. Check foot sliding, weapon-hand alignment, crouch posture, transitions and root motion.
7. For weapons, record dimensions, pivot/origin, forward axis, material count, texture sizes, mesh triangles and attachment points.
8. Build first-person viewmodels separately from third-person world models. A third-person weapon mesh is not automatically a usable first-person viewmodel.
9. Import into the actual pinned Godot version, then test memory, draw calls and frame time on the target Android device.
10. Only then mark the asset accepted. Keep a rejected-candidate record so the same unsuitable pack is not repeatedly reconsidered.

## Important first-person gap

The downloaded animation pack contains no weapon-specific first-person arm/hand rig or dedicated firearm fire, reload, aim, inspect, switch and malfunction clips. That system must be sourced or authored as its own asset family. Sword combat clips and third-person humanoid movement do not solve it.

## Licence evidence

- The downloaded KinemIQ archive includes README.txt, which identifies the pack as CC0 1.0 and explains that its motion is derived from Quaternius Universal Animation Library. The archive and README were inspected after checksum-verified acquisition.
- Quaternius states that each pack's licence is shown on its detail page and included as a text file in the download. Some packs use CC0 and some use QAL; the licence must be checked per pack: [Quaternius FAQ](https://quaternius.com/faq.html).
- The specific official Quaternius pages linked in this shortlist display CC0. Preserve the actual downloaded licence file before shipping.
- Kenney states that its asset-page downloads are CC0; retain the included licence file: [Kenney support](https://kenney.nl/support).

## Acquisition evidence

- Asset workflow: [run 49119848284](https://github.com/Nahiyan-WAE-Teams/Project-Codex/actions/runs/49119848284).
- Review artifact: project-codex-asset-batch-12, expires 2026-12-27.
- Committed source archive SHA-256: 64ca5ab4a92c9da079c5e88ca509391b0a58a24ccf2a1307b16e2f0fc6b23ffc.
- Artifact ZIP SHA-256: aa816d29f7d181be61fd91fee09276cac792a11e91388dc66add23c1f09767a7.
- The downloaded pack contains 35 GLB clips and one mannequin GLB. All 35 clips expose one animation each; the mannequin contains a 66-joint skin skeleton and three skins.
- No Godot import or target-device test is claimed complete.
