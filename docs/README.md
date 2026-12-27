# HMGCC Sovereign Co-Creation Platform — Documentation Hub

> **Repository:** `/Users/cianmacandeisigh/dev/hmgcc` (*Standalone Sovereign Tangent Fork from `cianfhoghlaim` / `cianchosaint`*)  
> **Primary Immediate Target:** HMGCC Co-Creation — *Challenge: Counterfeit phone finder* (`78b7c162`, **Stage 1 due Thu 14 Jan 2027**, **Stage 2 due Thu 4 Feb 2027**, `£60,000 ex-VAT`, 12 weeks via **Cranfield University**)  
> **Portfolio Horizon:** Five Future Best Plans (`PLAN-01` .. `PLAN-05`) spanning 3D CBCT border freight screening, CNI hardware supply-chain assurance, wired 18-speaker Defence wargaming audio (`a176bba9`), 4–8 GB VRAM grounded security-researcher workstations (`4b8684bb` / `2df27754`), and the dual-use Sovereign Enclave Appliance (`2027–2028`).  
> **Governance Surface:** [`../openspec/AGENTS.md`](../openspec/AGENTS.md) · [`../README.md`](../README.md) · [`../LICENSE.md`](../LICENSE.md)

---

## 1. Documentation Topology

```mermaid
flowchart LR
    Hub["docs/README.md<br/>Master Documentation Hub"] --> Arch["docs/architecture/<br/>6 Vector SVGs · Interactive Atlas<br/>8 Mermaid Schematic Guides"]
    Hub --> Bid["docs/bid/<br/>Jan 14 Stage 1 Pitch · Feb 4 Stage 2 Spec<br/>Architecture · IP/ADR-004 · UKRI TRL"]
    Hub --> Plans["docs/plans/<br/>Five Future Best Plans (2027-2028)<br/>Master Strategy + PLAN-01 .. PLAN-05"]
    Hub --> Corpus["docs/corpus/<br/>18-Artefact HMGCC Ground-Truth Synthesis<br/>4 Challenge PDFs + 7 Research PDFs + 6 UKIC Repos"]
    Hub --> Adj["docs/adjacent-research/<br/>Hardware/H3 Forensics · UK Defence OSINT<br/>Lakehouse/CocoIndex · Air-Gap Ops · Parity Audit"]
    Bid --> OS["../openspec/<br/>6 Canonical Specs + 6 Validated Changes<br/>(openspec validate --all --strict)"]
    Plans --> OS
```

---

## 2. Directory-by-Directory Guide

### 2.0 [`docs/architecture/`](./architecture/00-INDEX.md) — Ground-Truth Repository Schematics, SVGs & Design-Choice Atlas

- **[`architecture/00-INDEX.md`](./architecture/00-INDEX.md)** — Master visual map with 6 auto-generated UKIC vector SVGs (`assets/01..06.svg`), `repo_topology_snapshot.json`, and 7 deep-dive Mermaid guides covering repository topology, Beer-Lambert X-ray physics & codecs, Dagster/DuckDB/LanceDB lineage, `ClearanceScope`/IP firewall, dual-mode 18-stack Bonneagar topology, AG-UI/upload sequences, and the 10-ADR design-choice matrix.

### 2.1 [`docs/bid/`](./bid/README.md) — Active Jan 14 / Feb 4 HMGCC Co-Creation Bid & TRL Governance

| File | Purpose |
| :--- | :--- |
| **[`bid/README.md`](./bid/README.md)** | Executive bid index, competition dates (`7 Dec 2026` – `19 Mar 2027`), standalone CLI verification commands, and `TRL 4 → TRL 6` conversion checklist. |
| **[`bid/STAGE1-JAN14-PITCH.md`](./bid/STAGE1-JAN14-PITCH.md)** | Submission-ready **`<= 1 A4 Page` Executive Desirability Pitch** + **`1-Slide` (16:9) Visual Blueprint** for **Thursday 14 January 2027**, plus pre-Jan-5 clarifying questions for `cocreation@hmgcc.gov.uk`. |
| **[`bid/STAGE2-12-WEEK-SPECIFICATION.md`](./bid/STAGE2-12-WEEK-SPECIFICATION.md)** | Strictly **`6-Page-Budgeted` Stage 2 Proposal** (`£60,000 ex-VAT`, 3 × `£20,000` Agile sprints via Cranfield University) + granular `W1–W12` engineering work packages, 14-model target cohort, wired air-gap hardware BOM, and PoC-to-contract module mapping. |
| **[`bid/ARCHITECTURE-AND-OSS-INTEGRATION.md`](./bid/ARCHITECTURE-AND-OSS-INTEGRATION.md)** | Deep technical blueprint covering polychromatic Beer-Lambert / `gVirtualXRay` synthesis, `.dcs` (NEMA DICOS) + `.hif` + lossless codecs, macro-topological graph verification, local Unsloth Gemma 4 (`:8888`) + BAML, 5-stage Dagster lakehouse, 18 Bonneagar stacks, and all **6 HMGCC/GCHQ/UKIC OSS integrations**. |
| **[`bid/IP-LICENSING-AND-TRL-EVIDENCE.md`](./bid/IP-LICENSING-AND-TRL-EVIDENCE.md)** | Cranfield University commercial IP clauses, **ADR-004 Option C** surgical `Apache-2.0` deliverable carve-out vs `BUSL-1.1 v2` OSINT boundary, `deliverable_to_hmgcc` dataset provenance firewall, and UKRI/STFC TRL evidence matrix. |
| **[`bid/TRL-COMPLIANCE.md`](./bid/TRL-COMPLIANCE.md)** | Standalone UKRI/STFC 9-level TRL assessment standard, `baml_src/trl_assessment.baml` contract, and `scripts/cli/trl_assess.py` heuristic gate. |

