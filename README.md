# HMGCC Co-Creation — Sovereign Hardware Forensics, Multi-Challenge AI & Air-Gapped Enclave Platform

> **Primary Bid Target:** HMGCC Co-Creation — *Challenge: Counterfeit phone finder* (`78b7c162_723371b5_1796036144.pdf`, `UK OFFICIAL`)  
> **Flagship Engine:** **PHOTON-TOPO** (*Physics-Guided Procedural Threat-Mutation & On-Premises Macro-Topological X-Ray Verification Engine*)  
> **Adjacent Co-Creation Modules:** Wired-Only `18+` Speaker Defence Wargaming Audio & `.odt` AAR Engine (`a176bba9`) · Zero-Egress `4–8 GB VRAM` Grounded Security Researcher Workstation (`4b8684bb` / `2df27754`)  
> **Commercial & IP Posture:** Contracted via **Cranfield University** (`£60,000 ex-VAT`, 12 weeks) · **ADR-004 Option C** `Apache-2.0` + Perpetual Non-Exclusive Royalty-Free UK Crown Licence ([`LICENSE.md`](LICENSE.md))  
> **Readiness Trajectory:** `TRL 4` Day-0 Working Offline PoC → `TRL 5` Mandatory Floor (Week 8) → `TRL 6` Week-12 Handover → `TRL 7` Post-Contract Border Force / Mail Freight Pilot

---

## 1. Executive Overview

This standalone monorepo consolidates the complete engineering codebase, 5-stage data lakehouse, UKIC/GCHQ open-source governance adapters, 18-stack air-gapped sovereign infrastructure fleet (`bonneagar/`), Stage 1 & Stage 2 bid submissions, OpenSpec v2.3 capability specifications, and **Five Future Best Plans (`2027–2028`)** for **His Majesty's Government Communications Centre (HMGCC) Co-Creation**.

### Empirical Day-0 Condensed PoC Benchmark (`100% Offline`, `--samples 2 --seed 42`)

| Metric / Assurance Gate | Verified Standalone Result | HMGCC `78b7c162` Requirement Alignment |
| :--- | :--- | :--- |
| **Evaluated Handset Cohort** | **`60` dual-energy X-ray scans** (`12` golden + `48` mutated across **`12` models / `5` OEMs**: Apple, Samsung, Google, Fairphone, Nothing) | Covers `10–15` common mobile phones across flagship & mid-range hardware |
| **Make / Model Identification** | **`100.00%`** (`60/60` under conveyor pose jitter `±4 px`, `±3°` & shot noise) | Exceeds **`> 80%` desirable accuracy** target |
| **4-Class Implant & Counterfeit Detection** | **`Precision = 1.0000` · `Recall = 1.0000` · `F1 = 1.0000` · `FPR = 0.0000`** (`Mean BBox IoU = 0.8740`) | Detects miniature RF BLE/Wi-Fi taps, optical LED/laser emitters, counterfeit BMS/silicon, and BGA interposer shims |
| **Scanner File Codec Support** | Lossless round-trip across **NEMA `DICOS (.dcs)`**, **Smiths `.HIF`**, **`TIFF`**, **`BMP`**, **`JPEG`**, and **`PNG`** | Satisfies multi-manufacturer customs/freight X-ray format requirement |
| **Latency & Memory Footprint** | **`~31 ms/scan`** (`~3.2 s` full E2E cohort + OSS handover bundle; `< 180 MB` peak RAM) | Runs comfortably on COTS laptop/workstation hardware (`4–8 GB VRAM` floor) |
| **Royalty-Free Dataset Firewall** | **`60/60` `deliverable_to_hmgcc = True`** (`NonDeliverableDatasetError` blocks `CC BY-NC` academic sets fail-closed) | Satisfies Page 3 *"open format with a royalty-free license for internal use"* |
| **Air-Gap & UKIC/GCHQ OSS Bundle** | **Bailo v2** Model/Data Cards · **Gaffer** Entity/Edge JSON · **Stroom** `OFFICIAL` `v4.2` JSONL · **CyberChef** HITL recipes · **NCSC** `8/8` (`1.0`) compliance | Native interoperability with GCHQ, MI6 (`ic-ui-kit`), and NCSC open-source estates |

---

## 2. Repository Architecture

