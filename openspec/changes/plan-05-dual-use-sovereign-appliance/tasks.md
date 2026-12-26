# Tasks: plan-05-dual-use-sovereign-appliance

## 1. Signed Air-Gap Appliance Bundle & 4-Tier Self-Hosted IaC

- [ ] 1.1 Harden `scripts/devops/package-airgap-bundle.sh` and `scripts/devops/pulumi-backend.sh` to emit SHA-256-verified offline appliance archives (`compose.airgap.yaml`, OCI images, GGUF weights, SBOM, Bailo/NCSC ATO pack).
- [ ] 1.2 Complete Cyber Essentials Plus and ISO 27001 control mapping across all 18 `bonneagar/stacks/` definitions.

## 2. Multi-SKU Release Gate & Dual-Use Commercial Rollout (`TRL 7 → TRL 9`)

- [ ] 2.1 Wire Dagster Stage-5 release `@asset_check`s enforcing `deliverable_to_hmgcc == True`, `osint_allowlist.yaml`, H3 zero-PII, and NCSC `complianceScore == 1.0` prior to SKU bundle signing.
- [ ] 2.2 Execute pilot deployments across commercial air-freight/returns authentication (`SKU-X`) and UK Crown G-Cloud / DASA listings (`SKU-S`).
