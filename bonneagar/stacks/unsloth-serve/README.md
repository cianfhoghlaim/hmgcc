# Unsloth Studio Local Gemma 4 GGUF Inference Server (`bonneagar/stacks/unsloth-serve/`)

Tier-3 zero-egress OpenAI-compatible (`/v1/*`) inference server hosting Unsloth Dynamic 2.0 quantized Gemma 4 (`26B-A4B-it` & `E4B-it` `UD-Q4_K_XL`) on `:8888`.

Conforms to the 6-file [`GOLD_STANDARD`](../../GOLD_STANDARD.md) contract and reconciles via [`../../komodo/stacks.toml`](../../komodo/stacks.toml).

## Services

| Service | Pinned Image | Loopback / Internal Port |
|:--|:--|:--|
| `unsloth-serve` | `ghcr.io/unslothai/unsloth-studio:2026.12.0` | `8888->8888` |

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
