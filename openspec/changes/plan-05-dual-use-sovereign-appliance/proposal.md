# Proposal: PLAN-05 — Commercial Dual-Use Spin-Out & Turnkey Sovereign Enclave Appliance ("HMGCC-Ready Sovereign Box")

- **Change ID:** `plan-05-dual-use-sovereign-appliance`
- **Flow:** `bonneagar-enclave` + `lakehouse-agents`
- **Created:** `2026-12-26`
- **Master Plan:** [`../../../docs/plans/PLAN-05-DUAL-USE-SOVEREIGN-ENCLAVE-APPLIANCE-AND-COMMERCIAL-SPINOUT.md`](../../../docs/plans/PLAN-05-DUAL-USE-SOVEREIGN-ENCLAVE-APPLIANCE-AND-COMMERCIAL-SPINOUT.md)
- **TRL Posture (UKRI / STFC):** `current_trl = 5` (18 Validated `GOLD_STANDARD` Bonneagar Stacks) → `TRL 7` (Customer Pilot Appliance) → `target_trl = 9` (ISO 27001 / CE+ Accredited Crown & Commercial Operations)

## Why

HMGCC Co-Creation explicitly encourages suppliers (`78b7c162` FAQ #2 & Viability rubric) to pursue **dual-use commercial exploitation** alongside UK Government deployment. Productizing our 18-stack `GOLD_STANDARD` sovereign infrastructure (`Komodo v2` + `Pangolin EE 1.28.3` + `Locket tmpfs` + self-hosted 4-tier Pulumi + pre-wired `Bailo`, `Gaffer`, `Stroom`, `CyberChef`, `Dagster`, `Lakehouse`, and UKIC `hmgcc-console`) into a signed, offline-installable **"HMGCC-Ready Sovereign Box"** creates a repeatable appliance serving UK Crown (`G-Cloud` / `DASA`), express air-freight (`3PL`), circular-economy smartphone authentication, and CNI hardware labs.

## What Changes

1. **Signed Offline Air-Gap Appliance Packager (`scripts/devops/package-airgap-bundle.sh`)**: Bundles OCI container images, quantized Apache-2.0 `Gemma 4` GGUF weights, royalty-free `LanceDB v2.2` golden datasets, `compose.airgap.yaml` (`internal: true`), and SHA-256 SBOM/Bailo manifests onto encrypted handover media.
2. **Self-Hosted 4-Tier Pulumi & 18-Stack Komodo/Pangolin Fleet Hardening**: Enforces non-root `65532:65532` / `1000:1000`, `cap_drop: [ALL]`, Locket `tmpfs` secret mounts, and zero vendor cloud dependency across all 18 Bonneagar stacks.
3. **Portfolio Control Panel & Automated Licence/TRL Release Gate**: Unifies SKU packaging (`SKU-E` 4GB Edge, `SKU-X` X-Ray Freight Lane, `SKU-S` Sovereign Rack) in `notebooks/00_hmgcc_control_panel.py` and `FiveFuturePlansView.tsx` gated by ADR-004 Option C dual-licence attestation.

## Capabilities

### New Capabilities

### Modified Capabilities
- `airgap-sovereign-enclave`: Adds deterministic SHA-256 signed offline air-gap bundle generation (`package-airgap-bundle.sh`) and zero-Pulumi-Cloud 4-tier state failover.
- `five-stage-lakehouse-pipeline`: Adds automated pre-release `@asset_check` release gating verifying TRL, OSINT allowlist, H3 zero-PII, and ADR-004 Option C `deliverable_to_hmgcc` compliance across appliance SKUs.

## Impact

- Governs `bonneagar/`, `scripts/devops/`, `orchestration/defs/5_agent_ops/`, `notebooks/00_hmgcc_control_panel.py`, and `web/apps/hmgcc-console/src/views/FiveFuturePlansView.tsx`.

## Dependencies

`Blocked by (soft): 2026-12-26-hmgcc-jan14-poc-and-bid-v1`
`Affected repos: hmgcc`
