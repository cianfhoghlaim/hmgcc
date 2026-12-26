# `bonneagar/komodo/` — Declarative Komodo v2 Outbound PKI GitOps

Houses the declarative Komodo v2.1+ ResourceSync TOML catalog ([`stacks.toml`](stacks.toml)) reconciling all 18 `GOLD_STANDARD` Docker Compose stacks in [`../stacks/`](../README.md).

## Security & Operational Model

- **Outbound PKI Periphery (`v2.1.2`)**: Edge Periphery nodes generate local OpenSSL v3 keypairs with automatic transparent rotation and initiate outbound-only WebSocket connections to Komodo Core (`:9120` over Pangolin EE WireGuard ZTNA).
- **Zero Static Passkeys / Zero Inbound Ports**: Eliminates inbound SSH/TCP management ports on edge and sponsor enclave hosts.
- **Native Environment File Sourcing**: Komodo v2.1+ parses and sources stack `.env.local` / `.env.example` contexts prior to stack convergence while secrets hydrate at runtime via Locket `tmpfs` (`sidecar.yaml`).
