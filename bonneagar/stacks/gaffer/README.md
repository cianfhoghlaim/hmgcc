# GCHQ Gaffer Hardware & Supply-Chain Property Graph (`bonneagar/stacks/gaffer/`)

GCHQ Gaffer (`Apache-2.0`) `/rest/v2/*` graph store persisting `Entity` and `Edge` elements for smartphone PCB component adjacency, OEM BOM lots, and covert implant taps.

Conforms to the 6-file [`GOLD_STANDARD`](../../GOLD_STANDARD.md) contract and reconciles via [`../../komodo/stacks.toml`](../../komodo/stacks.toml).

## Services

| Service | Pinned Image | Loopback / Internal Port |
|:--|:--|:--|
| `gaffer` | `ghcr.io/gchq/gaffer-rest:2.3.2` | `8082->8080` |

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
