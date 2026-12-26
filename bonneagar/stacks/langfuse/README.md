# Langfuse v4 OpenTelemetry Agent & BAML Observability (`bonneagar/stacks/langfuse/`)

Self-hosted Langfuse (`4.7.0`, `:3001`) OpenTelemetry trace, prompt, and RAGAS evaluation server for Mode-A R&D agent and BAML extraction pipelines.

Conforms to the 6-file [`GOLD_STANDARD`](../../GOLD_STANDARD.md) contract and reconciles via [`../../komodo/stacks.toml`](../../komodo/stacks.toml).

## Services

| Service | Pinned Image | Loopback / Internal Port |
|:--|:--|:--|
| `langfuse-web` | `langfuse/langfuse:4.7.0` | `3001->3000` |
| `langfuse-worker` | `langfuse/langfuse-worker:4.7.0` | `internal->n/a` |
| `langfuse-clickhouse` | `clickhouse/clickhouse-server:25.8.2` | `internal->n/a` |
| `langfuse-redis` | `redis:7.2.6-alpine` | `internal->n/a` |

## Deployment

### Mode A — Sovereign Pangolin EE + Komodo v2 Private Enclave

```bash
docker compose -f compose.yaml -f sidecar.yaml -f pangolin.yaml --env-file .env.example up -d
# Sovereign OCI enclave (`newt_default` outbound WireGuard tunnel):
docker compose -f compose.yaml -f compose.oci.yaml -f sidecar.yaml --env-file .env.example up -d
```
