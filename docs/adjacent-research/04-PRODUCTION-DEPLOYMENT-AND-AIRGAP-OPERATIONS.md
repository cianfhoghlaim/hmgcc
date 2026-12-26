# 04 — Production Deployment & Air-Gap Enclave Operations (18-Stack Bonneagar Runbook)

> **Refactored Lineage:** Synthesised from `sruth/cianchosaint/docs/DEPLOYMENT.md`, `LIVE-DEPLOYMENT-PLAN.md`, `configuration-surface.md`, and `USAGE-GUIDELINES.md`, combined with [04-HMGCC-OSS-AND-INFRA-TOOLING.md](../corpus/04-HMGCC-OSS-AND-INFRA-TOOLING.md).
>
> **Standalone Repository Mapping:** `bonneagar/{GOLD_STANDARD.md,iac,pangolin,komodo,locket-shim,stacks/*}`, `scripts/devops/{stack-doctor.sh,hmgcc-stack-lint.ts,remediate-sidecars.py,pulumi-backend.sh,package-airgap-bundle.sh}`, `.infisical.env`, and `mise.toml`.

---

## 1. Two-Mode Sovereign Deployment Philosophy

To comply simultaneously with HMGCC's R&D agility clause (*"You can develop the algorithm using cloud resources..."*) and strict handover clause (*"...but the sponsors will want it on their own premises without access to the public cloud"*, `78b7c162`, plus *"fully self-contained from first use"* on Windows 11 / Ubuntu / VMware vSphere, `2df27754` Q24/Q57/Q72), `/Users/cianmacandeisigh/dev/hmgcc` supports two rigorously validated deployment modes from a single declarative codebase:

| Dimension | **Mode A: Sovereign Connected / Hybrid R&D Enclave** | **Mode B: 100% Disconnected Wired HMGCC Sponsor Enclave** |
|:--|:--|:--|
| **Compose Overlay** | `compose.yaml` + `sidecar.yaml` + `pangolin.yaml` (+ `compose.oci.yaml` on `newt_default`) | `compose.yaml` + **`compose.airgap.yaml`** (packaged offline via `scripts/devops/package-airgap-bundle.sh`) |
| **Network Posture** | Loopback `127.0.0.1` host ports; **Pangolin EE 1.28.3** outbound-only WireGuard Sites + PocketID OIDC RBAC (`*.hmgcc.internal` / `${HMGCC_BASE_DOMAIN}`); **Komodo v2** Outbound Periphery PKI WebSockets | Docker **`internal: true`** bridge network (**zero default gateway, zero DNS/HTTPS egress**); NCSC 2025 workstation profile (Wi-Fi & Bluetooth disabled, 100% wired peripherals) |
| **Secrets & State** | **Infisical** (`infisical://dev-baile/hmgcc/...`) hydrated onto `tmpfs` (`65532:65532`, `read_only: true`) by `bonneagar/locket-shim/`; **4-tier self-hosted Pulumi** (`file://` -> Garage S3 `s3://pulumi-state` -> rclone Plane 3 -> Postgres catalog; **zero Pulumi Cloud**) | Static offline non-cloud env & pre-vendored GGUF weights (`Gemma 4 E4B` / `26B-A4B`) + pre-seeded `DuckLake 1.0` & `LanceDB v2.2` royalty-free baselines; `!reset []` strips unneeded host ports |
| **ClearanceScope & LLM Tier** | `PUBLIC` (Zone A OSINT R&D via LiteLLM / Gemini 4) or `INTERNAL` (local Unsloth `:8888`) | Locked to **`CLEARANCE_SCOPE=RESTRICTED` / `INTERNAL`** (`HMGCC_AIRGAP_MODE=strict_airgap`, local Unsloth Gemma 4 `:8888` + deterministic CPU fallback) |

---

## 2. The 18 `GOLD_STANDARD` Bonneagar Stacks & Cold-Boot Dependency Order

