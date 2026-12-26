# GCHQ Bailo v2 Model & Dataset Compliance Registry (`bonneagar/stacks/bailo/`)

GCHQ Bailo (`Apache-2.0`) model and dataset governance registry storing Bailo v2 Model Cards, Data Cards, `deliverable_to_hmgcc` royalty-free attestations, and TRL gates.

Conforms to the 6-file [`GOLD_STANDARD`](../../GOLD_STANDARD.md) contract and reconciles via [`../../komodo/stacks.toml`](../../komodo/stacks.toml).

## Services

| Service | Pinned Image | Loopback / Internal Port |
|:--|:--|:--|
| `bailo` | `ghcr.io/gchq/bailo:2.0.0` | `8080->8080` |
| `bailo-mongo` | `mongo:7.0.14` | `internal->n/a` |
| `bailo-redis` | `redis:7.2.6-alpine` | `internal->n/a` |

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
