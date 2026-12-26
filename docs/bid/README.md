# HMGCC Co-Creation — Counterfeit Phone Finder Bid, Condensed PoC & 12-Week Delivery Package

> **Active Challenge:** HMGCC Co-Creation — *Challenge: Counterfeit phone finder* (`78b7c162_723371b5_1796036144.pdf`, OFFICIAL)  
> **Proposal Codename:** **PHOTON-TOPO** (*Physics-Guided Procedural Threat-Mutation & On-Premises Macro-Topological X-Ray Verification Engine*)  
> **Stage 1 Deadline:** **Thursday 14 January 2027** (`<= 1 Page OR 1 Slide`, Desirability rubric)  
> **Stage 2 Deadline:** **Thursday 4 February 2027** (`<= 6 Pages OR 6 Slides`, `£60,000 ex-VAT` cap, 12-week delivery via **Cranfield University**)  
> **Standalone OpenSpec Change:** [`../../openspec/changes/2026-12-26-hmgcc-jan14-poc-and-bid-v1/proposal.md`](../../openspec/changes/2026-12-26-hmgcc-jan14-poc-and-bid-v1/proposal.md) (`TRL 4` Day-0 Baseline → `TRL 5` Mandatory Floor → `TRL 6` Week-12 Handover → `TRL 7/8` Border Pilot in [`../plans/PLAN-01-COUNTERFEIT-PHONE-FINDER-3D-CBCT-AND-BORDER-PILOT.md`](../plans/PLAN-01-COUNTERFEIT-PHONE-FINDER-3D-CBCT-AND-BORDER-PILOT.md))

---

## 1. Competition Timeline & Key Parameters (`78b7c162` Ground Truth)

| Milestone / Parameter | Official HMGCC Co-Creation Specification | PHOTON-TOPO Readiness Status |
| :--- | :--- | :--- |
| **Stage 1 Competition Opens** | Monday 7 December 2026 | Open |
| **Clarifying Questions Deadline / Published** | Tuesday 5 January 2027 / Friday 8 January 2027 *(no briefing event; email `cocreation@hmgcc.gov.uk`)* | 3 technical clarifying Qs drafted in [`STAGE1-JAN14-PITCH.md` §4.2](./STAGE1-JAN14-PITCH.md) |
| **Stage 1 Competition Closes** | **Thursday 14 January 2027** (`<= 1 page or 1 slide`, Desirability) | **Ready** — both 1-Page & 1-Slide variants in [`STAGE1-JAN14-PITCH.md`](./STAGE1-JAN14-PITCH.md) |
| **Stage 1 Outcome & Stage 2 Opens** | Friday 22 January 2027 | Ready |
| **Stage 2 Competition Closes** | **Thursday 4 February 2027** (`<= 6 pages or 6 slides`, `cocreation@hmgcc.gov.uk`) | **Ready** — 6-page-budgeted proposal + W1–W12 spec in [`STAGE2-12-WEEK-SPECIFICATION.md`](./STAGE2-12-WEEK-SPECIFICATION.md) |
| **Stage 2 Outcome Notification** | Thursday 11 February 2027 | Scheduled |
| **Pitch Day (Milton Keynes, 20-min + Q&A)** | Tuesday 2 March 2027 *(Final funding decision: Wednesday 3 March 2027)* | Live offline demo (`scripts/cli/run_hmgcc_poc_demo.py` + UKIC console & Marimo workbench) ready |
| **Commercial Onboarding (1h MS Teams)** | Friday 5 March 2027 *(contracted via **Cranfield University**)* | ADR-004 Option C `Apache-2.0` / royalty-free carve-out ready |
| **Target 12-Week Project Kick-Off** | **Friday 19 March 2027** (`£60,000 ex-VAT` fixed firm-price, 3 × 4-week Agile sprints) | W1–W12 sprint plan, BOM, and `TRL 4 → TRL 6` gates locked |

---

## 2. Bid, Architecture & Governance Index