Every stack under `bonneagar/stacks/` satisfies the **6-file `GOLD_STANDARD` contract** (`compose.yaml`, `sidecar.yaml`, `secrets.env`, `pangolin.yaml`, `blueprint.yaml`, `.env.example` + `compose.oci.yaml` + `README.md`), hardened with non-root UIDs (`1000:1000` or `65532:65532`), `cap_drop: [ALL]`, `no-new-privileges:true`, explicit healthchecks, and **flat `${PANGOLIN_OCI_SITE_NICE_ID}` / `${PANGOLIN_SITE_NICE_ID}` placeholders (zero nested `${A:-${B}}` grammar)**:

| Boot Tier | Stack (`bonneagar/stacks/`) | Default Loopback / Internal Port | Role in HMGCC Platform | Air-Gap Overlay? |
|--:|:--|--:|:--|:--:|
| **1. Secrets** | `infisical` | `127.0.0.1:8443` | Canonical secret vault (`infisical://dev-baile/hmgcc/...`) backing Locket `tmpfs` sidecars | Mode A root |
| **2. Access & GitOps** | `pangolin` | `8443` / WireGuard | Fossorial Pangolin EE `1.28.3` WireGuard ZTNA, OIDC IAP, SSH Auth-Daemon & SIEM log streamer | Mode A ZTNA |
| **2. Access & GitOps** | `komodo` | `127.0.0.1:9120` | Rust Komodo `v2.1.2` Core + mutual-PKI Outbound Periphery orchestrating `bonneagar/komodo/stacks.toml` | Mode A GitOps |
| **3. Storage & Lakehouse** | `lakehouse` | `3900` (Garage S3), `5433` (PG16/pgvector), `8181` (Lakekeeper), `6379` (FalkorDB) | Unified self-hosted object storage (Garage S3), DuckLake/Postgres catalog, Lakekeeper Rust Iceberg REST catalog, LanceDB & FalkorDB | Local NVMe / Enclave |
| **4. Local AI & Extraction** | `unsloth-serve` | `127.0.0.1:8888` | Tier-3 local Unsloth Studio GGUF server (`Gemma 4 E4B` 4–8 GB VRAM & `26B-A4B MoE`) | Embedded in `hmgcc-poc` |
| **4. Local AI & Extraction** | `docling-serve` | `127.0.0.1:5001` | Offline document, table, datasheet, and schematic layout/OCR extraction service | Enclave-ready |
| **4. Local AI & Extraction** | `litellm` | `127.0.0.1:4000` | Unified OpenAI-compatible model router (`MODEL_REGISTRY`) & budget guardrail proxy | Mode A router |
| **4. Local AI & Extraction** | `crawl4ai` | `127.0.0.1:11235` | Self-hosted `Crawl4AI v0.9.6` headless browser harvester for Zone A allowlisted OSINT | Zone A only |
| **5. Observability** | `langfuse` | `127.0.0.1:3000` | OpenTelemetry LLM/BAML trace, latency, and evaluation score ledger | Mode A / Enclave |
| **6. UKIC / GCHQ OSS** | `bailo` | `127.0.0.1:8080` | **GCHQ Bailo v2** ML Model Card & Data Card compliance registry (Mongo + Garage S3 + ClamAV) | Enclave-ready |
| **6. UKIC / GCHQ OSS** | `gaffer` | `127.0.0.1:8082->8080` | **GCHQ Gaffer v2.3.2** REST property-graph store (`map-store`) for PCB & supply-chain topologies | Enclave-ready |
| **6. UKIC / GCHQ OSS** | `stroom` | `127.0.0.1:8084->8080` | **GCHQ Stroom** `OFFICIAL` `event-logging:v4.2` SIEM & immutable audit log ingest stack | Enclave-ready |
| **6. UKIC / GCHQ OSS** | `cyberchef` | `127.0.0.1:8086->80` | **GCHQ CyberChef** offline deterministic binary/TLV/EDID/serial payload inspection workstation | 100% offline static |
| **7. HMGCC Workloads** | `hmgcc-dagster` | `127.0.0.1:3010` | 5-stage Dagster 1.13+ webserver, daemon, and pipeline worker (`orchestration/definitions.py`) | **`compose.airgap.yaml`** |
| **7. HMGCC Workloads** | `hmgcc-web` | `127.0.0.1:3020` / `:8787` | Production UKIC `ic-ui-kit` React console (`web/apps/hmgcc-console`) + `web/hono-api` AG-UI server | **`compose.airgap.yaml`** |
| **7. HMGCC Workloads** | `hmgcc-poc` | `127.0.0.1:2728->2718`, `:8888`, `:8090` | Turnkey Condensed PoC Workbench (Marimo `00..02` + local Gemma 4 `:8888` + Bailo/Gaffer/Stroom telemetry sink) | **`compose.airgap.yaml`** |
| **8. Dev Agent Studios** | `paseo` & `adk-web` | `127.0.0.1:6767` / `:8020` | Self-hosted Paseo worktree orchestrator (`agy acp`) and Google ADK Web Studio for developer R&D | R&D dev only |

