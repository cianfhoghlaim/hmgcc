# Spec Delta

## ADDED Requirements

### Requirement: Signed Reproducible Air-Gap Bundle Generation and Zero-SaaS Four-Tier Pulumi Failover

The platform SHALL provide an offline bundle packager (`package-airgap-bundle.sh`) producing a SHA-256-attested air-gap release archive containing `compose.airgap.yaml` (`internal: true`), container manifests, SBOM, and NCSC/Bailo compliance attestations, and SHALL manage sovereign infrastructure state strictly across self-hosted backends (`file://`, Garage S3, encrypted `rclone`, or local PostgreSQL) with zero Pulumi Cloud dependency.

#### Scenario: Air-gap packager and self-hosted Pulumi backend validate without external cloud credentials

- **WHEN** `package-airgap-bundle.sh` and `pulumi-backend.sh` run in a disconnected environment without `PULUMI_ACCESS_TOKEN` or public cloud API keys
- **THEN** the state resolver SHALL select the self-hosted `file://` or Garage S3 backend cleanly without contacting `api.pulumi.com`
- **AND** the generated offline bundle manifest SHALL verify `internal: true` network isolation, non-root container UIDs, and valid SHA-256 checksums
