# PROJECT CODEX — Architecture and Product Decisions

This file records approved project decisions. Proposed ideas are not approved decisions until explicitly accepted by the project owner.

## Confirmed decisions

| ID | Decision | Status |
|---|---|---|
| D-001 | Project name is PROJECT CODEX. | Approved |
| D-002 | Use Godot 4 and GDScript. | Approved |
| D-003 | Android is the primary target; development is Android-first. | Approved |
| D-004 | Offline single-player game. | Approved |
| D-005 | Launch campaign target is 20 missions, with future content updates planned. | Approved |
| D-006 | One playable protagonist operates alone in the field. | Approved |
| D-007 | Support characters communicate remotely only; they never accompany the protagonist physically. | Approved |
| D-008 | Protagonist carries an advanced tactical tablet with intelligence constrained by legitimate in-game sources. | Approved |
| D-009 | Hacking interface visual direction is hybrid military-cyber. | Approved |
| D-010 | Prefer open-source/CC0 assets after checking the actual licence and recording provenance. | Approved |
| D-011 | Use GitHub Actions CI for development validation and automated tests on pushes and pull requests. | Approved |
| D-012 | Do not build/export APK or AAB packages during development; defer Android packaging to a separate, manually authorised final release gate. | Approved |
| D-013 | Use a manifest-driven GitHub Actions asset pipeline with individually verified licences, pinned SHA-256 and provenance records. | Approved |
| D-014 | At new-campaign start, player chooses a realistic male or female protagonist; both have identical gameplay and campaign access. | Approved |
| D-015 | Project asset budget is ৳0; no paid packs, subscriptions, purchases or credit-based dependencies. Maintain the realistic quality gate and use only free assets with verified game-distribution rights. | Approved |

## Provisional technical choices

| ID | Proposal | Status |
|---|---|---|
| P-001 | Start renderer evaluation with Compatibility; compare Mobile on target hardware before final selection. | Pending Phase 00 |
| P-002 | Use modular scenes, Resources, signals and explicit state ownership. | Proposed architecture |
| P-003 | Use modular mission/content packages for future updates if packaging and integrity requirements can be verified. | Pending technical investigation |
| P-004 | Approximate 2 GB installed size as a content-planning target, not a quota. | Planning target |

## Decision record template

### D-XXX — Decision title
- **Date:**
- **Status:** Proposed / Approved / Rejected / Superseded
- **Context/problem:**
- **Options considered:**
- **Decision:**
- **Consequences/trade-offs:**
- **Migration/compatibility impact:**
- **Validation/evidence:**
- **Approved by:**


## Decision: Global realistic art direction and commercial-safe asset intake

**Date:** 2026-12-13  
**Status:** Approved

All production assets across every category must use a realistic, grounded modern military visual direction. Minecraft-like, Roblox-like, cartoonish, toy-like and deliberately simplistic low-poly assets are rejected. Optimised realistic assets are acceptable only if their final in-game appearance remains credible.

Asset licensing prioritises commercial release safety from the beginning. Preferred licence is CC0-1.0. The approved intake allowlist additionally permits CC BY 4.0, MIT, Apache-2.0, BSD-2-Clause and BSD-3-Clause after item-level evidence and obligations review. Non-commercial, personal-use-only, unknown/ambiguous and unapproved share-alike/custom licences are rejected unless separately approved after legal review.

Each asset requires verified commercial use, redistribution, modification and attribution status, exact source/licence evidence, SHA-256, archive/dependency inspection, visual/technical inspection, Godot import, integration and Android-device acceptance as applicable. Status must distinguish discovery, acquisition, inspection, import, integration and device acceptance.

Reference: ASSET_QUALITY_STANDARD.md and ASSET_PIPELINE.md.


## Decision D-014 — Selectable male or female protagonist

- **Date:** 2026-12-13
- **Status:** Approved
- **Context:** The player should choose the playable human character identity rather than being forced into one fixed protagonist presentation.
- **Decision:** New campaigns offer a realistic male or female protagonist selection. Both options share identical gameplay statistics, hitbox/hurtbox rules, equipment capacity, mission access, objectives and progression.
- **Persistence:** Store a stable character ID in campaign save data. Keep it consistent across saves, checkpoints, mission transitions and cinematics. Initial scope locks selection for the duration of a campaign.
- **Asset requirements:** Each option needs a compatible realistic full-body model, first-person arms/hands/viewmodel, skeleton/animation mapping, equipment fit and optional voice/dialogue presentation. Do not assume one model can simply be scaled or reshaped into the other.
- **Trade-offs:** Additional character models, first-person arms, rigging, equipment fitting, animation QA and voice/dialogue coverage increase asset and QA workload. Shared animation contracts and data-driven identity definitions limit duplicated gameplay logic.
- **Validation:** Both variants must pass the same movement, weapon, reload, climb, injury, interaction, vehicle, save/load and cinematic tests. No implementation or runtime test has been performed yet.

## D-014 implementation specification — matched protagonist asset parity

Both selectable protagonist models must meet the same realistic art-quality threshold and support equivalent gameplay and animation coverage. Required components include third-person body, first-person arms/hands, compatible skeleton/retarget profiles, fitted tactical gear, PBR materials and Android LODs. The identity selection is saved by stable character ID and cannot alter gameplay stats, hitboxes, equipment capacity, mission access or progression. See CHARACTER_SELECTION_SPEC.md.

Research has not yet identified a fully qualifying pair. The closest candidates have material blockers: one paid pair has civilian outfits and unverified full licence terms; a CC0 pack has civilian outfits and requires direct visual review. No purchase or download is authorised by this design decision.


## Decision D-015 — Zero-budget asset acquisition

- **Date:** 2026-12-13
- **Status:** Approved by the project owner.
- **Context:** The user has no available money for project assets.
- **Decision:** PROJECT CODEX asset budget is ৳0. Do not depend on paid packs, subscriptions, credit-based export services, marketplace purchases or donations. Source assets only from free offerings whose exact commercial game-use, modification and in-game distribution terms can be verified.
- **Quality constraint:** The realistic modern-military visual standard remains unchanged. Free does not mean automatically acceptable. Reject unsuitable style, weak topology, poor deformation, incomplete rigs, missing first-person assets or unclear licensing. Leave the slot open if no candidate passes.
- **Workflow:** Prefer reproducible open-source generation and GitHub Actions where feasible. Pin tool versions and source commits, retain licence evidence, inspect dependencies and outputs, calculate hashes from actual downloaded/generated bytes, and keep candidate/acquired/imported/integrated/tested statuses distinct.
- **Validation:** This decision records the budget and policy only. No new character asset has been acquired or approved.
- **Reference:** `assets/CHARACTER-PIPELINE-RESEARCH.md` and `ASSET_PIPELINE.md`.
