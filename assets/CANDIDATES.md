# PROJECT CODEX — First Asset Candidate Batch

**Status:** Research shortlist only. Nothing in this file is yet approved for download or integration.

## Batch A: Industrial infrastructure and mission props

| Candidate | Intended use | Source evidence | Initial assessment |
|---|---|---|---|
| Modular Industrial Pipes 01 | Pipe runs, utility corridors, industrial interiors | [Poly Haven asset page](https://polyhaven.com/a/modular_industrial_pipes_01) | 12K tris; 103.13 MB source download. Strong modular set, but likely needs texture and geometry optimisation for Android. |
| Modular Airduct Circular 01 | Ventilation routes, ceilings, service spaces | [Poly Haven Industrial & Infrastructure catalogue](https://polyhaven.com/models/industrial-infrastructure) | Modular geometry; inspect exact file variants and texture sizes before use. |
| Modular Airduct Rectangular 01 | Warehouse ceilings and ventilation infrastructure | [Poly Haven Industrial & Infrastructure catalogue](https://polyhaven.com/models/industrial-infrastructure) | 45K tris in API metadata; assess whether the full set can be simplified or split into reusable pieces. |
| Barrel 02 | Warehouse storage prop | [Poly Haven asset page](https://polyhaven.com/a/Barrel_02) | 3K tris; 18.75 MB source download. Good candidate for a low-cost reusable prop. |
| Barrel 03 | Fuel and industrial storage prop | [Poly Haven asset page](https://polyhaven.com/a/barrel_03) | 1K tris; 22 MB source download. Attractive mobile candidate, subject to texture downsizing. |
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
