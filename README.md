# HMGCC Co-Creation — Sovereign Hardware Forensics, Multi-Challenge AI & Air-Gapped Enclave Platform

> **Primary Bid Target:** HMGCC Co-Creation — *Challenge: Counterfeit phone finder* (`78b7c162_723371b5_1796036144.pdf`, `UK OFFICIAL`)  
> **Flagship Engine:** **PHOTON-TOPO** (*Physics-Guided Procedural Threat-Mutation & On-Premises Macro-Topological X-Ray Verification Engine*)  
> **Adjacent Co-Creation Modules:** Wired-Only `18+` Speaker Defence Wargaming Audio & `.odt` AAR Engine (`a176bba9`) · Zero-Egress `4–8 GB VRAM` Grounded Security Researcher Workstation (`4b8684bb` / `2df27754`)  
> **Commercial & IP Posture:** Contracted via **Cranfield University** (`£60,000 ex-VAT`, 12 weeks) · **ADR-004 Option C** `Apache-2.0` + Perpetual Non-Exclusive Royalty-Free UK Crown Licence ([`LICENSE.md`](LICENSE.md))  
> **Readiness Trajectory:** `TRL 4+` Live Hydrated Prototype (`62+` passing tests, persistent DuckDB + LanceDB, live upload UI) → `TRL 5` Mandatory Floor (Week 8) → `TRL 6` Week-12 Handover → `TRL 7` Post-Contract Border Force / Mail Freight Pilot  
> **Visual Hub:** [`docs/architecture/00-INDEX.md`](docs/architecture/00-INDEX.md) · **Interactive Atlas:** `mise run docs:atlas` → `../stedding/hmgcc_poc_artifacts/atlas/hmgcc_architecture_atlas.html` · **Stage 1 PDFs:** `mise run bid:export-pdfs`

---

## 1. Executive Overview & Verified Empirical Benchmarks

This standalone monorepo consolidates the complete engineering codebase, 5-stage data lakehouse (persisted DuckDB + LanceDB + BM25 FTS), live multipart upload FastAPI/Hono/React console (**6 tabs**, UKIC `ic-ui-kit`), UKIC/GCHQ open-source governance adapters, **18-stack** air-gapped sovereign infrastructure fleet (`bonneagar/`), Stage 1 & Stage 2 bid submissions, OpenSpec v2.3 capability specifications, ground-truth vector schematics, and **Five Future Best Plans (`2027–2028`)** for **His Majesty's Government Communications Centre (HMGCC) Co-Creation**.

### Verified Benchmarks: Clean Baseline & Blind `COMPASS-XP` Cluttered Holdout

| Metric / Assurance Gate | Clean PoC (`60` scans) | Blind Cluttered Holdout (`36` scans) | HMGCC `78b7c162` Alignment |
| :--- | :---: | :---: | :--- |
| **Handset Cohort & OEMs** | `12` models / `5` OEMs | `12` models / `5` OEMs (`COMPASS-XP` clutter) | Flagship & mid-range: Apple, Samsung, Google, Fairphone, Nothing |
| **Make / Model Accuracy** | **`100.00%`** | **`100.00%`** (`100%` per OEM) | Exceeds **`> 80%` desirable accuracy** target |
| **Precision / Recall / F1** | **`1.000` / `1.000` / `1.000`** | **`0.923` / `1.000` / `0.960`** | Detects RF BLE/Wi-Fi, optical IR/laser, BMS/silicon & BGA shims |
| **Calibration Error (`ECE`)** | — | **`0.0161`** (`< 0.02`) | Diffuse clutter-floor debiasing + chassis ROI + logit scaling |
| **6-Format Upload Round-Trip** | `6/6` lossless | `6/6` (`93.1%–93.2%` conf) | **NEMA `DICOS (.dcs)`**, **Smiths `.HIF`**, `.TIFF`, `.BMP`, `.JPG`, `.PNG` |
| **Occlusion Abstention (`Q83`)** | — | **PASS** (`OCCLUDED_DEFER_MANUAL_SCAN`) | Defers unreadable high-Z scans instead of guessing |
| **Mean Latency / Scan (CPU)** | **`31.1 ms`** | **`33.99 ms`** (`p95 = 30.71 ms`) | Zero GPU dependency in PoC; fits `4–8 GB VRAM` floor |
| **Zero-Code 15th-Model Onboarding** | — | **`76.3 ms`** (`oneplus_nord_4_odm.json`) | Satisfies Essential #6 (retrain/extend without redevelopment) |
| **Royalty-Free Dataset Firewall** | `60/60` `deliverable=True` | `28/28` hydrated artifacts `deliverable=True` | `NonDeliverableDatasetError` blocks `CC BY-NC` sets fail-closed |
| **Persistent Air-Gap Lakehouse** | — | `hmgcc.duckdb` (`14` tables / `166` rows) + LanceDB (`12`+`32` + FTS) | Zero cloud egress; native Bailo v2, Gaffer, Stroom `OFFICIAL`, CyberChef |

