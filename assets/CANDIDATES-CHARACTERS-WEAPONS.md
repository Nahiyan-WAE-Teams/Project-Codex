
## Additional tactical character sources researched (2026-12-13)

| Candidate | Source facts | Decision |
|---|---|---|
| Special Forces Soldier | [Mint model page](https://mint.gg/free-3d-models/special-forces-soldier); CC0-1.0; downloadable GLB; 19,148 triangles; 1 mesh, 1 material, 3 embedded textures; 1.8 MB; dark tactical gear, helmet/NVG, balaclava, vest, gloves, knee pads and boots. | **Visual candidate only, not an animation-ready character.** The publisher's technical page explicitly says it is a static mesh with no skeleton, skin weights or clips. Could be a modelling/rigging reference or a static scene figure after review, but not an enemy/player runtime character until properly rigged and weighted. No archive downloaded or checksum pinned in this pass. |
| Character Soldier (Mini Arena) | [CodeLove model page](https://models.codelove.in/models/mini-arena-character-soldier/); CC0-1.0; single GLB; 513 triangles; 889 vertices; one texture; rigged skeleton; publisher lists 10 compatible animation clips and a 2.2 MB complete pack. | **Engineering-only candidate.** Extremely low-poly and visibly stylised, unsuitable for the grounded final art direction. Could be a tiny rig/import test fixture, but it is not needed to validate the existing 66-joint KinemIQ mannequin. No archive downloaded or checksum pinned in this pass. |

Mint's broader CC0 soldier/tactical catalogue reports 18-20k triangle realistic models and direct GLB downloads, but model-by-model technical inspection is mandatory. Do not assume every model is rigged: the Special Forces Soldier page explicitly confirms it is unrigged. Source: [realistic soldier catalogue](https://mint.gg/free-3d-models/collection/warriors-and-soldiers/realistic).

### Character acquisition decision
Do not add either model to the production manifest yet. A static tactical mesh is not a substitute for a deformable character, and a 513-triangle stylised rig would lower the visual bar. The next acquisition should be a CC0/compatible tactical soldier model with a verified humanoid skeleton, skin weights, sensible topology around shoulders/elbows/knees, and a licence file in the exact archive. If no free candidate meets those requirements, retain the KinemIQ mannequin for rig pipeline validation and plan a custom rigged character rather than quietly accepting unsuitable art.
