# HMGCC Co-Creation Condensed PoC Workbench (`bonneagar/stacks/hmgcc-poc/`)

Packages the offline Physics-Guided Beer-Lambert X-Ray Anomaly Verifier & UKIC `ic-ui-kit` Marimo Analyst Workbench (`:2718`), local Tier-3 quantized Gemma 4 / Unsloth (`:8888`), and the Bailo v2 / Gaffer / Stroom `OFFICIAL` telemetry spooler (`:8090`).

Conforms to the 6-file [`GOLD_STANDARD`](../../GOLD_STANDARD.md) contract and reconciles via [`../../komodo/stacks.toml`](../../komodo/stacks.toml).

## Services

| Service | Pinned Image | Loopback / Internal Port |
|:--|:--|:--|
| `hmgcc-poc-workbench` | `ghcr.io/hmgcc-platform/hmgcc-poc-workbench:0.2.0` | `2728->2718` |
| `hmgcc-gemma-unsloth` | `ghcr.io/unslothai/unsloth-studio:2026.12.0` | `18888->8888` |
| `hmgcc-telemetry-sink` | `ghcr.io/hmgcc-platform/hmgcc-oss-telemetry-sink:0.2.0` | `18090->8090` |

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
