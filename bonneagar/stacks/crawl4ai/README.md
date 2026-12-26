# Crawl4AI Allowlisted OSINT Crawler & Native MCP Server (`bonneagar/stacks/crawl4ai/`)

Self-hosted Crawl4AI (`0.9.6`, `:11235`) with bearer auth and native MCP SSE/HTTP for Zone-A allowlisted UK MoD, Dstl, jHub, Cranfield, and NCSC OSINT ingestion.

Conforms to the 6-file [`GOLD_STANDARD`](../../GOLD_STANDARD.md) contract and reconciles via [`../../komodo/stacks.toml`](../../komodo/stacks.toml).

## Services

| Service | Pinned Image | Loopback / Internal Port |
|:--|:--|:--|
| `crawl4ai` | `unclecode/crawl4ai:0.9.6` | `11235->11235` |

## Deployment

### Mode A — Sovereign Pangolin EE + Komodo v2 Private Enclave

```bash
docker compose -f compose.yaml -f sidecar.yaml -f pangolin.yaml --env-file .env.example up -d
# Sovereign OCI enclave (`newt_default` outbound WireGuard tunnel):
docker compose -f compose.yaml -f compose.oci.yaml -f sidecar.yaml --env-file .env.example up -d
```
