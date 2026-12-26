# 04 — HMGCC / UKIC Open-Source Capability Audit & Sovereign Infrastructure Tooling

> **Sources Synthesised (Local Offline Extraction & Repo Audit from `hmgcc_corpus_raw/` -> `stedding/hmgcc/`):**
> 1. **6 Cloned UKIC / GCHQ / MI6 / NCSC Open-Source Repositories:** `Bailo/`, `Gaffer/`, `stroom/`, `CyberChef/`, `ic-ui-kit/`, `Device-Security-Guidance-Configuration-Packs/`
> 2. `Open%20Source%20Integration%20for%20HMGCC.pdf.pdf` (13 pages, 39 references — *TanStack Start, TanStack DB, AG-UI, CopilotKit v1.50 & UKIC Design Systems*)
> 3. `Data%20Infrastructure%20Tool%20Analysis.pdf.pdf` (15 pages, 44 references — *LanceDB v2.2 Blob V2, dlt AI Workbench, DuckDB 1.5 / DuckLake 1.0, PostgreSQL 18/19 & Lakekeeper*)
> 4. `Research%20Komodo.do%20and%20Pangolin.net%20Features.pdf.pdf` (14 pages, 32 references — *Komodo v2.0–2.1.2 PKI/Swarm Orchestration & Pangolin v1.16–1.18 WireGuard ZTNA*)
>
> **Standalone Repository Mapping:** Implemented in `agents/tools/hmgcc_integrations.py`, `web/{packages/ic-ui-theme,hono-api,apps/hmgcc-console}/`, `notebooks/00..02.py`, and all **18 `GOLD_STANDARD` stacks** under `bonneagar/stacks/`.

---

## 1. Source-Code Capability Audit of the 6 Cloned HMGCC / UKIC Open-Source Repositories

Direct read-only inspection of the six official UK national-security repositories in `hmgcc_corpus_raw/` establishes their exact schemas, licences, runtime stacks, and standalone integration contracts in `/Users/cianmacandeisigh/dev/hmgcc`:

### 1.1 Master UKIC / GCHQ / NCSC Repository Audit Table

