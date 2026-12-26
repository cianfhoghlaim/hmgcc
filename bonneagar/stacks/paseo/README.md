# Paseo Antigravity ACP Multi-Agent Worktree Orchestrator (`bonneagar/stacks/paseo/`)

Self-hosted Paseo (`v0.21.6`, `:6767`) driving Google Antigravity CLI (`agy acp`) with isolated Git worktrees for Mode-A developer agent fleets.

Conforms to the 6-file [`GOLD_STANDARD`](../../GOLD_STANDARD.md) contract and reconciles via [`../../komodo/stacks.toml`](../../komodo/stacks.toml).

## Services

| Service | Pinned Image | Loopback / Internal Port |
|:--|:--|:--|
| `paseo` | `ghcr.io/getpaseo/paseo:v0.21.6` | `6767->6767` |

## Deployment

### Mode A — Sovereign Pangolin EE + Komodo v2 Private Enclave

```bash
docker compose -f compose.yaml -f sidecar.yaml -f pangolin.yaml --env-file .env.example up -d
# Sovereign OCI enclave (`newt_default` outbound WireGuard tunnel):
docker compose -f compose.yaml -f compose.oci.yaml -f sidecar.yaml --env-file .env.example up -d
```
