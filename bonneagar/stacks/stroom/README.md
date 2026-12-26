# GCHQ Stroom OFFICIAL Audit & event-logging SIEM (`bonneagar/stacks/stroom/`)

GCHQ Stroom (`Apache-2.0`) `event-logging:v4.2` SIEM and datafeed sink ingesting `OFFICIAL` audit JSONL/XML streams and Human-in-the-Loop (HITL) analyst confirmations.

Conforms to the 6-file [`GOLD_STANDARD`](../../GOLD_STANDARD.md) contract and reconciles via [`../../komodo/stacks.toml`](../../komodo/stacks.toml).

## Services

| Service | Pinned Image | Loopback / Internal Port |
|:--|:--|:--|
| `stroom` | `gchq/stroom:v7.9.0` | `8084->8080` |
| `stroom-db` | `mariadb:10.11.9` | `internal->n/a` |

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