---

## 3. Building & Deploying the Disconnected HMGCC Sponsor Bundle (Mode B)

To deliver a **100% self-contained offline installation** onto an HMGCC Windows 11 (WSL2/Docker), Ubuntu LTS, or VMware vSphere host (`2df27754` Q24, Q57, Q72):

```bash
# 1. Pre-flight validate all 18 stacks on the build workstation (0 errors/warnings required)
./scripts/devops/stack-doctor.sh --check-grammar --json
bun ./scripts/devops/hmgcc-stack-lint.ts
python3 ./scripts/devops/remediate-sidecars.py --check
python3 ./bonneagar/pangolin/preflight-blueprint.py

# 2. Package the self-contained air-gap OCI image + GGUF + royalty-free dataset tarball
#    (Outputs strictly outside git tree into /Users/cianmacandeisigh/dev/stedding/airgap_bundles/)
./scripts/devops/package-airgap-bundle.sh --output-dir /Users/cianmacandeisigh/dev/stedding/airgap_bundles

# 3. On the disconnected HMGCC sponsor machine (all Wi-Fi/BLE disabled, wired peripherals only):
docker compose -f bonneagar/stacks/hmgcc-poc/compose.yaml \
               -f bonneagar/stacks/hmgcc-poc/compose.airgap.yaml up -d --no-build

# 4. Run deterministic offline verification & export Bailo/Gaffer/Stroom/CyberChef/NCSC bundle:
python3 scripts/cli/run_hmgcc_poc_demo.py --output-dir /var/tmp/hmgcc_handover --json
```

---

## 4. Eight-Layer Configuration Governance Surface

Adapted from `cianchosaint`'s `configuration-surface.md`, operators modify exactly one authoritative layer per concern:

| Layer | Authoritative File(s) in `/Users/cianmacandeisigh/dev/hmgcc` | Operational Responsibility |
|--:|:--|:--|
| **1 (PRIMARY)** | `dlt_sources/common/` (`SourcePolicy`) & `dlt_sources/hardware_forensics/` | Per-source OCR/verifier confidence thresholds, `deliverable_to_hmgcc` licence tier, and retry/quarantine rules |
| **2** | `meaisinfhoghlaim/models/model_registry.py` & `baml_src/clients.baml` | 3-tier model routing (Zone A Gemini 4 -> Vertex -> Zone B local Unsloth Gemma 4 `:8888` + deterministic fallback) |
| **3** | `agents/security.py` (`ClearanceScope`) | Fail-closed zero-cloud-egress enforcement (`PUBLIC` vs `INTERNAL` vs `RESTRICTED`) and ADK HITL checkpoints |
| **4** | `baml_src/*.baml` | Typed extraction schemas for hardware X-ray verdicts, wargaming `.odt` transcripts, grounded assistant answers, and TRL assessments |
| **5** | `mise.toml` | Unified developer & CI task runner (`poc:demo`, `poc:workbench`, `trl:assess`, `lint:license`, `lint:baml`, `openspec:validate`, `verify:all`) |
| **6** | `.infisical.env` & `bonneagar/stacks/*/secrets.env` | Declarative `infisical://dev-baile/hmgcc/...` secret templates hydrated onto `tmpfs` (never plaintext `.env` in Git) |
| **7 (LEGAL)** | `dlt_sources/common/osint_allowlist.yaml` & `LICENSE.md` | Legally binding British-Isles public-sector OSINT URL allowlist & ADR-004 Option C `Apache-2.0` deliverable boundary |
| **8** | `openspec/specs/` & `openspec/changes/` | Spec-driven engineering governance (`openspec validate <change-id> --strict` + `scripts/cli/trl_assess.py`) |