---

## 2. Complete Visual Schematics Suite (`docs/architecture/`)

All six vector schematics below are **auto-generated deterministically from live repository code** via `mise run docs:atlas` ([`scripts/cli/generate_architecture_atlas.py`](scripts/cli/generate_architecture_atlas.py)).

### 2.1 Standalone Repository Layered Topology & Air-Gap Boundary
![Repository Layered Topology](docs/architecture/assets/01-repo-layers-and-boundaries.svg)
*Deep dive: [`docs/architecture/01-REPOSITORY-TOPOLOGY-AND-MODULES.md`](docs/architecture/01-REPOSITORY-TOPOLOGY-AND-MODULES.md)*

### 2.2 PHOTON-TOPO End-to-End X-Ray Physics & Verification Pipeline
![PHOTON-TOPO X-Ray Physics & Verification Pipeline](docs/architecture/assets/02-xray-physics-to-verdict-pipeline.svg)
*Deep dive: [`docs/architecture/02-XRAY-PHYSICS-AND-VERIFICATION-PIPELINE.md`](docs/architecture/02-XRAY-PHYSICS-AND-VERIFICATION-PIPELINE.md)*

### 2.3 Dagster 5-Stage Orchestration Lineage (`18` Assets, `3` `@asset_check`s)
![Dagster 5-Stage Orchestration Lineage](docs/architecture/assets/03-dagster-5stage-lineage.svg)
*Deep dive: [`docs/architecture/03-FIVE-STAGE-DATA-AND-LAKEHOUSE-LINEAGE.md`](docs/architecture/03-FIVE-STAGE-DATA-AND-LAKEHOUSE-LINEAGE.md)*

### 2.4 Dual-Mode Bonneagar Infrastructure (`18` `GOLD_STANDARD` Stacks, `10` Air-Gap Overlays)
![Dual-Mode Bonneagar 18-Stack Topology](docs/architecture/assets/04-dual-mode-18stack-topology.svg)
*Deep dive: [`docs/architecture/05-BONNEAGAR-18-STACK-AND-AIRGAP-TOPOLOGY.md`](docs/architecture/05-BONNEAGAR-18-STACK-AND-AIRGAP-TOPOLOGY.md)*

### 2.5 Security, `ClearanceScope` Zero-Egress, IP Firewall & 3-Tier Model Routing
![Security, ClearanceScope, IP Firewall & Model Routing](docs/architecture/assets/05-security-ip-and-model-routing.svg)
*Deep dive: [`docs/architecture/04-SECURITY-CLEARANCE-IP-AND-MODEL-ROUTING.md`](docs/architecture/04-SECURITY-CLEARANCE-IP-AND-MODEL-ROUTING.md)*

### 2.6 Five Future Best Plans & Shared Platform Reuse Matrix (`2027–2028`)
![Five Future Best Plans & Shared Platform Reuse Matrix](docs/architecture/assets/06-software-feature-and-plan-matrix.svg)
*Deep dive: [`docs/architecture/07-DESIGN-CHOICES-TRADEOFFS-AND-ADR-MATRIX.md`](docs/architecture/07-DESIGN-CHOICES-TRADEOFFS-AND-ADR-MATRIX.md)*

