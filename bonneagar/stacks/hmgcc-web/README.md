# HMGCC UKIC Analyst Console & AG-UI Hono API (`bonneagar/stacks/hmgcc-web/`)

Production UKIC `ic-ui-kit` Vite/React Analyst Console (`:3000`) with `UK OFFICIAL` protective marking banners paired with the Hono + oRPC + AG-UI 1.0 SSE API (`:8787`).

Conforms to the 6-file [`GOLD_STANDARD`](../../GOLD_STANDARD.md) contract and reconciles via [`../../komodo/stacks.toml`](../../komodo/stacks.toml).

## Services

| Service | Pinned Image | Loopback / Internal Port |
|:--|:--|:--|
| `hmgcc-console` | `ghcr.io/hmgcc-platform/hmgcc-console:0.2.0` | `3000->3000` |
| `hmgcc-hono-api` | `ghcr.io/hmgcc-platform/hmgcc-hono-api:0.2.0` | `8787->8787` |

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
