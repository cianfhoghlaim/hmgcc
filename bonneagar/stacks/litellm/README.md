# LiteLLM Sovereign 3-Tier Model Router (`bonneagar/stacks/litellm/`)

Unified LLM gateway (`v1.109.1`, `:4000`) enforcing the 3-tier routing policy (Gemini 4 Carbon/Neon/Hydrogen -> Vertex AI -> Tier-3 local Unsloth Gemma 4 `:8888`).

Conforms to the 6-file [`GOLD_STANDARD`](../../GOLD_STANDARD.md) contract and reconciles via [`../../komodo/stacks.toml`](../../komodo/stacks.toml).

## Services

| Service | Pinned Image | Loopback / Internal Port |
|:--|:--|:--|
| `litellm` | `ghcr.io/berriai/litellm-database:v1.109.1` | `4000->4000` |
| `litellm-redis` | `redis:7.2.6-alpine` | `internal->n/a` |

## Deployment

### Mode A — Sovereign Pangolin EE + Komodo v2 Private Enclave

```bash
docker compose -f compose.yaml -f sidecar.yaml -f pangolin.yaml --env-file .env.example up -d
# Sovereign OCI enclave (`newt_default` outbound WireGuard tunnel):
docker compose -f compose.yaml -f compose.oci.yaml -f sidecar.yaml --env-file .env.example up -d
```
