# airgap-sovereign-enclave Capability

## Purpose

Governs the 18-stack 6-file `GOLD_STANDARD` Bonneagar infrastructure fleet, self-hosted 4-tier Pulumi IaC backend, Komodo v2 + Pangolin EE 1.28.3 + Locket `tmpfs` secret plane, kernel-isolated `compose.airgap.yaml` offline topology, and fail-closed `ClearanceScope` zero-cloud-egress runtime guards.

## Requirements

### Requirement: Fail-Closed Runtime Cloud Egress Prevention Under Air-Gapped Clearance Scopes

The system SHALL block all non-loopback external cloud HTTP/HTTPS inference or telemetry endpoints under `ClearanceScope.INTERNAL` and `ClearanceScope.RESTRICTED` before opening any network socket, routing local inference exclusively to loopback open-weights services or deterministic offline fallbacks.

#### Scenario: External cloud endpoint raises ClearanceViolationError in INTERNAL and RESTRICTED modes

- **WHEN** any inference client or tool adapter is invoked with a public cloud URL while `ClearanceScope` is `INTERNAL` or `RESTRICTED`
- **THEN** `enforce_clearance_scope` SHALL raise `ClearanceViolationError` immediately with zero outbound packets transmitted
- **AND** local loopback inference (`127.0.0.1:8888/v1`) SHALL fall back deterministically if the local model server is unreachable

### Requirement: Six-File GOLD_STANDARD Stack Hygiene and Kernel-Isolated Air-Gap Compose Overlay

Every stack under `bonneagar/stacks/` SHALL include `compose.yaml`, `sidecar.yaml`, `secrets.env`, `pangolin.yaml`, `blueprint.yaml`, and `.env.example` with flat variable placeholders and Locket `tmpfs` secrets, and air-gapped application stacks SHALL ship a `compose.airgap.yaml` overlay enforcing `internal: true` Docker networks.

#### Scenario: All 18 Bonneagar stacks pass stack-doctor and blueprint preflight checks

- **WHEN** `stack-doctor.sh`, `hmgcc-stack-lint.ts`, `remediate-sidecars.py --check`, and `preflight-blueprint.py` execute across `bonneagar/stacks/`
- **THEN** all 18 stacks SHALL report zero nested `${A:-${B}}` placeholders, zero plaintext `.env` secrets, and zero lint errors
- **AND** `compose.airgap.yaml` overlays SHALL bind all containers to an `internal: true` network with non-root user execution and `cap_drop: [ALL]`
