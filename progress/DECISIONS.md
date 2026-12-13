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
| D-013 | Use a manifest-driven GitHub Actions asset pipeline; initially stage only individually verified CC0-1.0 assets with pinned SHA-256 and provenance records. | Approved |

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
