// UKIC / GCHQ / HMGCC Open-Source Governance Schemas (Bailo v2, Gaffer, Stroom, CyberChef, NCSC DSG)

class BailoModelCardRecord {
  model_id string @description("Canonical model card identifier in GCHQ Bailo v2")
  schema_id string @description("Bailo v2 schema identifier, e.g. hmgcc-bailo-model-card-v2")
  display_name string @description("Human-readable model or pipeline name")
  current_trl int @description("Current UKRI/STFC TRL (1-9)")
  target_trl int @description("Target UKRI/STFC TRL (1-9)")
  deliverable_to_hmgcc bool @description("True when royalty-free Authority handover is permitted")
  spdx_license string @description("SPDX licence tag, e.g. Apache-2.0")
  deployment_mode string @description("Deployment posture, e.g. airgapped_on_premises_zero_cloud_egress")
  supported_formats string[] @description("Supported scanner formats: DCS, HIF, JPEG, TIFF, BMP, PNG")
  validation_accuracy float @description("Empirical validation classification accuracy in [0.0, 1.0]")
  anomaly_f1 float @description("Empirical anomaly detection F1 score in [0.0, 1.0]")
}

class GafferElementSummary {
  graph_id string @description("GCHQ Gaffer graph identifier")
  entity_count int @description("Number of uk.gov.gchq.gaffer.data.element.Entity elements")
  edge_count int @description("Number of uk.gov.gchq.gaffer.data.element.Edge elements")
  anomalous_edge_groups string[] @description("Detected covert implant or supply-chain anomaly edge groups")
}

class StroomOfficialAuditRecord {
  event_id string @description("Unique Stroom event-logging identifier")
  event_time string @description("ISO-8601 UTC timestamp")
  classification string @description("Protective marking, typically OFFICIAL")
  event_type_id string @description("Audit action type, e.g. XRayHardwareInspection or CyberChefPayloadDecode")
  system_name string @description("Originating air-gapped enclave service name")
  outcome_success bool @description("True when operation completed within policy")
  hitl_confirmed bool @description("True when human-in-the-loop operator approval was recorded")
}

class NcscAirgapComplianceRecord {
  workstation_id string @description("Evaluated air-gapped host or enclave stack ID")
  status string @description("Compliance verdict: compliant or non_compliant")
  compliance_score float @description("Normalized control pass ratio in [0.0, 1.0]")
  wifi_and_bluetooth_disabled bool @description("True when all wireless radios are physically/OS disabled")
  wired_peripherals_only bool @description("True when all microphones, scanners, and consoles use wired links")
  public_cloud_egress_blocked bool @description("True when internal Docker/firewall rules block all external internet egress")
  full_disk_encryption_enabled bool @description("True when LUKS2 / BitLocker encryption is active")
  stroom_audit_forwarding_active bool @description("True when OFFICIAL audit logs spool to local Stroom")
}

function ExtractBailoGovernanceRecord(
  bailo_manifest_json: string
) -> BailoModelCardRecord {
  client Primary
  prompt #"
    {{ _.role("user") }}
    Extract a validated `BailoModelCardRecord` from the GCHQ Bailo v2 model/compliance manifest JSON.

    {{ ctx.output_format }}

    BAILO MANIFEST JSON:
    {{ bailo_manifest_json }}
  "#
}

function ExtractStroomAuditSummary(
  stroom_event_text: string
) -> StroomOfficialAuditRecord {
  client PrimaryFast
  prompt #"
    {{ _.role("user") }}
    Extract the structured `StroomOfficialAuditRecord` from the GCHQ Stroom `event-logging` payload.

    {{ ctx.output_format }}

    STROOM EVENT PAYLOAD:
    {{ stroom_event_text }}
  "#
}