### 2.7 Structured Spec-to-Pipeline Traceability (`78b7c162`, `2df27754`, `a176bba9`)
![Specification-to-Pipeline Traceability Matrix](docs/architecture/assets/07-spec-to-pipeline-traceability.svg)
*Deep dive: [`docs/architecture/08-SPEC-TO-PIPELINE-TRACEABILITY.md`](docs/architecture/08-SPEC-TO-PIPELINE-TRACEABILITY.md) · BAML schema: [`baml_src/spec_traceability.baml`](baml_src/spec_traceability.baml) · Regenerate: `mise run docs:traceability`*

---

## 3. Live Interactive Upload Flow (`:3088` → `:8788` → `:8789`)

```mermaid
sequenceDiagram
    actor Op as Evelyn Rogers (Browser :3088)
    participant UI as XRayForensicsView.tsx (UKIC)
    participant Hono as Hono AG-UI API (:8788)
    participant Py as FastAPI Worker (:8789)
    participant Ver as MacroTopologicalVerifier
    participant VLM as Local Gemma 4 (:8888, optional)

    Op->>UI: Drop .hif / .dcs / .tiff / .bmp / .jpg / .png
    UI->>Hono: POST /api/inspection/upload (FormData)
    Hono->>Py: Proxy multipart bytes + declared_model_id
    Py->>Ver: verify_uploaded_bytes() (~34 ms CPU)
    Ver->>Ver: Decode -> De-blend -> Clutter Debias -> Register -> Graph Diff
    Py->>VLM: Local-only explanation (or deterministic offline fallback)
    Py-->>Hono: Verdict + 4 base64 PNGs + Gaffer JSON + Stroom OFFICIAL JSONL
    Hono-->>UI: Render 4-panel visual explanation & disposition pill
```

*Full sequence & console guide: [`docs/architecture/06-UKIC-CONSOLE-AND-AGUI-SEQUENCE.md`](docs/architecture/06-UKIC-CONSOLE-AND-AGUI-SEQUENCE.md)*

---

## 4. Ten Core Architectural Design Choices & Trade-Offs (ADRs)

| ADR | Chosen Approach | Rejected Alternative | Rationale |
| :--- | :--- | :--- | :--- |
| **ADR-01** | **Beer-Lambert Physics + CAD Topological Graph Diff** | Pure 2D CNN / YOLO detector | Eliminates manual warehouse curation; onboard new phone in `76 ms`; spatial graph explainability |
| **ADR-02** | **Royalty-Free Dataset Firewall (`CC BY-4.0`/`BSD-3`/`CC0`)** | Academic baggage sets (`HiXray`/`PIDray`/`SIXray`) | Guarantees Cranfield/HMGCC royalty-free handover with zero `CC BY-NC` contamination |
| **ADR-03** | **Persisted DuckDB 1.5 + LanceDB v2.2 (optional Garage S3)** | Mandatory cloud warehouse / heavy JVM DB | ACID crash-resilient offline laptop install (`Q63`), scales cleanly to S3/Iceberg |
| **ADR-04** | **Option C Surgical `Apache-2.0` Deliverable Carve-Out** | Full relicensing or closed-source lock-in | Grants perpetual royalty-free UK Crown rights while protecting dual-use spin-out IP |
| **ADR-05** | **8 Typed `.baml` Schemas + Local Unsloth Gemma 4 (`:8888`)** | Raw JSON prompts or runtime cloud LLMs | HMGCC `Q43` bans public cloud LLMs at runtime; fail-closed `ClearanceScope` |
| **ADR-06** | **Q83 Heavy-Occlusion Abstention (`OCCLUDED_DEFER_MANUAL_SCAN`)** | Forced top-1 argmax guess | Better to request a secondary angle than issue a confident false clearance |
| **ADR-07** | **CocoIndex 1.4 Provenance-Hashed Incremental Indexing** | Full nightly batch re-embeddings | Only changed rows or schema upgrades re-embed on offline workstations |
| **ADR-08** | **UKIC `ic-ui-kit` Design System (`#2b71c7` `UK OFFICIAL`)** | Generic consumer SaaS UI kit | Instant analyst familiarity across HMGCC/GCHQ/MI5/MI6 estates |
| **ADR-09** | **Komodo v2 + Pangolin EE + Locket `tmpfs` + Self-Hosted Pulumi** | Portainer + Pulumi Cloud + plaintext `.env` | Zero-disk RAM secrets, outbound WireGuard ZTNA, declarative GitOps |
| **ADR-10** | **18-Stack `compose.airgap.yaml` (`internal: true`) + Bundler** | Internet-dependent pulls on first boot | Meets HMGCC `Q72` self-contained first-boot rule on Ubuntu/Win11/vSphere |

