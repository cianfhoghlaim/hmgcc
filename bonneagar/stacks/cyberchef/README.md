# GCHQ CyberChef Offline Payload Inspection Workstation (`bonneagar/stacks/cyberchef/`)

GCHQ CyberChef (`Apache-2.0`) static offline recipe workstation (`10.19.4`) for deterministic TLV, VESA EDID, USB descriptor, base64/hex, and Shannon entropy inspection.

Conforms to the 6-file [`GOLD_STANDARD`](../../GOLD_STANDARD.md) contract and reconciles via [`../../komodo/stacks.toml`](../../komodo/stacks.toml).

## Services

| Service | Pinned Image | Loopback / Internal Port |
|:--|:--|:--|
| `cyberchef` | `ghcr.io/gchq/cyberchef:10.19.4` | `8440->8080` |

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
