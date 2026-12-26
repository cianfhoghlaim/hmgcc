# Design: PLAN-05 Turnkey "HMGCC-Ready Sovereign Box" & Commercial Dual-Use Spin-Out

## Context

Unifies all 18 `GOLD_STANDARD` Bonneagar stacks and the 5-stage Dagster lakehouse (`docs/plans/PLAN-05-DUAL-USE-SOVEREIGN-ENCLAVE-APPLIANCE-AND-COMMERCIAL-SPINOUT.md`) into three commercial and UK Crown appliance SKUs (`SKU-E`, `SKU-X`, `SKU-S`).

## Goals / Non-Goals

**Goals:**
- Produce reproducible, cryptographically signed air-gap installation bundles (`package-airgap-bundle.sh`) deployable onto bare-metal Ubuntu 24.04 / Windows 11 / vSphere hosts with zero internet connectivity.
- Maintain strict ADR-004 Option C legal separation: perpetual royalty-free UK Crown rights on Co-Creation-funded `Apache-2.0` modules and `deliverable_to_hmgcc=True` datasets alongside recurring commercial dual-use subscriptions (`£18k/lane/yr`, `£65k/enclave/yr`).

**Non-Goals:**
- Vendor-hosted SaaS multi-tenancy where customer radiographs, schematics, or wargame audio traverse third-party cloud infrastructure.

## Decisions

- **4-Tier Self-Hosted Pulumi State (`file://` → Garage S3 → `rclone` crypt → Postgres)**: Eliminates Pulumi Cloud SaaS lock-in for sovereign deployments.
- **Pre-Integrated UKIC/GCHQ ATO Pack**: Shipping Bailo v2, Gaffer v2.3.2, Stroom `OFFICIAL` `event-logging`, CyberChef HITL, and NCSC Device Security reports pre-wired compresses public-sector accreditation timelines.

## Risks / Trade-offs

- **Hardware GPU Generation Diversity Across Customer Sites**: Mitigated via multi-quantization Unsloth GGUF/ONNX profiles (`4–8 GB` Edge vs `16–48 GB` Rack) selected deterministically by hardware preflight detection.
