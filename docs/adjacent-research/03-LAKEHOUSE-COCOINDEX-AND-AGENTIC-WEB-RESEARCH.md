# 03 — Multimodal Lakehouse, CocoIndex 1.4, and UKIC Agentic Web Research

> **Refactored Lineage:** Synthesised from `sruth/cianchosaint/docs/research/cocoinsight-v0-research.md`, `sruth/cianchosaint/docs/research/web-stack-best-practices-v0.md`, `sruth/cianchosaint/docs/cianchosaint/langfuse-prompt-management.md`, and primary studies [03-AI-PIPELINE-AND-OPEN-SOURCE-MODELS.md](../corpus/03-AI-PIPELINE-AND-OPEN-SOURCE-MODELS.md) + [04-HMGCC-OSS-AND-INFRA-TOOLING.md](../corpus/04-HMGCC-OSS-AND-INFRA-TOOLING.md).
>
> **Standalone Repository Mapping:** `cocoindex_flows/`, `orchestration/`, `baml_src/`, `motherduck/`, `web/{packages/ic-ui-theme,hono-api,apps/hmgcc-console}/`, and `notebooks/00..02.py`.

---

## 1. Five-Stage Data & Multimodal Indexing Architecture in `/Users/cianmacandeisigh/dev/hmgcc`

Unlike off-the-shelf document RAG systems — which HMGCC explicitly critiqued in `4b8684bb` and `2df27754` Q34/Q76 for failing on structured hierarchies, multimodal schematics/scans, and brittle air-gap updates — our standalone platform organises ingestion, physics/BAML extraction, indexing, analytics, and governance into a **five-stage Dagster 1.13+ asset graph (`orchestration/definitions.py`)**:

```mermaid
flowchart LR
  L0["Stage 0: Foundation<br/>orchestration/defs/0_foundation<br/>ClearanceScope · OSINT Allowlist · IP Firewall"]
  L1["Stage 1: Ingestion<br/>orchestration/defs/1_ingestion<br/>dlt Arrow + USE_LOCAL_SCRAPES Cache"]
  L2["Stage 2: Extraction<br/>orchestration/defs/2_extraction<br/>Beer-Lambert / Topological + BAML + OCR + Wargaming .odt"]
  L3["Stage 3: Indexing<br/>orchestration/defs/3_indexing<br/>CocoIndex 1.4 (embeddinggemma-2 768-d) -> LanceDB v2.2 Blob V2"]
  L4["Stage 4: Analytics & Graphs<br/>orchestration/defs/4_analytics<br/>DuckDB 1.5 VARIANT + DuckLake 1.0 + Gaffer Entities/Edges"]
  L5["Stage 5: Agent Ops & Checks<br/>orchestration/defs/5_agent_ops<br/>Bailo v2 Cards · Stroom OFFICIAL JSONL · TRL/IP/AirGap @asset_checks"]

  L0 --> L1 --> L2 --> L3 --> L4 --> L5
```

### 1.1 Embedded Multimodal Lakehouse Primitives (`DuckDB 1.5` + `DuckLake 1.0` + `LanceDB v2.2`)

1. **Lance Format `v2.2` (`Blob V2`) Multi-Semantic Storage:**
   - Stores `<64 KB` component thumbnails/patches **Inline**, `64 KB–4 MB` `.HIF` / `TIFF` / `BMP` / `JPEG` freight radiographs **Packed** in sidecars, and `>4 MB` 3D NEMA `DICOS (.dcs)` CT volumes or multi-page schematics in **Dedicated** byte-range-readable files isolated from compaction — reducing storage footprint by **>50%** and delivering **`68×–75×` faster random-access reads** than Parquet on local NVMe.
2. **DuckDB `1.5` (`VARIANT` Shredding) & `DuckLake 1.0` ACID Catalog:**
   - Deeply nested smartphone ECAD hierarchies, Bailo v2 compliance cards, and Gaffer element properties shred automatically into columnar `VARIANT` sub-columns (**up to `100×` faster** semi-structured SQL), while `DuckLake 1.0` tracks ACID transactions, Iceberg-compatible deletion vectors (for GDPR/PII redaction), and **snapshot time-travel** inside a single local SQLite/DuckDB catalog file (`2df27754` Q63 power-cycle resilience).
   - `motherduck/` isolates cloud MotherDuck federated Dives strictly to `ClearanceScope.PUBLIC` (`Zone A`), routing `INTERNAL` and `RESTRICTED` queries exclusively to local on-disk DuckLake + zero-copy Apache Arrow `lance` scans.
3. **BAML `v0.226.3` Schema-Constrained Extraction (`baml_src/`):**
   - Eight standalone `.baml` specifications (`clients.baml`, `generators.baml`, `hardware_forensics.baml`, `cocreation_challenges.baml`, `trl_assessment.baml`, `wargaming_audio.baml`, `smart_assistant.baml`, `oss_governance.baml`) enforce deterministic typed outputs, calibrated confidence scores, and explicit uncertainty/abstention fields across all three HMGCC challenges.

---

## 2. CocoIndex `1.4` vs `CocoInsight`: Architectural Decision Record

