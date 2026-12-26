# Komodo v2 Outbound PKI GitOps Core (`bonneagar/stacks/komodo/`)

Komodo Core (`2.1.2`, `:9120`, `GPL-3.0`) + FerretDB (`2.0.0`) + DocumentDB Postgres 17 orchestrating all 18 HMGCC stacks via Outbound PKI Periphery agents (zero static passkeys).

Conforms to the 6-file [`GOLD_STANDARD`](../../GOLD_STANDARD.md) contract and reconciles via [`../../komodo/stacks.toml`](../../komodo/stacks.toml).

## Services

| Service | Pinned Image | Loopback / Internal Port |
|:--|:--|:--|
| `komodo-core` | `ghcr.io/moghtech/komodo-core:2.1.2` | `9120->9120` |
| `komodo-ferretdb` | `ghcr.io/ferretdb/ferretdb:2.0.0` | `internal->n/a` |
| `komodo-documentdb` | `ghcr.io/ferretdb/postgres-documentdb:17.2` | `internal->n/a` |

## Deployment

### Mode A — Sovereign Pangolin EE + Komodo v2 Private Enclave

```bash
docker compose -f compose.yaml -f sidecar.yaml -f pangolin.yaml --env-file .env.example up -d
# Sovereign OCI enclave (`newt_default` outbound WireGuard tunnel):
docker compose -f compose.yaml -f compose.oci.yaml -f sidecar.yaml --env-file .env.example up -d
```
