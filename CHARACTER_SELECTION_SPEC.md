# PROJECT CODEX — Protagonist Character Selection and Asset Specification

**Status:** Approved design specification; implementation and asset acquisition pending.

## Player-facing feature

At the start of a new campaign, the player chooses one of two playable protagonist presentations: male or female. The choice is stored as a stable character ID and persists through campaign saves, checkpoints, mission transitions and cinematics. Initial scope locks the choice for that campaign; changing it requires starting a new campaign unless a later design decision explicitly adds safe switching.

Both options have identical gameplay capabilities, movement tuning, collision/hitbox rules, health, weapon handling, equipment capacity, mission access, objectives, rewards and progression. This is a character identity choice, not a class or difficulty choice.

## Visual standard

Both characters must meet the global realistic modern-military art direction. They must have believable adult human anatomy, facial features, hands, body proportions, realistic tactical clothing and equipment, high-quality PBR materials and consistent detail. Neither option may be visibly lower quality, less detailed or less complete than the other.

No Minecraft-like, Roblox-like, cartoonish, toy-like, mannequin-segmented or deliberately simplistic low-poly character art is acceptable for the playable protagonists.

## Required asset components

- Full-body third-person character mesh for gameplay and cinematics.
- Dedicated first-person arms/hands/viewmodel for each protagonist, or a demonstrably compatible shared system that preserves correct anatomy, sleeves, gloves and wrist transitions.
- Skeleton, skin weights and validated animation retarget mapping.
- Correctly fitted tactical clothing, vest, pouches, belt, helmet, gloves, boots and optional mission-specific gear.
- Materials and textures with complete provenance and licence evidence.
- Collision/hitbox configuration that preserves gameplay parity.
- LODs and texture variants appropriate for Android.

## Animation compatibility

The existing KinemIQ animation pack is a CC0 engineering animation foundation with a 66-joint mannequin skeleton. Do not assume a new model is compatible merely because it is humanoid or has a similar bone count. Validate retarget mapping, root motion expectations, bone roll/orientation, hand/finger support, skin weights and deformation.

Both characters must pass the same tests for idle, walk, run, sprint, crouch, prone if implemented, jump, climb, weapon raise/lower, aim, fire, reload, weapon switch, hit reactions, death/recovery, interaction, vehicle entry/exit and all campaign cinematics where applicable.

## Runtime architecture

- Store a stable identity key such as operative_male or operative_female in campaign save data.
- Use a data-driven character definition resource for scene/model references, viewmodel references, voice set and cosmetic defaults.
- Keep gameplay logic, stats, input, inventory, weapon systems, mission state and save schema independent of the selected mesh.
- Use shared gameplay animation contracts and explicit per-character retarget profiles where skeleton differences require them.
- Ensure all equipment attachment sockets and weapon hand poses are mapped and validated for both models.
- Selection UI must preview the actual in-game quality and show the selected identity clearly; selection must not imply stat differences.

## Licence and release requirements

Only acquire assets with individually verified commercial use, modification and in-game redistribution permissions. Record exact source, licence version/URL, creator, attribution obligations, dependency licences and SHA-256. Do not accept a marketplace tag or a search result as licence proof. Do not purchase paid packs without explicit budget approval. Do not place raw assets with restrictive redistribution terms in the public GitHub repository.

## Acceptance gates

1. Source and licence evidence verified for both models and all included dependencies.
2. Actual downloaded model files inspected, with checksum and provenance retained.
3. Visual parity review confirms equal realism and production quality.
4. Skeleton, skin weights and animation retargeting pass deformation tests.
5. First-person arms, hand poses and all weapon interactions pass.
6. Tactical equipment fit and attachment points pass for both models.
7. Godot import and Android profiling pass.
8. New-campaign selection, save/load, checkpoint and mission-transition persistence pass.
9. Gameplay parity tests confirm no hidden stat, hitbox, equipment or progression differences.

**Current status:** Design approved. No male/female protagonist pair has been acquired, imported, integrated or tested. The feature is not implemented.
