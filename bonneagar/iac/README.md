# `bonneagar/iac/` — Sovereign TypeScript IaC & 4-Tier Self-Hosted Pulumi

Standalone TypeScript Infrastructure-as-Code orchestrator for the HMGCC Sovereign Enclave.

## Core Modules

- [`config.ts`](config.ts) — Environment & sovereign 4-tier Pulumi backend resolver (`PULUMI_ACCESS_TOKEN` / Pulumi Cloud is explicitly rejected).
- [`clients/komodo-client.ts`](clients/komodo-client.ts) — Typed Komodo v2.1+ Outbound PKI Core API client (`:9120`).
- [`clients/pangolin-client.ts`](clients/pangolin-client.ts) — Typed Fossorial Pangolin EE `1.28.3` Integrations API (`/v1/org/<org>/blueprint`) client.
- [`clients/infisical-client.ts`](clients/infisical-client.ts) — Typed Infisical `v0.167.8` Universal Auth + `/api/v4/secrets` camelCase client.
- [`pulumi/README.md`](pulumi/README.md) — Self-hosted Pulumi stacks (`oci` sovereign WireGuard enclave and `onprem` disconnected HMGCC sponsor appliance).
- [`cli.ts`](cli.ts) — CLI entrypoint (`bun run bonneagar/iac/cli.ts <health|plan|gitops:verify|pulumi:status>`).