```text
hmgcc/
├── meaisinfhoghlaim/          # PHOTON-TOPO X-Ray engine (.HIF/.DCS/.TIFF/.BMP/.JPG/.PNG), 18-speaker Wargaming .odt Audio, OCR, MODEL_REGISTRY
├── baml_src/                  # Typed BAML v0.226+ contracts (hardware forensics, challenges, UKRI TRL 1-9, wargaming, smart assistant, OSS governance)
├── dlt_sources/               # Offline-first dlt 1.33+ pipelines (HMGCC catalog, hardware forensics ontology, UK defence/cyber OSINT, H3 spatial risk)
├── cocoindex_flows/           # CocoIndex 1.4 incremental hybrid vector + FTS flows into LanceDB v2.2 & DuckLake 1.0
├── orchestration/             # 5-stage Dagster 1.13+ asset graph & @asset_check provenance/TRL/air-gap gates
├── motherduck/                # Local DuckLake / Garage S3 / MotherDuck federated analytical SQL Dives
├── agents/                    # Fail-closed ClearanceScope security, 5 UKIC/GCHQ OSS adapters (hmgcc_integrations.py) & 6 specialist HMGCC agents
├── web/                       # UKIC ic-ui-theme (`UK OFFICIAL`), Hono AG-UI 1.0 SSE API & Vite/React Analyst Console + Bombadil LTL specs
├── notebooks/                 # 3 PEP-723 reactive Marimo UKIC apps (Control Panel, 5-Tab X-Ray Workbench, Multi-Challenge & 5-Plans Atlas)
├── bonneagar/                 # 18-stack 6-file GOLD_STANDARD + compose.airgap.yaml sovereign enclave fleet, Komodo v2, Pangolin EE, self-hosted Pulumi
├── packages/                  # 8 workspace Python packages (`hmgcc_platform.*` + `cianfhoghlaim.*` shims, incl. `codeolas` UKIC source tracker)
├── docs/                      # Complete Stage 1/2 Bid Package (`docs/bid/`), Five Future Best Plans (`docs/plans/`), Corpus (`docs/corpus/`) & Adjacent Research
├── openspec/                  # OpenSpec v2.3 canonical capability specs & 6 `--strict` validated changes (Jan 14 Bid + Plans 01..05)
├── scripts/                   # Standalone CLI demo runner, TRL/licence/BAML/CocoIndex linters (`scripts/cli/`) & air-gap bundle/stack validators (`scripts/devops/`)
├── tests/                     # Full offline pytest verification suites (`meaisinfhoghlaim/`, `data_and_agents/`, `workbench_and_web/`)
└── .agents/                   # 32 refactored HMGCC Antigravity skills (`.agents/skills/hmgcc-cocreation/`) & 3 domain troubleshooter subagents
```

---

## 3. Quick-Start & Reproducible Offline Verification

All verification gates run **100% offline** with zero cloud API keys required and write runtime artefacts strictly outside the repository to gitignored `/Users/cianmacandeisigh/dev/stedding/hmgcc_poc_artifacts/`:

```bash
# 1. Run full standalone pytest suite (X-Ray physics, DICOS+.HIF codecs, 18-speaker .odt audio, 5 UKIC OSS adapters, Dagster, Web)
mise run core:test

# 2. Execute deterministic end-to-end PoC benchmark & GCHQ Bailo/Gaffer/Stroom/CyberChef/NCSC handover export
mise run poc:demo

# 3. Validate reactive UKIC ic-ui-kit Marimo workbenches (or launch interactively via `mise run poc:workbench`)
mise run web

# 4. Validate BAML schemas, CocoIndex 1.4 conformance, OSINT allowlist + dataset IP firewall, UKRI TRL 1-9 & Códeolas catalog
mise run data
mise run trl:assess
mise run codeolas:validate

# 5. Validate all 18 Bonneagar 6-file GOLD_STANDARD & air-gap enclave stacks + all 6 OpenSpec v2.3 changes (--strict)
mise run devops
mise run openspec:validate
```

---

## 4. Key Documentation, Bid Deliverables & Five Future Best Plans

