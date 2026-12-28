# HMGCC Repository Schematics, Diagrams & Visual Atlas

> **Repository:** `/Users/cianmacandeisigh/dev/hmgcc` (`cianfhoghlaim/hmgcc`)  
> **Generated Assets:** [`./assets/`](./assets/) (`6` UKIC-themed vector SVGs + [`repo_topology_snapshot.json`](./assets/repo_topology_snapshot.json))  
> **Interactive HTML Atlas:** Run `mise run docs:atlas` to rebuild `../stedding/hmgcc_poc_artifacts/atlas/hmgcc_architecture_atlas.html`  
> **Live Console View:** Tab **6. Architecture & Schematics** inside `web/apps/hmgcc-console` (`http://127.0.0.1:3088`)

---

## 1. Visual Map — Start Here by Audience

```mermaid
flowchart LR
    Index["00-INDEX.md<br/>Visual Hub"] --> Exec["Executive & HMGCC Assessor<br/>02 (X-Ray Pipeline) · 07 (Design Choices & ADRs)"]
    Index --> Eng["Software & Data Engineer<br/>01 (Repo Topology) · 03 (Dagster/Lakehouse) · 06 (AG-UI/Console)"]
    Index --> Sec["Security, IAO & Compliance<br/>04 (Clearance/IP Firewall) · 05 (18-Stack Air-Gap)"]
    Exec --> SVG["Vector SVGs<br/>assets/01..06.svg"]
    Eng --> SVG
    Sec --> SVG
```

---

## 2. Schematic Catalogue (`00` – `07`)

| Guide | Primary Diagrams & Visuals | Key Question Answered |
| :--- | :--- | :--- |
| **[`01-REPOSITORY-TOPOLOGY-AND-MODULES.md`](./01-REPOSITORY-TOPOLOGY-AND-MODULES.md)** | Layered C4 topology, `packages/*` `classDiagram`, gitignored `stedding/` boundary SVG | *How is the entire standalone repository organised?* |
| **[`02-XRAY-PHYSICS-AND-VERIFICATION-PIPELINE.md`](./02-XRAY-PHYSICS-AND-VERIFICATION-PIPELINE.md)** | Beer-Lambert physics flow, `InspectionDisposition` `stateDiagram-v2`, 6-format codec layout, holdout `xychart-beta` | *How does a freight X-ray file become an explainable verdict?* |
| **[`03-FIVE-STAGE-DATA-AND-LAKEHOUSE-LINEAGE.md`](./03-FIVE-STAGE-DATA-AND-LAKEHOUSE-LINEAGE.md)** | Auto-drawn 18-asset Dagster DAG, 14-table DuckDB `erDiagram`, LanceDB + CocoIndex 1.4 flow | *How do DLT, BAML, CocoIndex, DuckDB, and LanceDB persist data?* |
| **[`04-SECURITY-CLEARANCE-IP-AND-MODEL-ROUTING.md`](./04-SECURITY-CLEARANCE-IP-AND-MODEL-ROUTING.md)** | 3-tier `MODEL_REGISTRY` routing, `ClearanceScope` firewall, `deliverable_to_hmgcc` IP gate, HITL sequence | *How are zero cloud egress and royalty-free handover enforced?* |
| **[`05-BONNEAGAR-18-STACK-AND-AIRGAP-TOPOLOGY.md`](./05-BONNEAGAR-18-STACK-AND-AIRGAP-TOPOLOGY.md)** | Mode A Sovereign Enclave vs Mode B `internal: true` Air-Gap, 8-tier boot order, 6-file `GOLD_STANDARD` anatomy | *How do all 18 Docker stacks deploy online or offline?* |
| **[`06-UKIC-CONSOLE-AND-AGUI-SEQUENCE.md`](./06-UKIC-CONSOLE-AND-AGUI-SEQUENCE.md)** | Browser → Hono SSE → FastAPI → DuckDB/LanceDB → Gemma 4 `sequenceDiagram`, 15th-model onboarding sequence | *How does the live interactive console work end-to-end?* |
| **[`07-DESIGN-CHOICES-TRADEOFFS-AND-ADR-MATRIX.md`](./07-DESIGN-CHOICES-TRADEOFFS-AND-ADR-MATRIX.md)** | 10 ADR trade-off cards, comparative architecture decision tree, software feature matrix (`PLAN-01`..`PLAN-05`) | *Why were these exact tools and algorithms chosen?* |
| **[`08-SPEC-TO-PIPELINE-TRACEABILITY.md`](./08-SPEC-TO-PIPELINE-TRACEABILITY.md)** | Structured BAML extraction ledger + vector SVG [`07-spec-to-pipeline-traceability.svg`](./assets/07-spec-to-pipeline-traceability.svg) | *How does every pipeline stage trace to original HMGCC spec text?* |

---

## 3. Embedded Vector Schematic Preview

![Repository Layered Topology](./assets/01-repo-layers-and-boundaries.svg)

![PHOTON-TOPO X-Ray Physics & Verification Pipeline](./assets/02-xray-physics-to-verdict-pipeline.svg)

---

# 4. Regenerating Ground-Truth Schematics & Spec Traceability

Every SVG and the topology JSON snapshot regenerate deterministically from live repository code:

```bash
cd /Users/cianmacandeisigh/dev/hmgcc
mise run docs:atlas
mise run docs:traceability
# Or directly:
.venv/bin/python scripts/cli/generate_architecture_atlas.py
.venv/bin/python scripts/cli/extract_spec_traceability.py --persist-duckdb --strict
```
