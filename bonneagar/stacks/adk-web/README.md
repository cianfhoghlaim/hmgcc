# Google DeepMind ADK Web Studio for HMGCC Specialist Fleet (`bonneagar/stacks/adk-web/`)

Interactive Google DeepMind ADK `v2.16.0` studio (`:8020`) for inspecting and testing the 6-agent HMGCC fleet (`root`, `xray_forensics`, `wargaming_audio`, `smart_assistant`, `oss_compliance`, `osint_defence`).

Conforms to the 6-file [`GOLD_STANDARD`](../../GOLD_STANDARD.md) contract and reconciles via [`../../komodo/stacks.toml`](../../komodo/stacks.toml).

## Services

| Service | Pinned Image | Loopback / Internal Port |
|:--|:--|:--|
| `adk-web` | `ghcr.io/hmgcc-platform/adk-web:v2.16.0` | `8020->8020` |

## Deployment

### Mode A — Sovereign Pangolin EE + Komodo v2 Private Enclave

```bash
docker compose -f compose.yaml -f sidecar.yaml -f pangolin.yaml --env-file .env.example up -d
# Sovereign OCI enclave (`newt_default` outbound WireGuard tunnel):
docker compose -f compose.yaml -f compose.oci.yaml -f sidecar.yaml --env-file .env.example up -d
```
