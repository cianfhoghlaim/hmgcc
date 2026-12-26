# Fossorial Pangolin EE 1.28.3 WireGuard ZTNA & Pocket ID OIDC (`bonneagar/stacks/pangolin/`)

Identity-aware WireGuard ZTNA control plane (`fosrl/pangolin:ee-1.28.3` + `gerbil:1.6.1` + `traefik:v3.7.16` + `pocket-id:v3.0.0` passkey OIDC) providing outbound-only Site tunnels.

Conforms to the 6-file [`GOLD_STANDARD`](../../GOLD_STANDARD.md) contract and reconciles via [`../../komodo/stacks.toml`](../../komodo/stacks.toml).

## Services

| Service | Pinned Image | Loopback / Internal Port |
|:--|:--|:--|
| `pangolin` | `fosrl/pangolin:ee-1.28.3` | `3002->3002` |
| `gerbil` | `fosrl/gerbil:1.6.1` | `internal->n/a` |
| `traefik` | `traefik:v3.7.16` | `internal->n/a` |
| `pocket-id` | `ghcr.io/pocket-id/pocket-id:v3.0.0` | `1411->1411` |
| `pangolin-postgres` | `postgres:17.11-alpine3.21` | `internal->n/a` |

## Deployment

### Mode A — Sovereign Pangolin EE + Komodo v2 Private Enclave

```bash
docker compose -f compose.yaml -f sidecar.yaml -f pangolin.yaml --env-file .env.example up -d
# Sovereign OCI enclave (`newt_default` outbound WireGuard tunnel):
docker compose -f compose.yaml -f compose.oci.yaml -f sidecar.yaml --env-file .env.example up -d
```