---

## 5. Repository Structure

```text
hmgcc/
├── meaisinfhoghlaim/          # PHOTON-TOPO X-Ray engine + FastAPI server.py (:8789), 18-speaker Wargaming .odt Audio, OCR, MODEL_REGISTRY
├── baml_src/                  # 8 typed BAML v0.226+ contracts (23 classes / 11 functions)
├── dlt_sources/               # Offline-first dlt pipelines (31 OSINT allowlist entries: HMGCC, forensics, defence, H3 spatial risk)
├── cocoindex_flows/           # CocoIndex 1.4 incremental hybrid vector + FTS flows into LanceDB v2.2 & DuckLake 1.0
├── orchestration/             # 5-stage Dagster 1.13+ asset graph (18 assets, 3 @asset_checks, 1 sensor)
├── motherduck/                # Local DuckDB / DuckLake / Garage S3 federated analytical SQL Dives
├── agents/                    # Fail-closed ClearanceScope security, 5 UKIC/GCHQ OSS adapters & 6 specialist HMGCC agents
├── web/                       # UKIC ic-ui-theme, Hono AG-UI 1.0 SSE API (:8788) & Vite/React 6-Tab Console (:3088)
├── notebooks/                 # 3 PEP-723 reactive Marimo UKIC apps (Control Panel, X-Ray Workbench, Multi-Challenge Atlas)
├── bonneagar/                 # 18-stack 6-file GOLD_STANDARD + 10 compose.airgap.yaml overlays, Komodo v2, Pangolin EE, Pulumi
├── packages/                  # 8 dual-namespace workspace packages (`hmgcc_platform.*` + `codeolas` 65-source tracker)
├── docs/                      # Architecture SVGs (`docs/architecture/`), Bid (`docs/bid/`), 5 Plans (`docs/plans/`), Corpus & Research
├── openspec/                  # OpenSpec v2.3 canonical specs (6) & `--strict` validated changes (6)
├── scripts/                   # CLI lifecycle (`bootstrap`, `fetch`, `hydrate`, `holdout`, `export_pdfs`, `atlas`) & devops validators
├── tests/                     # Full offline pytest suites (64+ tests across ML, data/agents, live API, atlas & UI)
└── .agents/                   # 32 refactored HMGCC Antigravity skills & 3 domain troubleshooters
```

---

## 6. Quick-Start: Bootstrap, Hydrate, Live Demo & Verification

All commands run **100% locally** inside `/Users/cianmacandeisigh/dev/hmgcc` with zero cloud API keys required. Datasets, DuckDB, LanceDB, PDFs, and interactive HTML outputs write strictly to gitignored `../stedding/`:

```bash
# Stage 0: Bootstrap standalone .venv, node_modules, BAML client codegen & stedding dirs
mise run bootstrap

# Stage 1: Fetch curated royalty-free real X-ray calibration datasets & 14-model OEM priors
mise run data:fetch

# Stage 2: Hydrate persisted DuckDB (14 tables / 166 rows) + LanceDB (multimodal + BM25 FTS)
mise run data:hydrate

# Stage 3: Run independent blind COMPASS-XP cluttered holdout & 15th-model zero-code test
mise run eval:holdout

# Stage 4: Launch live stack (FastAPI :8789 + Hono AG-UI :8788 + UKIC React Console :3088)
mise run demo:up

# Stage 5: Export page-count-verified Stage 1 PDFs (1-page, 1-slide, Excluded Profile) & SVGs/HTML Atlas
mise run bid:export-pdfs
mise run docs:atlas

# Verification gates (all offline, 0 errors)
mise run core:test
mise run web
mise run data
mise run devops
mise run openspec:validate
```