### 2.2 [`docs/plans/`](./plans/README.md) — The Five Future Best Plans (`2027–2028` Multi-Bid & Dual-Use Portfolio)

| Plan Document | Strategic Focus & TRL Trajectory |
| :--- | :--- |
| **[`plans/README.md`](./plans/README.md)** | Quick-navigation index for the Five Future Best Plans and their linked OpenSpec changes (`plan-01` .. `plan-05`). |
| **[`plans/00-FIVE-FUTURE-BEST-PLANS-MASTER-STRATEGY.md`](./plans/00-FIVE-FUTURE-BEST-PLANS-MASTER-STRATEGY.md)** | Portfolio thesis, 5-plan comparative rubric scorecard, shared substrate reuse matrix (`78%–94%` code reuse), dependency DAG, and 2027–2028 financial & TRL roadmap. |
| **[`plans/PLAN-01-COUNTERFEIT-PHONE-FINDER-3D-CBCT-AND-BORDER-PILOT.md`](./plans/PLAN-01-COUNTERFEIT-PHONE-FINDER-3D-CBCT-AND-BORDER-PILOT.md)** | **Plan 1**: Counterfeit Phone Finder Phase 1 (`12w`, `£60k`, `TRL 4 → 6`) → Phase 2 UK Border Force & Air-Freight 3D CBCT Tunnel Pilot (`TRL 6 → 8`, `50+` OEM/ODM library, Vision GRPO RL). |
| **[`plans/PLAN-02-SUPPLY-CHAIN-HARDWARE-IMPLANT-AND-CNI-PCB-ASSURANCE.md`](./plans/PLAN-02-SUPPLY-CHAIN-HARDWARE-IMPLANT-AND-CNI-PCB-ASSURANCE.md)** | **Plan 2**: Multi-Modal Hardware Supply-Chain, O.MG Cable/Interposer & CNI PCB Assurance Lab (`TRL 4 → 7`, Gaffer multi-hop provenance + CyberChef USB/EDID/JTAG TLV correlation + Bailo attestations). |
| **[`plans/PLAN-03-AIRGAPPED-DEFENCE-WARGAMING-AUDIO-AND-AAR-ENGINE.md`](./plans/PLAN-03-AIRGAPPED-DEFENCE-WARGAMING-AUDIO-AND-AAR-ENGINE.md)** | **Plan 3**: Sovereign Wired-Only Defence Wargaming 18-Speaker Audio & After-Action Intelligence (`a176bba9` HMGCC/jHub blueprint, `TRL 4 → 7`, 12-hr continuous wired capture, PII redaction, live `.odt` export). |
| **[`plans/PLAN-04-SOVEREIGN-4GB-VRAM-GROUNDED-ANALYST-WORKSTATION.md`](./plans/PLAN-04-SOVEREIGN-4GB-VRAM-GROUNDED-ANALYST-WORKSTATION.md)** | **Plan 4**: Zero-Egress `4–8 GB VRAM` Grounded Security Researcher & Analyst Workstation (`4b8684bb` / `2df27754` 114-Q&A productization, `TRL 5 → 8`, Unsloth Dynamic 2.0 Gemma 4 E4B + CocoIndex 1.4 + abstention guardrails). |
| **[`plans/PLAN-05-DUAL-USE-SOVEREIGN-ENCLAVE-APPLIANCE-AND-COMMERCIAL-SPINOUT.md`](./plans/PLAN-05-DUAL-USE-SOVEREIGN-ENCLAVE-APPLIANCE-AND-COMMERCIAL-SPINOUT.md)** | **Plan 5**: Commercial Dual-Use Spin-Out & Turnkey "HMGCC-Ready Sovereign Box" (`TRL 5 → 9`, Komodo v2 + Pangolin EE 1.28.3 + Locket `tmpfs` + 18 hardened stacks for UK Govt, CNI, and circular-economy authentication). |

### 2.3 [`docs/corpus/`](./corpus/00-INDEX-AND-CROSS-CHALLENGE-MATRIX.md) — Ground-Truth HMGCC Corpus Synthesis