| Repository (`hmgcc_corpus_raw/`) | Upstream GitHub & Custodian | Licence | Inspected Architecture & Key Source Modules | Standalone `/Users/cianmacandeisigh/dev/hmgcc` Integration |
|:--|:--|:--|:--|:--|
| **`Bailo/`** | `gchq/Bailo` (GCHQ) | **Apache-2.0** (`LICENSE.txt`) | TypeScript Express **v2 REST API** (`backend/src/routes/v2/{model,schema,release,review,modelTransfer,artefactScanning,entities,system,uiConfig,user}`) + React UI + Python client (`>=3.10`). Compose stack runs **MongoDB replica set** (`8.2.6-ubi9`), **MinIO** S3 (`2025.7.23`), and **ClamAV** (`1.4.3_base`) malware scanning. Governance uses **JSON Schema Draft-07** Model Cards & Data Cards (`backend/docs/notebooks/set_schema.py`, migration `021_add_review_role_array_to_schemas.ts`). | `agents/tools/hmgcc_integrations.py` (`build_bailo_model_card_v2`, `build_bailo_data_card_v2`, `export_bailo_compliance_bundle`) + `bonneagar/stacks/bailo/` 6-file `GOLD_STANDARD` stack + `web/apps/hmgcc-console/src/views/OssGovernanceView.tsx`. |
| **`Gaffer/`** | `gchq/Gaffer` (GCHQ — *marked archived upstream in `README.md`, contact `oss@gchq.gov.uk`*) | **Apache-2.0** (Crown Copyright 2016–2025) | Java Maven multi-module (`uk.gov.gchq.gaffer:gaffer2`, `2.3.3-SNAPSHOT`, Java 8/11, Accumulo `2.0.1`). Modules: `core`, `library`, `store-implementation` (`accumulo-store`, `federated-store`, `map-store`, `proxy-store`, `simple-federated-store`), `rest-api` (`spring-rest`, `map-rest`, `accumulo-rest`). Property-graph elements serialize `Entity` & `Edge` objects (`class: uk.gov.gchq.gaffer.data.element.{Entity,Edge}`, `group`, `vertex`, `source`, `destination`, `directed`, `properties`) with query-time aggregation & visibility hooks. | `agents/tools/hmgcc_integrations.py` (`build_gaffer_pcb_topology_graph`, `validate_gaffer_elements`) + `bonneagar/stacks/gaffer/` (`map-store` REST `2.3.2`) + `GafferTopologyView.tsx` (paired with FalkorDB inside `bonneagar/stacks/lakehouse/`). |
| **`stroom/`** | `gchq/stroom` (GCHQ) | **Apache-2.0** (Crown Copyright 2016–2025, `LICENCE.txt`) | **60 Gradle Java modules** (v7.10/v7.11 docs, jOOQ `3.20.1`, SnakeYAML `2.6`): `stroom-analytics`, `stroom-annotation`, `stroom-data`, `stroom-pipeline`, `stroom-index`, `stroom-dashboard`, `stroom-security`, etc. `content-packs.yml` binds `gchq/stroom-content` (`core-xml-schemas`, **`event-logging-xml-schemas`**, `internal-dashboards`, `example-index` `vllm` branch). Preserves raw ingested logs alongside XSLT-normalised events. | `agents/tools/hmgcc_integrations.py` (`build_stroom_audit_event`, `write_stroom_events_jsonl` emitting `OFFICIAL` `event-logging:v4.2` records) + **dedicated new `bonneagar/stacks/stroom/` 6-file `GOLD_STANDARD` SIEM stack**. |
| **`CyberChef/`** | `gchq/CyberChef` (GCHQ) | **Apache-2.0** (`LICENSE`) | Webpack/Babel ES module app (`src/{core,node,web}`, Docker port `8080:80`) packing **475 `.mjs` deterministic operations** (`src/core/operations/*.mjs`: `AESDecrypt`, `AnalyseHash`, `AnalyseUUID`, hex/Base64, entropy, compression, X.509, checksums). Explicitly notes cryptographic ops are for analyst inspection, not production security assurance. | `agents/tools/hmgcc_integrations.py` (`build_cyberchef_offline_recipe`, `decode_and_inspect_payload_offline` with `requires_hitl_confirmation=True`, Shannon entropy, TLV & 128-byte VESA EDID decoding) + **dedicated new `bonneagar/stacks/cyberchef/` 6-file `GOLD_STANDARD` stack**. |
| **`ic-ui-kit/`** | `mi6/ic-ui-kit` + `mi6/ic-design-system` (MI6 + GCHQ + MI5 + HMGCC) | **MIT** (code) / **OGL v3.0** (`design.sis.gov.uk` guidance) | Monorepo with 9 packages (`web-components`, `react`, `fonts`, `docs`, `codemod`, `nextjs`, `canary-*`) housing **70 StencilJS Web Components** wrapped in `@ukic/react`. Includes `<ic-classification-banner>` (`ic-classification-banner.tsx`) supporting native UK protective markings (`default`, **`official`**, `official-sensitive`, `secret`, `top-secret`) + GDS-derived WCAG a11y controls. | `web/packages/ic-ui-theme/` (`tokens.ts`, `official-banner.tsx` with `UK OFFICIAL` `#2b71c7` header/footer), `web/apps/hmgcc-console/`, and all 3 Marimo workbenches (`notebooks/00..02.py`). |
| **`Device-Security-Guidance-Configuration-Packs/`** | `ukncsc/Device-Security-Guidance-Configuration-Packs` (NCSC) | **Apache-2.0** (Crown Copyright 2025) | Multi-platform MDM hardening baselines: `Microsoft/Windows` (**`Configurations - NCSC 2025.{csv,md}`** + 5 **AppLocker** XML allowlists for `appx`, `dll`, `exe`, `msi`, `script`), `Google/Android` & `Google/ChromeOS` (`NCSC_ChromeOS_2025_configurations.{csv,md}`), and `Apple/{iOS,macOS}` (`.mobileconfig`) for Intune, Google Workspace, and Jamf Pro. | `agents/tools/hmgcc_integrations.py` (`AirGapWorkstationProfile`, `evaluate_device_security_compliance` verifying 8/8 air-gap, Wi-Fi/BLE-disabled, wired-peripheral, full-disk-encryption, AppLocker & audit controls). |

---

## 2. Local-First Agentic Frontend & Protocol Architecture (`Open Source Integration for HMGCC.pdf`)

`Open Source Integration for HMGCC.pdf` defines a four-pillar local-first web architecture realised across `web/` and `packages/agui-bridge/` ([03-LAKEHOUSE-COCOINDEX-AND-AGENTIC-WEB-RESEARCH.md](../adjacent-research/03-LAKEHOUSE-COCOINDEX-AND-AGENTIC-WEB-RESEARCH.md)):

