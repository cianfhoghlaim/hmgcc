# HMGCC 5-Stage Dagster Asset Orchestrator (`bonneagar/stacks/hmgcc-dagster/`)

Executes the 5-stage Dagster 1.13+ asset graph (`0_foundation` -> `1_ingestion` -> `2_extraction` -> `3_indexing` -> `4_analytics` -> `5_agent_ops` TRL/IP/AirGap checks).

Conforms to the 6-file [`GOLD_STANDARD`](../../GOLD_STANDARD.md) contract and reconciles via [`../../komodo/stacks.toml`](../../komodo/stacks.toml).

## Services

| Service | Pinned Image | Loopback / Internal Port |
|:--|:--|:--|
| `hmgcc-dagster-webserver` | `ghcr.io/hmgcc-platform/hmgcc-dagster:1.13.2` | `3010->3010` |
| `hmgcc-dagster-daemon` | `ghcr.io/hmgcc-platform/hmgcc-dagster:1.13.2` | `internal->n/a` |
| `hmgcc-dagster-code` | `ghcr.io/hmgcc-platform/hmgcc-dagster-code:1.13.2` | `4010->4010` |
| `hmgcc-dagster-postgres` | `postgres:16.15-alpine3.23` | `internal->n/a` |

## Deployment

### Mode A — Sovereign Pangolin EE + Komodo v2 Private Enclave

```bash
docker compose -f compose.yaml -f sidecar.yaml -f pangolin.yaml --env-file .env.example up -d
# Sovereign OCI enclave (`newt_default` outbound WireGuard tunnel):
docker compose -f compose.yaml -f compose.oci.yaml -f sidecar.yaml --env-file .env.example up -d
```

### Mode B — 100% Disconnected Wired Air-Gap Enclave (`compose.airgap.yaml`)

```bash
docker compose -f compose.yaml -f compose.airgap.yaml --env-file .env.example up -d
```
