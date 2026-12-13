
## First firearm asset sources researched (2026-12-13)

| Candidate | Verified source facts | Decision |
|---|---|---|
| CodeLove Animated FPS Guns collection | [Rifle page](https://models.codelove.in/models/q-fps-guns-rifle/) identifies CC0-1.0, a rigged GLB with 1,912 triangles, and a six-model collection (rifle, revolver, pistol, shotgun, sniper rifle and compact SMG). The page describes a 248 KB collection ZIP and a separate complete pack with 10 animation clips plus licence. Individual models have low-poly, flat-colour presentation. | **Useful integration fixture, not final weapon art.** It is the clearest small GLB rig candidate found so far. Must acquire exact archive and inspect its actual animation names/tracks before assuming firing/reload support. No download or checksum recorded yet. |
| Quaternius Animated Guns Pack | [Official Quaternius page](https://quaternius.com/packs/animatedguns.html) shows six animated low-poly gun models, CC0, in FBX/OBJ/Blend. | Candidate for mechanism/animation reference. No first-person arms. Exact download archive and animation tracks remain unverified. |
| LiminalProps Free TT-33 Pistol | [itch.io page](https://liminalprops.itch.io/free-animated-tt-33-pistol-hd-pbr-fps-weapon-with-arms) lists a PBR pistol, rigged first-person arms, eight animations and five SFX in GLB/FBX. Its terms allow game use but prohibit standalone asset/pack redistribution; credit is appreciated, not required. | **Potentially strong first-person integration candidate**, but not CC0 and its licence needs a separate explicit review before adding to the current CC0-only manifest. Large download (153 MB) and AI-assisted disclosure; inspect content and exact terms before use. |
| CC0 Flat Guns West/East | [West](https://pichuliru.itch.io/cc0-flat-guns-west) and [East](https://pichuliru.itch.io/cc0-flat-guns-east) pages describe ten rigged weapon models each, attachment bones, and Blend/FBX/GLB/OBJ. | CC0 and technically useful for attachment socket testing, but stylised/low-poly. Exact archive download and included licence must be verified. |

### Weapon acquisition decision
Keep firearm mesh, weapon mechanism animation, first-person arms, hand pose/IK, muzzle/slide/bolt/reload choreography and sound as separate acceptance requirements. A rigged gun model does not prove a useful FPS viewmodel, and a weapon-only animation does not provide arms. The next weapon batch should begin with one complete pistol/rifle test set, inspect its actual clips, and only then scale to the wider arsenal. Do not put non-CC0 LiminalProps files into the CC0-only manifest without changing the licensing workflow and recording the exact redistribution restrictions.


## Global production art gate (2026-12-13)

The user's non-negotiable requirement applies to every asset category, not only characters: all production assets must look realistic and belong to one grounded modern military visual identity. Reject Minecraft-like, Roblox-like, toy-like, cartoonish and deliberately simplistic low-poly presentation. Optimised realistic meshes are acceptable when the rendered result remains credible. This applies to humans, weapons, vehicles, aircraft, buildings, interiors, terrain, vegetation, props, equipment, electronics, effects and UI presentation.

A candidate is not production-approved from its marketplace thumbnail or licence label. Inspect actual geometry/render, texture/material quality, scale, topology, rigging/weights and animation compatibility where relevant, plus Godot import and Android performance. A realistic but unrigged soldier is not a production character; a rigged but stylised soldier fails the visual gate.


## Realistic CC0 human model research (2026-12-13)

| Candidate | Verified facts | Decision |
|---|---|---|
| [Mint — Army Soldier in Desert Camouflage](https://mint.gg/free-3d-models/army-soldier-in-desert-camouflage) | CC0-1.0; commercial use, modification and redistribution permitted; GLB 2.3 MB; 19,266 triangles; 1 mesh, 1 material, 3 embedded textures; approximately 1.91 m tall; realistic tactical uniform, helmet, plate carrier, radio, knee pads and boots. The model page explicitly states it is static: no skeleton, skin weights or animation clips. | **Strong visual reference / possible rigging base, not production-ready character.** It must not be treated as animated. Rigging and deformation would need to be authored and tested; inspect mesh topology and material detail after acquisition. Exact model page and CC0 evidence retained. No binary download or SHA-256 recorded. |
| [Mint — Realistic Warriors and Soldiers catalogue](https://mint.gg/free-3d-models/collection/warriors-and-soldiers/realistic) | Catalogue reports 68 realistic models, mostly 18K–20K triangles, GLB and CC0. | Candidate discovery index only. Every exact model page must be checked for rigging, texture quality and licence before approval. |
| [Vinish — Rigged Sci-Fi Soldiers](https://vinish.dev/free-3d-models/sci-fi-soldiers) | CC BY 4.0; commercial use and modification allowed with credit; 17-bone skinned humanoid models, 19K–32K triangles, idle/walk/run. | **Technical rig candidate, not final art direction.** Sci-fi appearance does not meet the grounded modern military requirement without substantial redesign; limited skeleton/animation coverage must be assessed. |

Important: realistic static human meshes are not interchangeable with animated player/enemy models. A production character must pass anatomy, rig, skin-weight, deformation, animation retargeting and close-range visual tests. Do not lower the visual standard merely because a model is CC0.

## Matched male/female protagonist asset research (2026-12-13)

The selectable protagonist feature requires two equally credible, realistic human characters. A matching pair is preferred, but do not sacrifice the global visual standard, rig quality or licence safety to obtain both from one pack.

| Candidate | Verified source facts | Decision |
|---|---|---|
| [Realistic Human Characters — Male + Female (gamedesignsxdx)](https://gamedesignsxdx.itch.io/realistic-human-characters) | Paid pack ($24.99 minimum at time of research), six GLB variants plus FBX/OBJ/Blender source and textures. Includes one male and one female, each with two clothed variants and a base body. Each GLB has a 53-joint skin. Approx. 96,708–154,660 triangles per full variant. No animation clips. Page says inspect included README and licence; commercial terms are not fully reproduced on the public listing. | **Closest matched-pair candidate, not approved yet.** Outfits are civilian, not tactical. Exact included licence must be inspected before purchase/use. High polygon counts need retopology/LOD and mobile profiling. Rig deformation and Godot import remain untested. No purchase/download made. |
| [Diverse Rigged Character Pack Vol. 1 — DevallAssets](https://devallassets.itch.io/diverse-rigged-character-pack-vol-1-9-game-ready-humans) | Paid CC0 pack ($19.99 minimum at time of research), 9 GLB/Blend humans, male and female variants, 53-bone rigs, embedded PBR textures, 15K–22K vertices per character. Clothing is casual everyday apparel, not tactical. | **Promising CC0 human base/secondary cast source, not yet protagonist-approved.** Seller's realism claim needs direct visual inspection. Tactical gear and outfit adaptation would be substantial. Purchase/download not made; no binary/hash or Godot test. |
| [Rigged Characters Sampler — akuyzer](https://akuyzer.itch.io/rigged-characters-sampler-free) | Free; stated usable in personal and commercial projects, with no raw-file resale/redistribution. GLB/FBX, embedded PBR textures, skeleton and skin weights. Includes outdoor man, rugged man and police officer; no female character, no animation clips. AI-assisted disclosure. | **Not a matched pair.** Could be an NPC/rig fixture only after visual and licence review. No download/checksum. |
| [EvonX free rigged characters](https://evonx.ai/free-game-assets/rigged-3d-characters) | Page states CC0, 24-bone humanoid skeleton, 12 clips in one GLB. The page explicitly describes mannequin-style segmented characters with rigid skinning. | **Rejected for production protagonists.** Segmented rigid skinning and mannequin style fail the realistic-human requirement. |
| [Grab3D Man Base Mesh](https://grab3d.com/models/characters/man-base-character/) | CC0 page lists 4K PBR, high-detail 262,348 triangles, separate rigged version and walk/run clips; rigged GLB 11 MB. Male only on this listing. | **Male-only technical candidate.** Excessive source density needs mobile optimisation; no compatible female pair verified. Page metadata and included licence file must be checked against actual download before approval. |

### Current acquisition conclusion
No candidate in this research batch meets every protagonist acceptance gate. The gamedesignsxdx pack is the closest same-pack male/female rigged pair, but its public listing does not expose the full licence terms, its clothing is not tactical, and its models are high-poly. DevallAssets has a clear CC0 claim and both genders but civilian clothing and realism still require inspection. Do not purchase, download or approve either without explicit budget approval and exact licence/content verification.

### Required protagonist asset acceptance
- Both male and female models must be genuinely realistic and visually equivalent in quality/detail.
- Full-body third-person meshes plus dedicated first-person arms/hands or a validated shared viewmodel strategy.
- Compatible humanoid skeleton mapping to the existing KinemIQ 66-joint animation source, with retarget/deformation tests; do not assume bone count alone proves compatibility.
- Skin weights and deformation inspected at shoulders, elbows, wrists, hips, knees, ankles, neck and fingers.
- Tactical clothing and gear must fit each body correctly; no simple scaling of one gender's outfit onto the other without deformation/fit checks.
- Weapon grip, reload, aim, climb, crouch, sprint, hit reaction, death/recovery and interaction coverage.
- Commercial use, modification and in-game redistribution rights verified for the exact model, textures, clothing, hair, rig and all dependencies.
- LODs, texture budgets, mesh budgets and Android performance validated on the target device.
- Selection persists by stable character ID in campaign saves; gameplay stats, hitbox rules, equipment capacity, mission access and progression remain identical.