1. **TanStack Start v1 / Vite React + Local-First State:**
   - Isomorphic TypeScript RPCs (`5.5×` SSR throughput; `20,000×` route-matching speedup) and **Nitro** standalone binary compilation allow the web UI and **Hono API** (`web/hono-api/`) to run locally on a disconnected Windows 11 or Ubuntu workstation (`bonneagar/stacks/hmgcc-web/compose.airgap.yaml`).
   - **TanStack DB v0.5** differential-dataflow local persistence (SQLite/PGlite/IndexedDB) ensures instant optimistic UI mutations and multi-week investigative session durability (`2df27754` Q63).
2. **UKIC Design System (`web/packages/ic-ui-theme/` + `@ukic/react`):**
   - Standardises `UK OFFICIAL` protective banners, `Nunito Sans` / `Open Sans` / `Source Code Pro` typography, high-contrast anomaly badges (`#7c25c2`), and Antithesis **Bombadil** Linear Temporal Logic (LTL) UI safety invariants (`web/apps/hmgcc-console/bombadil/hmgcc_console.ltl.ts`).
3. **AG-UI Protocol (SSE Event Streaming):**
   - Streams structured Lifecycle, Text Message, Tool Call, State Delta, and Reasoning/Handoff JSON events over firewall-friendly **HTTP Server-Sent Events (SSE)** (`web/hono-api/src/routes/inspection.ts`), interoperating cleanly with **MCP**, **A2A**, and **Google A2UI v0.9**.
4. **CopilotKit v1.50+ HITL Fabrication Prevention & `AIMock`:**
   - Durable Thread IDs, Multi-Agent Mutual Awareness across `agents/fleet/*`, local `:8888/v1` `BuiltInAgent` routing, mandatory **HITL tool-approval checkpoints** before CyberChef/Stroom actions, and deterministic offline fixture testing.

---

## 3. Modern Data & Multimodal Lakehouse Infrastructure (`Data Infrastructure Tool Analysis.pdf`)

| Infrastructure Pillar | Key 2025–2026 Technical Breakthroughs | Standalone `/Users/cianmacandeisigh/dev/hmgcc` Realisation |
|:--|:--|:--|
| **LanceDB & Lance Format `v2.2` (`Blob V2`)** | **4 adaptive binary tiers:** `Inline` (`<64 KB`), `Packed` (`64 KB–4 MB`), `Dedicated` (`>4 MB` volumetric CT `.dcs` / schematics with byte-range reads outside compaction), and `External` (URI pointers). Cuts multimodal storage **>50%**, reads blobs **`68×–75×` faster than Parquet**, sustains **`70%` MFU**, and bifurcates into **Standalone Embedded** (zero-server local disk) vs **Distributed Namespace** (`lance-ray` + Gravitino `1.1.0`). | Embedded local vector + multimodal binary store for `cocoindex_flows/hmgcc/flows.py` (`768-d` `embeddinggemma-2`) and `bonneagar/stacks/lakehouse/`, joined zero-copy via Apache Arrow inside DuckDB. |
| **`dlt` (`1.28+`) & `dltHub AI Workbench`** | **Apache Arrow + ADBC** columnar EL (**`3.7×` faster**), **`dlt+ Project / Cache / Staging`** Write-Audit-Publish local quarantine, SQLMesh integration, native Iceberg output, and MCP **Ontology-Driven Data Modeling**. | Powers `packages/dlt-common/` and `dlt_sources/{hmgcc,hardware_forensics,defence,cyber_oversight,geospatial_forensics}/` with `USE_LOCAL_SCRAPES=true` offline-first determinism. |
| **DuckDB `1.5` / `1.5.2` & `DuckLake 1.0`** | **DuckDB 1.5 `VARIANT` + automated JSON shredding** (**up to `100×` faster** nested queries); **`6×–18×` faster** block-metadata `min`/`max`. **DuckLake 1.0** provides an ACID SQL metadata catalog over Parquet with data inlining, clustering, bucket partitioning, geometry/variant types, Iceberg-compatible deletion vectors (GDPR purge), and **snapshot time-travel**. | Local ACID analytical engine & `motherduck/` federated SQL Dives (`hardware_forensics_dive.py`, `cocreation_portfolio_dive.py`, `geospatial_corridor_dive.py`). |
| **PostgreSQL `18 -> 19` & PlanetScale Metal** | **PostgreSQL 18** Linux **`io_uring` Asynchronous I/O** (**up to `3×` faster** scans/vacuums), `pg_upgrade` planner stats retention + `--swap`, default `VIRTUAL` generated columns, native **`uuidv7()`**, `RETURNING OLD/NEW` CDC auditing, OAuth & `18.1` CVE patches (`CVE-2025-12817`, `CVE-2025-12818`); **PG 19** in-core plan advice, online `REPACK`, parallel autovacuum; direct-attached NVMe + `sqlcommenter` Traffic Control. | Backs `bonneagar/stacks/lakehouse/` relational metadata, Pulumi Tier-4 Postgres state catalog, Infisical, Langfuse, and Stroom metadata stores. |
| **Lakekeeper (Rust Iceberg REST Catalog)** | Single-binary **Apache-2.0 Rust** Apache Iceberg REST Catalog (zero JVM GC pauses, stateless over PG `15+`), enforcing `Server -> Project -> Warehouse -> Namespace -> Table/View` isolation, **OIDC JWT auth** + embedded **AWS Cedar** / CNCF **OpenFGA** row/column policies, Warehouse soft-delete recovery, Kafka/NATS events, and Data Contracts. | Governs multi-agency Iceberg warehouses inside `bonneagar/stacks/lakehouse/` for `PLAN-01` Border Force and `PLAN-05` Sovereign Appliance deployments. |

