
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