| Document | Purpose & Contents |
| :--- | :--- |
| **[`STAGE1-JAN14-PITCH.md`](./STAGE1-JAN14-PITCH.md)** | Submission-ready **1-Page Executive Pitch** + **1-Slide Visual Blueprint** for 14 January 2027, pre-Jan-5 clarifying questions, and Stage 1 Desirability self-audit. |
| **[`STAGE2-12-WEEK-SPECIFICATION.md`](./STAGE2-12-WEEK-SPECIFICATION.md)** | **Part A**: Strictly 6-page-budgeted Stage 2 Technical & Commercial Proposal (`£60,000 ex-VAT`). **Part B**: Granular `W1–W12` work packages, 14-model cohort, hardware BOM, wired air-gap/CE+ posture, and Condensed PoC → Week 12 conversion map. |
| **[`ARCHITECTURE-AND-OSS-INTEGRATION.md`](./ARCHITECTURE-AND-OSS-INTEGRATION.md)** | Polychromatic Beer-Lambert / `gVirtualXRay` synthesis, `.dcs` (NEMA DICOS) + `.hif` + lossless codecs, macro-topological graph verification, local `Unsloth Gemma 4` + BAML zero-egress firewall, 5-stage Dagster lakehouse, 18 Bonneagar stacks, and all **6 HMGCC/GCHQ/UKIC OSS integrations**. |
| **[`IP-LICENSING-AND-TRL-EVIDENCE.md`](./IP-LICENSING-AND-TRL-EVIDENCE.md)** | Cranfield University commercial IP alignment, **ADR-004 Option C** surgical `Apache-2.0` deliverable carve-out vs `BUSL-1.1 v2` OSINT boundary, `deliverable_to_hmgcc=True` vs `False` dataset firewall, and UKRI/STFC `TRL 4 → TRL 7` evidence matrix. |
| **[`TRL-COMPLIANCE.md`](./TRL-COMPLIANCE.md)** | Verbatim 9-level UKRI/STFC TRL scale, BAML `ExtractTRLAssessment` invariants, and `scripts/cli/trl_assess.py` automated assessment rules across all 6 active OpenSpec changes. |
| **[`../plans/00-FIVE-FUTURE-BEST-PLANS-MASTER-STRATEGY.md`](../plans/00-FIVE-FUTURE-BEST-PLANS-MASTER-STRATEGY.md)** | Multi-bid & commercial scaling strategy connecting this Jan 14 bid (`PLAN-01`) to CNI PCB assurance (`PLAN-02`), Defence wargaming audio (`PLAN-03`), 4 GB VRAM analyst workstations (`PLAN-04`), and the Sovereign Enclave Appliance (`PLAN-05`). |

---

## 3. Standalone Repository Implementation Surfaces

| Surface | Standalone Path (`/Users/cianmacandeisigh/dev/hmgcc`) | Description |
| :--- | :--- | :--- |
| **Condensed PoC & Audio Engines** | `meaisinfhoghlaim/hmgcc_poc/` · `meaisinfhoghlaim/wargaming_audio/` | Polychromatic Beer-Lambert X-ray synthesis, `.dcs`/`.hif`/`.tiff`/`.bmp`/`.jpg`/`.png` codecs, 4-class threat mutator, macro-topological verifier, air-gap Gemma 4 wrapper, plus 18-speaker wired wargaming `.odt` engine. |
| **Typed BAML Schemas** | `baml_src/` (`hardware_forensics.baml`, `trl_assessment.baml`, `oss_governance.baml`, `wargaming_audio.baml`, `smart_assistant.baml`) | Compile-time typed extraction & readiness contracts validated via `baml-cli check --from baml_src`. |
| **5-Stage Data & Agent Fleet** | `dlt_sources/` · `cocoindex_flows/` · `orchestration/` · `motherduck/` · `agents/` | DLT ontologies + OSINT allowlist, CocoIndex 1.4 incremental flows, 5-layer Dagster `Definitions`, MotherDuck/DuckLake SQL Dives, `agents/tools/hmgcc_integrations.py`, and 6 grounded HMGCC agents. |
| **18 Bonneagar Stacks** | `bonneagar/stacks/` (`hmgcc-poc`, `hmgcc-web`, `hmgcc-dagster`, `bailo`, `gaffer`, `stroom`, `cyberchef`, `lakehouse`, etc.) | 6-file `GOLD_STANDARD` sovereign Komodo v2 + Pangolin EE 1.28.3 stacks + `compose.airgap.yaml` (`internal: true`) + `scripts/devops/package-airgap-bundle.sh`. |
| **UKIC Web Console, Marimo & CLI** | `web/apps/hmgcc-console/` · `web/hono-api/` · `notebooks/` (`00`..`02`) · `scripts/cli/run_hmgcc_poc_demo.py` | UKIC `ic-ui-kit` React/Vite + Hono AG-UI 1.0 console, 3 reactive Marimo notebooks, and reproducible offline CLI benchmark runner. |
| **OpenSpec v2.3 Governance** | [`../../openspec/AGENTS.md`](../../openspec/AGENTS.md) | 6 canonical capability specs + 6 strictly validated changes (`2026-12-26-hmgcc-jan14-poc-and-bid-v1` + `plan-01` .. `plan-05`). |

