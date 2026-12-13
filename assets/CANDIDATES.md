# PROJECT CODEX — First Asset Candidate Batch

**Status:** First three candidates have been downloaded from Poly Haven, checksum-verified and structurally validated as complete glTF sets. They are not yet Godot-imported or approved for final runtime use.

## Batch A: Industrial infrastructure and mission props

| Candidate | Intended use | Source evidence | Initial assessment |
|---|---|---|---|
| Modular Industrial Pipes 01 | Pipe runs, utility corridors, industrial interiors | [Poly Haven asset page](https://polyhaven.com/a/modular_industrial_pipes_01) | Downloaded and complete-glTF validated. 4,823,938 extracted bytes; source reports 12K tris. Android optimisation and import review pending. |
| Modular Airduct Circular 01 | Ventilation routes, ceilings, service spaces | [Poly Haven Industrial & Infrastructure catalogue](https://polyhaven.com/models/industrial-infrastructure) | Modular geometry; inspect exact file variants and texture sizes before use. |
| Modular Airduct Rectangular 01 | Warehouse ceilings and ventilation infrastructure | [Poly Haven Industrial & Infrastructure catalogue](https://polyhaven.com/models/industrial-infrastructure) | 45K tris in API metadata; assess whether the full set can be simplified or split into reusable pieces. |
| Barrel 02 | Warehouse storage prop | [Poly Haven asset page](https://polyhaven.com/a/Barrel_02) | Downloaded and complete-glTF validated. 421,518 extracted bytes. Godot import and material review pending. |
| Barrel 03 | Fuel and industrial storage prop | [Poly Haven asset page](https://polyhaven.com/a/barrel_03) | Downloaded and complete-glTF validated. 574,136 extracted bytes. Godot import and material review pending. |
| Industrial Pipe Lamp | Workshop and service-room lighting prop | [Poly Haven asset page](https://polyhaven.com/a/industrial_pipe_lamp) | 9K tris; 45.75 MB source download. Keep only if its silhouette materially improves environment readability. |
| Portable Generator | Backup power objective and industrial set dressing | [Poly Haven Industrial & Infrastructure catalogue](https://polyhaven.com/models/industrial-infrastructure) | Recent catalogue entry. Inspect actual mesh, texture set, file size and licence page before selection. |
| Security Camera 01 / 02 | CCTV hardware and surveillance objectives | [Poly Haven Industrial & Infrastructure catalogue](https://polyhaven.com/models/industrial-infrastructure) | Directly relevant to surveillance missions. Must check mounting variants, mesh detail and whether the model is suitable for close-up views. |
| Concrete Road Barrier 01 / 02 | Perimeter control and road checkpoints | [Poly Haven Industrial & Infrastructure catalogue](https://polyhaven.com/models/industrial-infrastructure) | Reusable modular cover/perimeter prop. Check dimensions and collision simplification. |

Poly Haven states that its assets are CC0. Individual asset pages and metadata still need to be retained in the provenance record. The API also requires a clear Poly Haven credit when its live API is used in a product/service, plus a unique User-Agent.

## Import and mobile review gates

For every selected asset:
1. Record the exact asset identifier, author, source page and licence URL.
2. Obtain the exact file URL and inspect available formats. Prefer glTF/GLB where available for Godot.
3. Record the exact download size and publisher file metadata.
4. Calculate SHA-256 from the actual downloaded bytes. Never derive or guess it from a different publisher hash.
5. Inspect archive contents and remove unused source formats from the runtime import.
6. Check scale, pivots, normals, UVs, material count, texture dimensions, polygon count and collision needs.
7. Create a Godot import test and measure memory and frame-time cost on the target Android device before accepting it.

## Not in Batch A

Character rigs, weapon models, weapon animations, vehicles, helicopter assets, terrain sets, audio, UI and hacking-interface artwork are separate batches. They need dedicated compatibility and licensing checks. Do not force unrelated art styles into the same game.


## First-batch verification record

- GitHub Actions run: [49119372272](https://github.com/Nahiyan-WAE-Teams/Project-Codex/actions/runs/49119372272)
- Review artifact: `project-codex-polyhaven-batch-8` (expires 2026-12-27).
- The resolver packages external glTF buffers/textures with their model and validates every referenced dependency before declaring success.
- Remaining candidates in the table are research-only and have not been downloaded.


## Realistic military environment and vehicle source research (2026-12-13)

| Candidate source | Verified source facts | Decision |
|---|---|---|
| [Mint — Realistic FPS and Military Props](https://mint.gg/free-3d-models/collection/fps-and-military-props/realistic) | Catalogue reports 52 realistic CC0 models, 1,473–19,982 triangles, GLB with embedded PBR materials/textures on individual pages. Includes barricades, containers, crates, fuel drums, radios, generators and turrets. | High-priority discovery source for static props. Exact item page, actual geometry, textures and CC0 evidence still required for each selection. |
| [Mint — Realistic Military Vehicles](https://mint.gg/free-3d-models/collection/military-vehicles/realistic) | Catalogue reports 23 realistic CC0 models, 18,646–19,980 triangles, GLB. | Candidate source for static vehicle meshes. Exact pages must be inspected for dimensions, materials, interior detail, wheel/door/rotor rigging and animation support. |
| [Mint — Attack Helicopter](https://mint.gg/free-3d-models/attack-helicopter) | CC0-1.0; 2 MB GLB; 19,600 triangles; 1 mesh, 1 material, 3 textures; described as static. | Promising visual/mesh candidate only. Rotor, doors, landing gear and flight animation would need authored rigs/animation; no assumption of interactivity. |
| [Mint — Realistic Game Props and Environment Assets](https://mint.gg/free-3d-models/collection/game-props-and-environment-assets/realistic) | Catalogue reports 110 realistic CC0 models, 1,986–19,976 triangles, GLB. | Candidate discovery source for set dressing. Exact model-by-model inspection required. |

These catalogue pages are source indexes, not bulk approval. Do not download mixed-style bundles or add catalogue entries to the manifest without exact item-level inspection.
