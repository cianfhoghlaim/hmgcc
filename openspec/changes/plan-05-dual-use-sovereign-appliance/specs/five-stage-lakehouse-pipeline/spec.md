# Spec Delta

## ADDED Requirements

### Requirement: Pre-Release Appliance SKU Governance Gate Across IP, OSINT, Privacy, and TRL Invariants

Before signing any `SKU-E`, `SKU-X`, or `SKU-S` appliance release in `orchestration/defs/5_agent_ops/`, Dagster `@asset_check`s SHALL verify in a single atomic gate that all bundled datasets satisfy `deliverable_to_hmgcc == True`, all OSINT URLs pass `osint_allowlist.yaml`, all spatial tables enforce `H3_HEXAGON` zero-PII scope, and Bailo/Stroom/NCSC compliance checks pass with zero errors.

#### Scenario: Release gate blocks bundle signing when any non-deliverable dataset or PII field is injected

- **WHEN** the Stage-5 appliance release `@asset_check` suite runs against candidate dataset, OSINT, spatial, and OSS compliance assets
- **THEN** any `BENCHMARK_ONLY` dataset, unallowlisted URL, or non-H3 PII column SHALL fail the release check fail-closed and halt bundle signing
- **AND** a clean candidate cohort SHALL emit a signed Bailo v2 compliance digest and Stroom `OFFICIAL` release-audit record
