# `bonneagar/` — HMGCC Sovereign Enclave & Air-Gap Infrastructure as Code

Unified Docker Compose stack fleet (18 `GOLD_STANDARD` stacks), self-hosted 4-tier Pulumi IaC (`iac/`), Komodo v2 Outbound PKI Periphery GitOps (`komodo/`), Fossorial Pangolin EE `1.28.3` WireGuard ZTNA blueprints (`pangolin/`), and non-root Locket `tmpfs` Infisical secret sidecars (`locket-shim/`).

## Two-Mode Sovereign Deployment Model

1. **Mode A — Sovereign Two-Host Enclave (`compose.yaml` + `compose.oci.yaml` + `sidecar.yaml`)**:
   - **Zero Inbound Firewall Ports**: Every service binds `127.0.0.1` on the host or attaches privately to `newt_default` (`compose.oci.yaml`) behind Pangolin EE `1.28.3` outbound WireGuard Site tunnels and Pocket ID OIDC Multi-Role RBAC (`*.hmgcc.internal` / `${HMGCC_BASE_DOMAIN}`).
   - **Komodo v2.1+ Outbound PKI Periphery**: Edge Periphery agents initiate outbound-only PKI-authenticated WebSocket connections to Komodo Core (`:9120`), reconciling declarative stacks from [`komodo/stacks.toml`](komodo/stacks.toml).
   - **Locket `tmpfs` Secret Hydration**: Non-root (`65532:65532`), read-only [`locket-shim/`](locket-shim/Dockerfile) hydrates `infisical://dev-baile/hmgcc/...` URIs into an in-memory `noexec,nosuid` `tmpfs` volume (`/run/secrets/locket:ro`).
   - **Self-Hosted 4-Tier Pulumi State**: Managed via [`../scripts/devops/pulumi-backend.sh`](../scripts/devops/pulumi-backend.sh) (`file://` local -> Garage S3 `s3://pulumi-state` -> encrypted `rclone` Plane 3 DR -> PostgreSQL catalog) with zero Pulumi Cloud dependency.

2. **Mode B — 100% Disconnected Wired-Only HMGCC Sponsor Enclave (`compose.airgap.yaml`)**:
   - Enforces kernel-level `internal: true` Docker bridge networks (no default gateway or NAT route), `CLEARANCE_SCOPE=RESTRICTED`, `HF_HUB_OFFLINE=1`, and wired-only NCSC *Device Security Guidance* controls.
   - Packaged into portable SHA-256 attested offline installation tarballs via [`../scripts/devops/package-airgap-bundle.sh`](../scripts/devops/package-airgap-bundle.sh).

## 18-Stack Production Fleet (`stacks/`)

| Tier | Stack | Primary Service & Port | Air-Gap Overlay |
|:--|:--|:--|:--|
| HMGCC App | [`stacks/hmgcc-poc/`](stacks/hmgcc-poc/README.md) | Condensed X-Ray & Wargaming PoC Workbench (`:2728->2718`), Gemma 4 (`:8888`), Telemetry Sink (`:8090`) | `compose.airgap.yaml` |
| HMGCC App | [`stacks/hmgcc-web/`](stacks/hmgcc-web/README.md) | UKIC `ic-ui-kit` Analyst Console (`:3000`) + Hono/oRPC/AG-UI 1.0 SSE API (`:8787`) | `compose.airgap.yaml` |
| HMGCC App | [`stacks/hmgcc-dagster/`](stacks/hmgcc-dagster/README.md) | 5-Stage Dagster 1.13+ Webserver (`:3010`), Daemon, & Pipeline Code Server (`:4010`) | `compose.airgap.yaml` |
| GCHQ / UKIC OSS | [`stacks/bailo/`](stacks/bailo/README.md) | GCHQ Bailo v2 Model & Dataset Compliance Registry (`:8080`) | `compose.airgap.yaml` |
| GCHQ / UKIC OSS | [`stacks/gaffer/`](stacks/gaffer/README.md) | GCHQ Gaffer `v2.3.2` Hardware & Supply-Chain Property Graph (`:8082->8080`) | `compose.airgap.yaml` |
| GCHQ / UKIC OSS | [`stacks/stroom/`](stacks/stroom/README.md) | GCHQ Stroom `v7.9.0` `OFFICIAL` Audit & `event-logging` SIEM (`:8084->8080`) | `compose.airgap.yaml` |
| GCHQ / UKIC OSS | [`stacks/cyberchef/`](stacks/cyberchef/README.md) | GCHQ CyberChef `10.19.4` Offline Payload Inspection Workstation (`:8440->8080`) | `compose.airgap.yaml` |
| Data & Lakehouse | [`stacks/lakehouse/`](stacks/lakehouse/README.md) | Garage S3 (`:3900`), Postgres 16 pgvector/DuckLake (`:5432`), Lakekeeper (`:8181`), LanceDB (`:8182`), FalkorDB (`:6380`) | `compose.airgap.yaml` |
| AI & Extraction | [`stacks/unsloth-serve/`](stacks/unsloth-serve/README.md) | Local Quantized Gemma 4 `26B-A4B` & `E4B` GGUF Server (`:8888`) | `compose.airgap.yaml` |
| AI & Extraction | [`stacks/docling-serve/`](stacks/docling-serve/README.md) | Offline Multimodal PDF & Schematic OCR Server (`:5001`) | `compose.airgap.yaml` |
| AI & Extraction | [`stacks/litellm/`](stacks/litellm/README.md) | 3-Tier Model Router (`:4000`, Gemini 4 -> Vertex -> Local Gemma 4 `:8888`) | — |
| AI & Extraction | [`stacks/crawl4ai/`](stacks/crawl4ai/README.md) | Allowlisted OSINT Crawler & Native MCP Server (`:11235`) | — |
| Observability | [`stacks/langfuse/`](stacks/langfuse/README.md) | OpenTelemetry Agent & BAML Trace Server (`:3001`) | — |
| Control Plane | [`stacks/infisical/`](stacks/infisical/README.md) | Sovereign Secrets Vault (`v0.167.8`, `:8081`) | — |
| Control Plane | [`stacks/komodo/`](stacks/komodo/README.md) | Komodo Core `2.1.2` Outbound PKI GitOps Orchestrator (`:9120`) | — |
| Control Plane | [`stacks/pangolin/`](stacks/pangolin/README.md) | Fossorial Pangolin EE `1.28.3` + Gerbil WireGuard + Pocket ID OIDC (`:3002`) | — |
| Agent Workbench | [`stacks/paseo/`](stacks/paseo/README.md) | Paseo `v0.21.6` Antigravity `agy acp` Worktree Orchestrator (`:6767`) | — |
| Agent Workbench | [`stacks/adk-web/`](stacks/adk-web/README.md) | Google DeepMind ADK Web Studio `v2.16.0` (`:8020`) | — |

## Static Verification Gates

```bash
bash scripts/devops/stack-doctor.sh --strict --check-grammar
bun scripts/devops/hmgcc-stack-lint.ts
python3 scripts/devops/remediate-sidecars.py --check
bash scripts/devops/pulumi-backend.sh status
bash scripts/devops/package-airgap-bundle.sh --dry-run
```

See [`GOLD_STANDARD.md`](GOLD_STANDARD.md), [`iac/README.md`](iac/README.md), and [`komodo/README.md`](komodo/README.md) for detailed specifications.
