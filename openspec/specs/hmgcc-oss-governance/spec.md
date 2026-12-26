# hmgcc-oss-governance Capability

## Purpose

Defines the typed compliance, graph, audit, payload-inspection, workstation-security, and analyst-UI contracts integrating GCHQ Bailo, GCHQ Gaffer, GCHQ Stroom, GCHQ CyberChef, NCSC Device Security Guidance, and the UKIC `ic-ui-kit` design system.

## Requirements

### Requirement: Schema-Valid Bailo, Gaffer, Stroom, CyberChef, and NCSC Device Security Exports

The system SHALL generate schema-validated Bailo v2 Model and Data Cards, Gaffer `Entity` and `Edge` property-graph elements, Stroom `OFFICIAL` `event-logging` JSONL records, HITL-gated CyberChef offline inspection recipes, and NCSC Device Security air-gap compliance evaluations.

#### Scenario: Single-call OSS handover bundle passes all five schema validators

- **WHEN** `build_hmgcc_oss_handover_bundle` executes for a completed X-ray or hardware forensics run
- **THEN** `validate_bailo_card_v2`, `validate_gaffer_elements`, and `validate_stroom_audit_event` SHALL each return zero validation errors
- **AND** the CyberChef inspection output SHALL set `requires_hitl_confirmation = True` while the NCSC workstation audit verifies wired-only offline posture

### Requirement: UKIC Intelligence Community Design System Protective Marking and Accessibility

The system SHALL render accessible `UK OFFICIAL` protective marking banners, UKIC `ic-ui-kit` colour and typography tokens, and deterministic human-in-the-loop review views across both the production React console and reactive Marimo workbenches.

#### Scenario: Console and Marimo workbenches enforce OFFICIAL banner and DAG validity

- **WHEN** `web/apps/hmgcc-console` and `notebooks/00..02` are validated in CI
- **THEN** every analyst surface SHALL display the `UK OFFICIAL` classification header using `--ic-classification-official` design tokens
- **AND** `marimo check` SHALL exit `0` across all notebooks with zero duplicate cell definitions
