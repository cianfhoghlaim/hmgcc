# HMGCC Platform — TRL Compliance (UKRI / STFC Technology Readiness Level Standard)

> **Audience:** Engineers and proposal authors maintaining OpenSpec changes in `/Users/cianmacandeisigh/dev/hmgcc` who must demonstrate auditable Technology Readiness Level (TRL) maturity to HMGCC Co-Creation, Dstl, jHub, Cranfield University, UKRI / STFC, or MoD / NAO evaluators.  
> **Companion Docs:** [`../../openspec/AGENTS.md`](../../openspec/AGENTS.md) · [`../../LICENSE.md`](../../LICENSE.md) · [`./IP-LICENSING-AND-TRL-EVIDENCE.md`](./IP-LICENSING-AND-TRL-EVIDENCE.md) · [`../corpus/01-OFFICIAL-CHALLENGE-BRIEFS.md`](../corpus/01-OFFICIAL-CHALLENGE-BRIEFS.md)

---

## 1. The 9 Verbatim UKRI / STFC TRL Definitions

Per HMGCC Co-Creation FAQ #11 (*"Please see the UKRI definition for further detail"*) and the verbatim UKRI / STFC *Eligibility of technology readiness levels (TRL)* reference:

| TRL | Verbatim UKRI / STFC Definition |
| --: | :-- |
| **TRL 1** | basic principles observed and reported |
| **TRL 2** | technology concept or application formulated |
| **TRL 3** | analytical and experimental critical function or characteristic proof-of-concept |
| **TRL 4** | technology basic validation in a laboratory environment |
| **TRL 5** | technology basic validation in a relevant environment |
| **TRL 6** | technology model or prototype demonstration in a relevant environment |
| **TRL 7** | technology prototype demonstration in an operational environment |
| **TRL 8** | actual technology completed and qualified through test and demonstration |
| **TRL 9** | actual technology qualified through successful mission operations. |

---

## 2. How Standalone OpenSpec Changes Map to UKRI / STFC TRLs

Every OpenSpec change under `openspec/changes/<change-id>/` carries an explicit TRL pair (`current_trl` → `target_trl`) plus conservative governance flags:

| OpenSpec & Repository Evidence State | Heuristic `current_trl` | Interpretation |
| :--- | :-: | :--- |
| Empty sketch (no `proposal.md` / `spec.md`) | `TRL 1` | Basic principles observed only |
| `proposal.md` authored, no typed `spec.md` delta | `TRL 2` | Technology concept formulated |
| `proposal.md` + `tasks.md` + `specs/<cap>/spec.md` present, `0` tasks implemented | `TRL 3` | Analytical / typed specification PoC |
| Validated `spec.md` (`openspec validate --strict` passes) + laboratory PoC code in repo | `TRL 4` | Basic validation in a laboratory environment |
| All `tasks.md` items completed + automated pytest / stack-doctor CI gates green | `TRL 5` | Basic validation in a relevant environment |
| Packaged air-gap / enclave demonstrator (`compose.airgap.yaml` + UKIC analyst UI) verified | `TRL 6` | Prototype demonstration in a relevant environment |
| Inline operational pilot with sponsor hardware (e.g., Smiths HI-SCAN / wargame hall) | `TRL 7` | Prototype demonstration in an operational environment |
| Full qualification & security accreditation (CE+ / ISO 27001 / NCSC Assured) | `TRL 8` | Actual technology completed and qualified |
| Signed-off live mission operations across UK Government / Border Force / MoD | `TRL 9` | Qualified through successful mission operations |

---

## 3. Automated TRL Assessment Tooling (`baml_src/trl_assessment.baml` & `scripts/cli/trl_assess.py`)

1. **Typed BAML Contract (`baml_src/trl_assessment.baml`)**:
   - Exposes `ExtractTRLAssessment` returning `TRLAssessment` (`change_id`, `title`, `current_trl`, `target_trl`, `gap_analysis`, `evidence`, `recommendation`, `trl_definitions_inline`) enforcing:
     - `osint_ceiling_enforced: true`
     - `analyst_review_required: true`
     - `1 <= current_trl <= 9` and `target_trl - current_trl >= 2` (conservative multi-stage advancement horizon)
     - `licence_posture`: ADR-004 Option C `Apache-2.0` / Royalty-Free Authority Deliverable Carve-Out + `BUSL-1.1 v2` British-Isles OSINT substrate.
2. **Deterministic Static CLI (`scripts/cli/trl_assess.py`)**:
   - Walks `openspec/changes/` (excluding `archive/`), inspects `proposal.md`, `design.md`, `tasks.md`, and `specs/*/spec.md`, computes heuristic `current_trl` and `target_trl`, prints the portfolio table, and writes optional JSON reports strictly to gitignored `stedding/trl-assessments/` (or `--json` stdout):

```bash
PYTHONPATH=. /Users/cianmacandeisigh/dev/cianfhoghlaim/.venv/bin/python scripts/cli/trl_assess.py
PYTHONPATH=. /Users/cianmacandeisigh/dev/cianfhoghlaim/.venv/bin/python scripts/cli/trl_assess.py --json
```

---

## 4. Active Portfolio TRL Matrix (`openspec/changes/`)

| OpenSpec Change ID | Governing Plan / Bid | `current_trl` | 12-Week Contract Gate | `target_trl` |
| :--- | :--- | :-: | :-: | :-: |
| `2026-12-26-hmgcc-jan14-poc-and-bid-v1` | [`STAGE1-JAN14-PITCH.md`](./STAGE1-JAN14-PITCH.md) & [`STAGE2-12-WEEK-SPECIFICATION.md`](./STAGE2-12-WEEK-SPECIFICATION.md) | `4–5` | `TRL 5` floor / `TRL 6` handover | `7` |
| `plan-01-counterfeit-phone-3d-cbct-scaleup` | [`PLAN-01`](../plans/PLAN-01-COUNTERFEIT-PHONE-FINDER-3D-CBCT-AND-BORDER-PILOT.md) | `4` | `TRL 6` (Phase 1) | `8` |
| `plan-02-supply-chain-cni-pcb-assurance` | [`PLAN-02`](../plans/PLAN-02-SUPPLY-CHAIN-HARDWARE-IMPLANT-AND-CNI-PCB-ASSURANCE.md) | `4` | `TRL 6` (Lab Pilot) | `7` |
| `plan-03-defence-wargaming-audio-aar-engine` | [`PLAN-03`](../plans/PLAN-03-AIRGAPPED-DEFENCE-WARGAMING-AUDIO-AND-AAR-ENGINE.md) | `4` | `TRL 6` (`a176bba9` Floor) | `7` |
| `plan-04-sovereign-4gb-vram-analyst-workstation` | [`PLAN-04`](../plans/PLAN-04-SOVEREIGN-4GB-VRAM-GROUNDED-ANALYST-WORKSTATION.md) | `4` | `TRL 6` (`4b8684bb` Target) | `8` |
| `plan-05-dual-use-sovereign-appliance` | [`PLAN-05`](../plans/PLAN-05-DUAL-USE-SOVEREIGN-ENCLAVE-APPLIANCE-AND-COMMERCIAL-SPINOUT.md) | `5` | `TRL 7` (Customer Appliance) | `9` |
