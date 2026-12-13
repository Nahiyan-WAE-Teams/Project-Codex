# PROJECT CODEX Character Visual Review

**Status: CONDITIONAL CANDIDATES ONLY. Not production-approved.**

## Source and review provenance

- Character generation run: [49122742936](https://github.com/Nahiyan-WAE-Teams/Project-Codex/actions/runs/49122742936)
- Character artifact: `project-codex-character-candidates-4`
- Character artifact SHA-256: `7766e0b7ccf8ab535ca51f97bb430e00786d12c3e485eb4f8abbfabf4dc2d28c`
- Visual review run: [49125557734](https://github.com/Nahiyan-WAE-Teams/Project-Codex/actions/runs/49125557734)
- Visual review artifact: `project-codex-character-visual-review`
- Visual review artifact SHA-256: `6fb0823535f69cc573073ed61db1724c70c159a2cff269a63060c122d0e66ee6`
- Import/render environment: Blender 5.0.1, CPU Cycles, 48 samples.

The review workflow imported both actual skinned GLB files through Blender's glTF importer, rendered front/side/rear rest-pose views, and rendered one midpoint frame each for rifle low-ready, rifle aim and rifle reload. The artifact retains the PNG renders and per-character JSON import reports.

## Import and structure results

| Measure | Female | Male |
|---|---:|---:|
| Blender mesh objects | 2 | 2 |
| Armature objects | 1 | 1 |
| Vertices | 78,727 | 87,407 |
| Polygons | 143,936 | 160,026 |
| Materials | 23 | 23 |
| Embedded source images | 20 | 20 |
| Imported actions | 261 | 261 |
| Raw imported height (Blender units) | 2.6630 | 2.8074 |

Both models imported successfully. Both expose the expected rifle idle, aim and reload actions. The 69-joint skeleton and weapon socket were also present in the structural report.

The raw imported height differs by approximately 5.4%. Before gameplay integration, define one consistent world-scale and collision/hitbox policy for both selectable protagonists. The selection must not alter gameplay statistics or access.

## Visual assessment

### What is promising

- Both candidates are recognisably human, fully modelled characters rather than blocky, toy-like or mannequin placeholders.
- Both have matching camouflage clothing, helmet, tactical vest, belt, boots and a firearm prop.
- Male and female candidates share the same broad equipment style and animation inventory.
- The models have usable geometry and embedded material textures for further evaluation.
- The imported rifle low-ready, aim and reload actions produce visible posed frames.

### What still falls short of the final art bar

- Face and hand detail are not yet at the premium realism level required for PROJECT CODEX close-up views.
- The plate-carrier/vest and belt equipment read as generic padded gear. More convincing pouches, straps, buckles, seams, stitching, fabric variation and attachment detail are needed.
- Several generated equipment texture maps are 512x512. The skin and some other maps are 2048x2048. Texture quality and texel density need a deliberate pass rather than automatic approval.
- A single midpoint render does not prove an animation is good. Full playback must check transitions, foot contact, hand placement, weapon alignment, reload contact, clipping and deformation.
- The current rifle clips are third-person animation data. They do not provide a validated first-person arm/hand viewmodel.
- The renders do not establish Godot import compatibility, runtime material correctness, LOD quality, mobile memory use or Android performance.

## Acceptance decision

**Keep both as refinement candidates, not final protagonist assets.**

Do not mark either model as production-ready or import it into the production character pipeline as an approved asset yet. The next art gate is a targeted realism pass on faces, hands and tactical equipment, followed by full animation playback and male/female parity review.

The next technical gate is Godot 4 import and animation-retarget validation. First-person arms/viewmodels remain a separate required asset task. Android performance testing comes after engine integration and LOD/texture optimisation.

This review does not approve every one of the 261 clips, does not prove weapon handling correctness, and does not replace human in-engine review.