---

## 7. Complete Documentation, Bid Suite & Five Future Best Plans

- **Visual Architecture & Schematics**: [`docs/architecture/00-INDEX.md`](docs/architecture/00-INDEX.md) (`01` Topology · `02` X-Ray Pipeline · `03` Dagster/Lakehouse · `04` Security/IP · `05` 18-Stack Air-Gap · `06` AG-UI Console · `07` ADRs · `08` Spec-to-Pipeline Traceability)
- **Master Documentation Hub**: [`docs/README.md`](docs/README.md)
- **HMGCC Co-Creation Jan 14 / Feb 4 Bid Suite (`docs/bid/`)**:
  - [`STAGE1-JAN14-PITCH.md`](docs/bid/STAGE1-JAN14-PITCH.md) — Submission-ready **1-Page Executive Pitch** + **1-Slide Visual Blueprint** (14 January 2027)
  - [`STAGE2-12-WEEK-SPECIFICATION.md`](docs/bid/STAGE2-12-WEEK-SPECIFICATION.md) — 6-Page Stage 2 Proposal (`£60,000 ex-VAT`) + granular `W1–W12` engineering spec
  - [`SOLO-APPLICANT-PRE-BID-PLAYBOOK.md`](docs/bid/SOLO-APPLICANT-PRE-BID-PLAYBOOK.md) — Pre-5-January clarification email template & sole-trader → Cranfield UK Ltd playbook
  - [`REASSESSMENT-CHECKPOINT.md`](docs/bid/REASSESSMENT-CHECKPOINT.md) — Verified Stages 0–4 scorecard, remaining gaps & next-phase options
  - [`ARCHITECTURE-AND-OSS-INTEGRATION.md`](docs/bid/ARCHITECTURE-AND-OSS-INTEGRATION.md) · [`IP-LICENSING-AND-TRL-EVIDENCE.md`](docs/bid/IP-LICENSING-AND-TRL-EVIDENCE.md) · [`TRL-COMPLIANCE.md`](docs/bid/TRL-COMPLIANCE.md)
- **Five Future Best Plans (`docs/plans/`)**:
  - [`00-FIVE-FUTURE-BEST-PLANS-MASTER-STRATEGY.md`](docs/plans/00-FIVE-FUTURE-BEST-PLANS-MASTER-STRATEGY.md)
  - [`PLAN-01`](docs/plans/PLAN-01-COUNTERFEIT-PHONE-FINDER-3D-CBCT-AND-BORDER-PILOT.md) (*Border Force 3D CBCT Pilot*) · [`PLAN-02`](docs/plans/PLAN-02-SUPPLY-CHAIN-HARDWARE-IMPLANT-AND-CNI-PCB-ASSURANCE.md) (*CNI Supply-Chain & PCB Lab*) · [`PLAN-03`](docs/plans/PLAN-03-AIRGAPPED-DEFENCE-WARGAMING-AUDIO-AND-AAR-ENGINE.md) (*Wargaming 18-Speaker Audio*) · [`PLAN-04`](docs/plans/PLAN-04-SOVEREIGN-4GB-VRAM-GROUNDED-ANALYST-WORKSTATION.md) (*4–8 GB VRAM Grounded Workstation*) · [`PLAN-05`](docs/plans/PLAN-05-DUAL-USE-SOVEREIGN-ENCLAVE-APPLIANCE-AND-COMMERCIAL-SPINOUT.md) (*Sovereign Enclave Appliance*)
- **Corpus & Adjacent Research**: [`docs/corpus/00-INDEX-AND-CROSS-CHALLENGE-MATRIX.md`](docs/corpus/00-INDEX-AND-CROSS-CHALLENGE-MATRIX.md) · [`docs/adjacent-research/00-ADJACENT-RESEARCH-INDEX.md`](docs/adjacent-research/00-ADJACENT-RESEARCH-INDEX.md)
- **Governance & Agent Guides**: [`openspec/ACTIVE_ROADMAP.md`](openspec/ACTIVE_ROADMAP.md) · [`GEMINI.md`](GEMINI.md) · [`AGENTS.md`](AGENTS.md)