- [`corpus/00-INDEX-AND-CROSS-CHALLENGE-MATRIX.md`](./corpus/00-INDEX-AND-CROSS-CHALLENGE-MATRIX.md) — Master inventory of all 18 local `stedding/hmgcc` artefacts & cross-challenge comparison matrix.
- [`corpus/01-OFFICIAL-CHALLENGE-BRIEFS.md`](./corpus/01-OFFICIAL-CHALLENGE-BRIEFS.md) — Verbatim breakdown of `78b7c162`, `4b8684bb`, `2df27754` (114 Q&As), `a176bba9`, and UKRI TRL 1–9.
- [`corpus/02-COUNTERFEIT-PHONE-XRAY-AND-INDUSTRIAL-DATA.md`](./corpus/02-COUNTERFEIT-PHONE-XRAY-AND-INDUSTRIAL-DATA.md) — `.HIF`/`.DCS` physics, `deliverable_to_hmgcc` dataset licensing table, counterfeit/implant & ultrasonic signatures, FCC `KDB 726920`, and British-Isles industrial/HTR corpora.
- [`corpus/03-AI-PIPELINE-AND-OPEN-SOURCE-MODELS.md`](./corpus/03-AI-PIPELINE-AND-OPEN-SOURCE-MODELS.md) — 2026 open-weights foundation models (`Gemma 4` Apache-2.0, `Qwen 3.6`, Unsloth Vision GRPO) & BAML/CocoIndex 1.4 architecture.
- [`corpus/04-HMGCC-OSS-AND-INFRA-TOOLING.md`](./corpus/04-HMGCC-OSS-AND-INFRA-TOOLING.md) — Source-level audit of `Bailo`, `Gaffer`, `stroom`, `CyberChef`, `ic-ui-kit`, `Device-Security-Guidance-Configuration-Packs`, DuckLake/LanceDB, and Komodo/Pangolin.

### 2.4 [`docs/adjacent-research/`](./adjacent-research/00-ADJACENT-RESEARCH-INDEX.md) — Converged `cianchosaint` Research & Parity Guides

- [`adjacent-research/00-ADJACENT-RESEARCH-INDEX.md`](./adjacent-research/00-ADJACENT-RESEARCH-INDEX.md)
- [`adjacent-research/01-HARDWARE-ACOUSTIC-AND-H3-CORRIDOR-FORENSICS.md`](./adjacent-research/01-HARDWARE-ACOUSTIC-AND-H3-CORRIDOR-FORENSICS.md)
- [`adjacent-research/02-UK-DEFENCE-AND-NATIONAL-SECURITY-OSINT-CATALOGUE.md`](./adjacent-research/02-UK-DEFENCE-AND-NATIONAL-SECURITY-OSINT-CATALOGUE.md)
- [`adjacent-research/03-LAKEHOUSE-COCOINDEX-AND-AGENTIC-WEB-RESEARCH.md`](./adjacent-research/03-LAKEHOUSE-COCOINDEX-AND-AGENTIC-WEB-RESEARCH.md)
- [`adjacent-research/04-PRODUCTION-DEPLOYMENT-AND-AIRGAP-OPERATIONS.md`](./adjacent-research/04-PRODUCTION-DEPLOYMENT-AND-AIRGAP-OPERATIONS.md)
- [`adjacent-research/05-TANGENT-FORK-LINEAGE-AND-FEATURE-PARITY-AUDIT.md`](./adjacent-research/05-TANGENT-FORK-LINEAGE-AND-FEATURE-PARITY-AUDIT.md)

---

## 3. Standalone Verification Commands

Execute from `/Users/cianmacandeisigh/dev/hmgcc`:

```bash
# 1. Validate all 6 OpenSpec v2.3 changes strictly
openspec validate --all --strict

# 2. Run full standalone pytest suite (X-ray PoC + Wargaming .odt + 5-Stage Data/Agents + Workbench/Web)
PYTHONPATH=.:packages/model-registry/src:packages/dlt-common/src:packages/agui-bridge/src:packages/observability/src:packages/theming/src:packages/fleet/src:packages/oss-browser/src:packages/codeolas/src \
  /Users/cianmacandeisigh/dev/cianfhoghlaim/.venv/bin/pytest tests -q

# 3. Execute offline end-to-end PoC benchmark & HMGCC OSS handover bundle generator
PYTHONPATH=. /Users/cianmacandeisigh/dev/cianfhoghlaim/.venv/bin/python \
  scripts/cli/run_hmgcc_poc_demo.py --output-dir /Users/cianmacandeisigh/dev/stedding/hmgcc_repo_poc_artifacts --json

# 4. Run UKRI/STFC TRL assessor, OSINT licence linter & 18-stack Bonneagar doctor
PYTHONPATH=. /Users/cianmacandeisigh/dev/cianfhoghlaim/.venv/bin/python scripts/cli/trl_assess.py
PYTHONPATH=. /Users/cianmacandeisigh/dev/cianfhoghlaim/.venv/bin/python scripts/cli/lint_license.py
bash scripts/devops/stack-doctor.sh --check-grammar
```