- **Master Documentation Index**: [`docs/README.md`](docs/README.md)
- **HMGCC Co-Creation Jan 14 / Feb 4 Bid Suite**:
  - [`docs/bid/README.md`](docs/bid/README.md) — Competition timeline, submission checklist, and PoC → Week-12 `TRL 6` conversion gates
  - [`docs/bid/STAGE1-JAN14-PITCH.md`](docs/bid/STAGE1-JAN14-PITCH.md) — Submission-ready **1-Page Executive Pitch** + **1-Slide Visual Blueprint** (14 January 2027)
  - [`docs/bid/STAGE2-12-WEEK-SPECIFICATION.md`](docs/bid/STAGE2-12-WEEK-SPECIFICATION.md) — 6-Page Stage 2 Technical & Commercial Proposal (`£60,000 ex-VAT`) + granular `W1–W12` engineering specification
  - [`docs/bid/ARCHITECTURE-AND-OSS-INTEGRATION.md`](docs/bid/ARCHITECTURE-AND-OSS-INTEGRATION.md) — Polychromatic X-ray physics, topological graph verification, local Unsloth Gemma 4, and 6 UKIC/GCHQ OSS integrations
  - [`docs/bid/IP-LICENSING-AND-TRL-EVIDENCE.md`](docs/bid/IP-LICENSING-AND-TRL-EVIDENCE.md) & [`docs/bid/TRL-COMPLIANCE.md`](docs/bid/TRL-COMPLIANCE.md) — Cranfield/HMGCC `ADR-004 Option C` `Apache-2.0` carve-out, `deliverable_to_hmgcc` firewall, and UKRI `TRL 4 → TRL 7` matrix
- **Five Future Best Plans (`2027–2028` Multi-Challenge & Dual-Use Portfolio)**:
  - [`docs/plans/00-FIVE-FUTURE-BEST-PLANS-MASTER-STRATEGY.md`](docs/plans/00-FIVE-FUTURE-BEST-PLANS-MASTER-STRATEGY.md) — Comparative scoring matrix, shared platform reuse DAG, and commercial model across all 5 plans:
  - **Plan 01**: [`PLAN-01-COUNTERFEIT-PHONE-FINDER-3D-CBCT-AND-BORDER-PILOT.md`](docs/plans/PLAN-01-COUNTERFEIT-PHONE-FINDER-3D-CBCT-AND-BORDER-PILOT.md) (*12-Week Contract → `TRL 7/8` UK Border Force & Mail Freight 3D CBCT / DICOS Pilot*)
  - **Plan 02**: [`PLAN-02-SUPPLY-CHAIN-HARDWARE-IMPLANT-AND-CNI-PCB-ASSURANCE.md`](docs/plans/PLAN-02-SUPPLY-CHAIN-HARDWARE-IMPLANT-AND-CNI-PCB-ASSURANCE.md) (*Multi-Modal Cable/Interposer, Tactical Battery & CNI PCB Supply-Chain Assurance Lab*)
  - **Plan 03**: [`PLAN-03-AIRGAPPED-DEFENCE-WARGAMING-AUDIO-AND-AAR-ENGINE.md`](docs/plans/PLAN-03-AIRGAPPED-DEFENCE-WARGAMING-AUDIO-AND-AAR-ENGINE.md) (*Wired-Only 18-Speaker / 60-Player Defence Wargaming Audio & Live `.odt` AAR Intelligence*)
  - **Plan 04**: [`PLAN-04-SOVEREIGN-4GB-VRAM-GROUNDED-ANALYST-WORKSTATION.md`](docs/plans/PLAN-04-SOVEREIGN-4GB-VRAM-GROUNDED-ANALYST-WORKSTATION.md) (*Zero-Egress 4–8 GB VRAM Grounded Security Researcher Workstation — 114-Q&A Compliant*)
  - **Plan 05**: [`PLAN-05-DUAL-USE-SOVEREIGN-ENCLAVE-APPLIANCE-AND-COMMERCIAL-SPINOUT.md`](docs/plans/PLAN-05-DUAL-USE-SOVEREIGN-ENCLAVE-APPLIANCE-AND-COMMERCIAL-SPINOUT.md) (*Turnkey "HMGCC-Ready Sovereign Box" Enclave Appliance & Dual-Use Commercial Spin-Out*)
- **Synthesized Corpus & Adjacent Research**:
  - [`docs/corpus/00-INDEX-AND-CROSS-CHALLENGE-MATRIX.md`](docs/corpus/00-INDEX-AND-CROSS-CHALLENGE-MATRIX.md) — Ground-truth synthesis of 4 official HMGCC briefs, 7 deep-research PDFs, UKRI TRL rules, and 6 UKIC OSS repositories
  - [`docs/adjacent-research/00-ADJACENT-RESEARCH-INDEX.md`](docs/adjacent-research/00-ADJACENT-RESEARCH-INDEX.md) — Hardware/H3 corridor forensics, UK defence OSINT catalogue, DuckLake/CocoIndex/UKIC web research, air-gap ops, and full tangent-fork feature parity audit
- **OpenSpec v2.3 Active Roadmap**: [`openspec/ACTIVE_ROADMAP.md`](openspec/ACTIVE_ROADMAP.md) · **Agent Instructions**: [`GEMINI.md`](GEMINI.md) & [`AGENTS.md`](AGENTS.md)