---

## 4. Sovereign Enclave Orchestration & Zero-Trust Access (`Research Komodo.do and Pangolin.net Features.pdf`)

### 4.1 Komodo `v2.0 – v2.1.2` (Rust GitOps & Container/Swarm Orchestrator, GPL-3.0)
- **Rust Core + Stateless Periphery:** `bonneagar/stacks/komodo/` + `bonneagar/komodo/stacks.toml` declaratively manage all 18 HMGCC stacks across Docker, daemonless **Podman**, and **Docker Swarm**.
- **v2.0 Mutual PKI & Outbound Periphery:** Replaces static passkeys with **automated mutual PKI keypair exchange & rotation**, **Outbound Periphery** persistent WebSockets traversing NAT/outbound-only firewalls, **Reusable Onboarding Keys**, Debian Bookworm (**OpenSSL v3**), strict Semver image tags, and v2.1.0 native Swarm `.env` sourcing + digest auto-update polling.

### 4.2 Pangolin `v1.16.0 – v1.18.1+` (WireGuard ZTNA & Identity-Aware Proxy, AGPL-3.0 / FCL)
- **Outbound-Only WireGuard Sites & Per-Resource ZTNA:** `bonneagar/stacks/pangolin/` + `bonneagar/pangolin/{apply-blueprint.sh,preflight-blueprint.py}` enforce zero open inbound ports, OIDC RBAC, **v1.16 SSH Auth-Daemon** short-lived certificates + **PAM JIT** ephemeral Linux accounts, **v1.17 SIEM TCP/UDP log streaming** (feeding `bonneagar/stacks/stroom/`), **v1.18 Multi-Site HA latency routing**, and **OT/IIoT Golden Image + Blueprint** zero-touch appliance provisioning (`PLAN-05`).

### 4.3 Two-Mode Deployment Across the 18-Stack `bonneagar/stacks/` Fleet

Full operational runbook details live in [04-PRODUCTION-DEPLOYMENT-AND-AIRGAP-OPERATIONS.md](../adjacent-research/04-PRODUCTION-DEPLOYMENT-AND-AIRGAP-OPERATIONS.md):
- **Mode A — Sovereign R&D Enclave (`compose.yaml` + `sidecar.yaml` + `pangolin.yaml` + `blueprint.yaml`):** Locket `tmpfs` secret injection (`infisical://dev-baile/hmgcc/...`), self-hosted 4-tier Pulumi state (`file://` / Garage S3), and Komodo v2 Outbound Periphery riding inside Pangolin private WireGuard tunnels (`*.hmgcc.internal`).
- **Mode B — 100% Disconnected Wired HMGCC Handover Enclave (`compose.airgap.yaml` + `scripts/devops/package-airgap-bundle.sh`):** Docker `internal: true` zero-egress bridge across `hmgcc-poc`, `hmgcc-web`, and `hmgcc-dagster`, pre-seeded with quantized `Gemma 4 E4B`/`26B-A4B` GGUFs and royalty-free `DuckLake`/`LanceDB` baselines for disconnected Windows 11, Ubuntu, or VMware vSphere sponsor installation.