---

## 4. Master Conversion Checklist: Condensed PoC (`TRL 4`) → 12-Week Contract Deliverable (`TRL 6`)

- [x] **Gate 0 — Day-0 Condensed PoC & Standalone Sovereign Repo (`TRL 4`, Completed)**:
  - Polychromatic Beer-Lambert synthetic X-ray generator (`12` models / `5` OEMs, `.dcs`/`.hif`/`.jpg`/`.tiff`/`.bmp`/`.png` codecs), 4-class macro-implant mutator, topological graph verifier (`60`-scan benchmark: `100.00%` make/model accuracy, `F1=1.0000`, `FPR=0.0000`, `IoU=0.8740`, `~31.1 ms/scan`, `~3.21 s` E2E), fail-closed `deliverable_to_hmgcc=True` IP gate, local Gemma 4 zero-egress wrapper, Bailo/Gaffer/Stroom/CyberChef/Device-Security exporters, 18 `GOLD_STANDARD` stacks (`compose.airgap.yaml`), UKIC web console + 3 Marimo workbenches, and Stage 1/2 bid docs validated.
- [ ] **Gate 1 — Pre-Submission & Stage 1 / Stage 2 Portal Actions (`Jan – Mar 2027`)**:
  - Submit 3 clarifying questions to `cocreation@hmgcc.gov.uk` by **5 January 2027**; upload 1-page Stage 1 pitch by **14 January 2027**; submit 6-page Stage 2 proposal by **4 February 2027**; deliver 20-min live offline demo at Milton Keynes Pitch Day on **2 March 2027**; complete 1h Cranfield MS Teams onboarding on **5 March 2027**.
- [ ] **Gate 2 — Sprint 1 (`W1–W4`, `19 Mar – 16 Apr 2027`): Multi-Format Scanner Loaders & 28k Royalty-Free `gVXR` Corpus**:
  - Build segmented 3D `.STL` assemblies for 14 models across 5 OEMs/ODMs from FCC post-180d photos, OEM specs, and Fairphone schematics; generate 28,000+ GPU `gVirtualXRay` + `TIGRE` 2D/3D scans into `LanceDB v2.2` (Blob V2) with Bailo Data Card v2 sign-off.
- [ ] **Gate 3 — Sprint 2 (`W5–W8`, `17 Apr – 14 May 2027`): Physical `Sim2Real` Calibration & Mandatory `TRL 5` Milestone**:
  - Scan physical genuine & counterfeit/modified handset specimens; calibrate `Sim2Real` attenuation & temperature-scaled confidence (`ECE < 0.04`); surpass **`>85%` accuracy** on independent holdout validation scans with local quantized Gemma 4 visual+text explanations.
- [ ] **Gate 4 — Sprint 3 (`W9–W12`, `15 May – 11 Jun 2027`): Air-Gap Customs Console, `<2h` Retraining & `TRL 6` Handover**:
  - Package standalone UKIC `hmgcc-console` + `roxel` WebGPU 3D customs workstation via `package-airgap-bundle.sh`; pass blind `<2h` 15th-model onboarding test; deliver ADR-004 Option C `Apache-2.0` software appliance, royalty-free open dataset archive, Bailo/Gaffer/Stroom compliance bundle, and Final Technical Report on encrypted SSD media.
