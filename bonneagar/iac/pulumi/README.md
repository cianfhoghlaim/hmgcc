# `bonneagar/iac/pulumi/` — 4-Tier Self-Hosted Pulumi Topology

Self-hosted Pulumi stacks for the HMGCC Sovereign Enclave. **Pulumi Cloud (`PULUMI_ACCESS_TOKEN`) is strictly prohibited.**

## 4-Tier State Backend Architecture

1. **Tier 1 (`file://`)**: Default offline/air-gapped state directory outside Git (`../stedding/hmgcc_pulumi_state`), encrypted via `PULUMI_CONFIG_PASSPHRASE` (hydrated from Infisical).
2. **Tier 2 (`s3://pulumi-state`)**: Self-hosted Garage S3 (`dxflrs/garage:v2.4.1` on `:3900`) for multi-host locking across control and workload enclaves.
3. **Tier 3 (Plane 3 `rclone`)**: Encrypted off-host DR archive mirror (`archive-crypt:hmgcc-pulumi-state`).
4. **Tier 4 (`pulumi_state_catalog`)**: PostgreSQL 16 metadata audit catalog in the `lakehouse` stack.

## Stacks

- [`oci/Pulumi.yaml`](oci/Pulumi.yaml) — Sovereign WireGuard ZTNA control & workload enclave (`Pangolin EE 1.28.3` + `Komodo v2.1.2` + `Infisical v0.167.8`, zero inbound application ports).
- [`onprem/Pulumi.yaml`](onprem/Pulumi.yaml) — Disconnected wired-only HMGCC / Cranfield on-premises evaluation appliance (`internal: true` air-gap network topology).
