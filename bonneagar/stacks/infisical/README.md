# Infisical Sovereign Secrets Vault (`bonneagar/stacks/infisical/`)

Self-hosted Infisical (`v0.167.8`, `:8081`) Universal Auth vault backing Locket `tmpfs` secret hydration across all 18 HMGCC Bonneagar stacks.

Conforms to the 6-file [`GOLD_STANDARD`](../../GOLD_STANDARD.md) contract and reconciles via [`../../komodo/stacks.toml`](../../komodo/stacks.toml).

## Services

| Service | Pinned Image | Loopback / Internal Port |
|:--|:--|:--|
| `infisical` | `infisical/infisical:v0.167.8` | `8081->8080` |
| `infisical-postgres` | `postgres:16.15-alpine3.23` | `internal->n/a` |
| `infisical-redis` | `redis:7.2.6-alpine` | `internal->n/a` |

## Deployment

### Mode A — Sovereign Pangolin EE + Komodo v2 Private Enclave

```bash
docker compose -f compose.yaml -f sidecar.yaml -f pangolin.yaml --env-file .env.example up -d
# Sovereign OCI enclave (`newt_default` outbound WireGuard tunnel):
docker compose -f compose.yaml -f compose.oci.yaml -f sidecar.yaml --env-file .env.example up -d
```