### 2.1 CocoIndex `1.4` Production Primitives (`cocoindex_flows/`)
All indexing apps in `cocoindex_flows/` (`_shared/_lifespan.py`, `infrastructure/codebase_indexing.py`, `hmgcc/flows.py`) target the **CocoIndex v1 (`1.4.0`) serverless engine** verified by `scripts/cli/cocoindex_api_scan.py`:
- Uses `@coco.fn`, `coco.App`, embedded **LMDB** memoisation (`__coco_memo_type_id__`), debounced `localfs.walk_dir(..., live=True)` for on-the-fly analyst tear-down folder drops (`2df27754` Q61/Q62), targeted single-component updates (`App.update(component_selector=...)`), dry-run `preview=True`, and `lancedb.mount_table_target` with **`google/embeddinggemma-2` (`768-d`)** + full-text search (`declare_fts_index`) hybrid Reciprocal Rank Fusion (RRF).

### 2.2 Why We Ship Self-Hosted UKIC Lineage Views Instead of `CocoInsight`
Upstream research (`cocoinsight-v0-research.md`) audited **CocoInsight** (`https://cocoindex.io/cocoinsight`), a hosted zero-retention React UI that connects over CORS to a local `127.0.0.1:49344` server:
- **Upstream V1 Compatibility Gap (`cocoindex-io/cocoindex#1351`):** CocoInsight's `cocoindex server` CLI and `from cocoindex.setting import ServerSettings` API belong to the V0 (`FlowBuilder`) era; CocoIndex V1 intentionally eliminated the engine-bookkeeping HTTP server in favour of embedded LMDB.
- **Air-Gap Incompatibility:** Even with zero server-side retention, loading an external hosted web bundle (`https://cocoindex.io`) is impossible inside HMGCC's disconnected `compose.airgap.yaml` / classified wargaming / on-premises customs environments (`78b7c162`, `4b8684bb`, `a176bba9`).
- **Architectural Resolution:** `/Users/cianmacandeisigh/dev/hmgcc` ships **100% self-hosted UKIC `ic-ui-kit` pipeline, Gaffer topology, and Bailo lineage visualisers** inside `web/apps/hmgcc-console` and `notebooks/00..02.py`. An optional `COCOINSIGHT_ENABLED` environment toggle is reserved strictly for future Zone-A developer debugging if upstream stabilises a local V1 HTTP inspector.

---

## 3. UKIC Agentic Web Stack, AG-UI Streaming & Bombadil LTL Verification (`web/`)

Synthesising `web-stack-best-practices-v0.md` and `Open Source Integration for HMGCC.pdf` for sovereign air-gapped deployment:

### 3.1 Runtime Selection: Local Node/Hono + Vite/TanStack Over Cloud-Only Edge Workers
- While TanStack Start v1 (`setupRouterSsrQueryIntegration`, Zod-typed `createServerFn`) supports Cloudflare Workers for public SaaS apps, **HMGCC deliverables must run without public cloud access on Ubuntu, Windows 11, or VMware vSphere** (`78b7c162`, `2df27754` Q24/Q57/Q72).
- Therefore, `/Users/cianmacandeisigh/dev/hmgcc/web/` pairs:
  1. **`web/packages/ic-ui-theme/`**: Zero-network UKIC `ic-ui-kit` design tokens (`--ic-classification-official: #2b71c7`, `--ic-status-anomalous-default: #7c25c2`, `Nunito Sans` / `Open Sans` / `Source Code Pro`) and accessible `UK OFFICIAL` protective marking headers/footers.
  2. **`web/hono-api/`**: Lightweight TypeScript **Hono** API gateway serving `/health`, `/inspection` (AG-UI SSE streams), `/oss_governance` (Bailo v2 cards, Gaffer elements, Stroom `OFFICIAL` JSONL, CyberChef HITL recipes, NCSC compliance), `/challenges` (all 4 HMGCC challenge specs), and `/plans` (`PLAN-01`..`PLAN-05`).
  3. **`web/apps/hmgcc-console/`**: Production Vite + React + TypeScript analyst console (`XRayForensicsView`, `GafferTopologyView`, `OssGovernanceView`, `WargamingAudioView`, `FiveFuturePlansView`) packaged into `bonneagar/stacks/hmgcc-web/` with an `internal: true` `compose.airgap.yaml` overlay.

### 3.2 AG-UI Event Taxonomy & CopilotKit Drift Governance
- **Canonical AG-UI SSE Protocol (`packages/agui-bridge/` + `web/hono-api/`):** Implements the open SSE event model across Lifecycle (`RUN_STARTED`, `RUN_FINISHED`, `RUN_ERROR`, `STEP_STARTED`, `STEP_FINISHED`), Text (`TEXT_MESSAGE_START`/`CONTENT`/`END`), Tool Call (`TOOL_CALL_START`/`ARGS`/`END`/`RESULT`), State (`STATE_SNAPSHOT`, `STATE_DELTA`, `MESSAGES_SNAPSHOT`), Activity, Reasoning, and Special (`INTERRUPT_REQUEST` for **HITL operator confirmation**, `CUSTOM`) — avoiding deprecated `THINKING_*` events and avoiding CopilotKit v1->v2 (`1.59.3+`) GraphQL lock-in by exposing clean typed SSE endpoints directly.

### 3.3 Property-Based UI Safety Verification via Antithesis Bombadil (`.ltl.ts`)
- For national-security operator consoles, unit tests alone can miss temporal UI state bugs (e.g., an `OFFICIAL` banner disappearing during modal transitions, or a CyberChef/seizure action firing before HITL confirmation).
- `web/apps/hmgcc-console/bombadil/hmgcc_console.ltl.ts` codifies **Linear Temporal Logic (LTL)** invariants (`G(rendered -> official_banner_visible)`, `G(cyberchef_dispatch -> P(hitl_operator_confirmed))`, `G(dataset_export -> deliverable_to_hmgcc == true)`) verifiable with `@antithesishq/bombadil` autonomous Chromium exploration.
