// HMGCC Co-Creation Counterfeit Phone Finder & X-Ray Hardware Forensics BAML Schema (78b7c162)

enum ImplantThreatCategory {
  RF_MINIATURE_BLE_WIFI @description("Covert miniature 2.4 GHz BLE/Wi-Fi transceiver die and parasitic power/UART trace tap")
  OPTICAL_LED_LASER @description("Covert miniature IR LED or VCSEL laser optical exfiltration emitter near chassis seam or aperture")
  COUNTERFEIT_BMS_OR_SECURITY_SILICON @description("Counterfeit or shifted battery BMS protection IC, ODM board swap, or downgraded Titan M2 / Knox Vault / Secure Enclave silicon")
  REWORKED_BGA_INTERPOSER @description("Reworked BGA solder ball grid or covert interposer shim thickness and Z-effective anomaly")
}

enum XRayLicenseTier {
  GENERATED_ROYALTY_FREE @description("Physics-guided synthetic X-ray scans generated from permissive CAD/ECAD geometries; deliverable to HMGCC")
  PERMISSIVE_ROYALTY_FREE @description("Permissive CC0 / CC-BY / BSD-3-Clause open ECAD geometries and physics engines; deliverable to HMGCC")
  BENCHMARK_ONLY @description("Academic CC BY-NC / research-only X-ray datasets retained strictly for internal evaluation; non-deliverable")
  PROPRIETARY_SHOWCASE @description("Proprietary public CT teardowns used only for visual reference; non-deliverable")
}

enum InspectionDisposition {
  GENUINE_PASS @description("Internal topology and Z-effective profile match declared make/model golden ECAD baseline within tolerance")
  SUSPICIOUS_COUNTERFEIT @description("Macro-topological layout or battery/BMS/security silicon deviates from genuine baseline")
  COVERT_IMPLANT_DETECTED @description("High-confidence uncharacteristic RF, optical, or BGA interposer implant detected")
  MODEL_MISMATCH_COUNTERFEIT @description("Recognised internal handset topology contradicts declared customs manifest make and model")
}

class ForensicsBoundingBox2D {
  x_min int @description("Left pixel coordinate (inclusive)")
  y_min int @description("Top pixel coordinate (inclusive)")
  x_max int @description("Right pixel coordinate (exclusive)")
  y_max int @description("Bottom pixel coordinate (exclusive)")
}

class DicosScannerEnvelope {
  sop_class_uid string @description("NEMA IIC 1 v02A DICOS SOP Class UID")
  modality string @description("Imaging modality code, typically DX or CT")
  dicos_version string @description("NEMA DICOS specification tag")
  scanner_vendor string @description("Scanner or simulator hardware identifier")
  scan_id string @description("Unique freight scan identifier")
  kvp_low float @description("Low-energy tube potential in kVp")
  kvp_high float @description("High-energy tube potential in kVp")
  rows int @description("Image height in pixels")
  columns int @description("Image width in pixels")
  bits_allocated int @description("Bit depth per pixel (16 for lossless DICOS)")
  deliverable_to_hmgcc bool @description("True when royalty-free deliverable to HMGCC/Cranfield")
}

class HardwareComponentNode {
  component_id string @description("Stable component identifier within the handset ECAD topology graph")
  component_type string @description("Macro-component class: pcb_substrate, soc_bga, security_silicon, rf_shield_can, li_ion_pouch_cell, battery_bms_ic, camera_module, rf_coax_feed, or covert_implant")
  label string @description("Human-readable component description")
  bbox ForensicsBoundingBox2D @description("2D radiograph bounding box in registered board coordinates")
  z_effective float @description("Effective atomic number Z_eff estimated from dual-energy X-ray attenuation")
  thickness_mm float @description("Nominal or measured z-axis material thickness in millimetres")
  density_g_cm3 float @description("Nominal bulk density in g/cm^3")
  connected_to string[] @description("Adjacent component_id edges in the macro-topological ECAD graph")
  is_security_critical bool @description("True for platform security silicon, primary SoC BGA, and battery BMS protection IC")
  expected_in_golden bool @description("True if present in genuine OEM reference baseline; false for foreign implants")
}

class CovertImplantFinding {
  finding_id string @description("Unique finding identifier within an inspection verdict")
  category ImplantThreatCategory @description("Classified hardware anomaly or covert implant family")
  severity string @description("Operational severity band: CRITICAL, HIGH, MEDIUM, or LOW")
  confidence float @description("Calibrated detection confidence in [0.0, 1.0]")
  bbox ForensicsBoundingBox2D @description("Attributed pixel bounding box in the registered X-ray frame")
  mean_residual_attenuation float @description("Mean optical density residual delta(-ln(I/I0)) relative to golden baseline")
  peak_z_effective_delta float @description("Peak effective atomic number deviation delta(Z_eff) within the anomaly mask")
  affected_components string[] @description("Golden component IDs overlapped, tapped, or displaced by this anomaly")
  anomalous_graph_edges string[] @description("Unexpected or missing adjacency edges formatted as source_id->target_id")
  rationale string @description("Concise physical and topological explanation for customs or forensic operators")
}

class DatasetProvenanceAttestation {
  dataset_id string @description("Canonical dataset or synthetic cohort identifier")
  asset_class_id string @description("Ontology asset class key from counterfeit_phone_dataset_licensing")
  license_tier XRayLicenseTier @description("IP licensing tier governing training vs benchmark usage")
  deliverable_to_hmgcc bool @description("True ONLY when royalty-free internal-use handover to HMGCC/Cranfield is legally permitted")
  royalty_free_authority_grant bool @description("True when solution provider grants the Authority a non-exclusive royalty-free licence")
  source_description string @description("Provenance summary of underlying CAD/ECAD geometries, FCC internal photos, or physics simulator")
  cranfield_ip_clause_compliant bool @description("True when dataset satisfies HMGCC Co-Creation / Cranfield IP separation rules")
  rejection_reason string? @description("Mandatory explanation whenever deliverable_to_hmgcc is false")
}

class XRayInspectionVerdict {
  scan_id string @description("Unique X-ray freight scan identifier")
  declared_make_model string @description("Declared mobile phone make and model from freight/customs manifest")
  predicted_make_model string @description("AI-recognised mobile phone make and model from macro-topological X-ray signature")
  predicted_manufacturer string @description("Predicted OEM manufacturer name")
  make_model_confidence float @description("Calibrated confidence in [0.0, 1.0] for make/model identification")
  make_model_match bool @description("True when predicted_make_model matches declared_make_model")
  is_anomalous bool @description("True if counterfeit mismatch, modified component, or covert implant is detected")
  disposition InspectionDisposition @description("Recommended screening disposition for customs or security operator")
  overall_confidence float @description("Calibrated overall verdict confidence in [0.0, 1.0]")
  anomaly_score float @description("Normalized macro-topological + Z-effective anomaly score in [0.0, 1.0]")
  topological_graph_edit_distance int @description("Node and edge edit distance between observed component graph and golden ECAD baseline")
  findings CovertImplantFinding[] @description("Attributed anomaly findings with bounding boxes and physical rationales")
  visual_explanation_summary string @description("Operator-facing summary of the heatmap and component overlay highlights")
  provenance DatasetProvenanceAttestation @description("Dataset IP provenance and HMGCC handover eligibility attestation")
  clearance_scope string @description("Active RBAC ClearanceScope: public, internal, or restricted")
  inference_backend string @description("Serving runtime identifier")
  osint_ceiling_enforced bool @description("Always true per governance ceiling")
  licence_posture string @description("Applicable licence posture string")
  analyst_review_required bool @description("True whenever physical package opening or secondary CT inspection is recommended")
}

class TwelveWeekSprintMilestone {
  sprint_number int @description("4-week Agile sprint index (1, 2, or 3)")
  weeks_label string @description("Week span, e.g. Weeks 1-4, Weeks 5-8, Weeks 9-12")
  poc_module_origin string @description("Condensed PoC module that seeds this work package")
  target_trl int @description("UKRI/STFC TRL achieved at sprint gate (1-9, reaching >= 5 by Week 12)")
  deliverables string[] @description("Concrete software, dataset, and Bailo/Gaffer/Stroom artefacts delivered at sprint close")
  acceptance_metric string @description("Quantitative acceptance gate verified at sprint review")
}

class TwelveWeekReadinessScorecard {
  challenge_title string @description("Official HMGCC Co-Creation challenge title: Counterfeit phone finder")
  stage1_deadline string @description("Stage 1 closing date (2027-01-14)")
  stage2_deadline string @description("Stage 2 closing date (2027-02-04)")
  budget_cap_gbp int @description("Maximum competition budget excluding VAT (60000)")
  current_poc_trl int @description("Current UKRI/STFC TRL demonstrated by the Condensed PoC (TRL 4)")
  target_12week_trl int @description("Target TRL at Week 12 completion (TRL 6, exceeding TRL 5 floor)")
  supported_phone_models_count int @description("Number of distinct phone models supported (>= 12 desirable)")
  supported_manufacturers_count int @description("Number of distinct manufacturers supported (>= 4 desirable)")
  supported_image_formats string[] @description("Verified image formats including DCS, HIF, JPEG, TIFF, BMP, and PNG")
  validation_classification_accuracy float @description("Empirical make/model classification accuracy (> 0.80 desirable)")
  implant_detection_f1 float @description("Empirical F1 score across counterfeit and covert implant mutations")
  mean_scan_latency_ms float @description("Mean offline verification latency per X-ray scan in milliseconds")
  airgap_zero_cloud_egress_verified bool @description("True when ClearanceScope INTERNAL/RESTRICTED blocks all public cloud endpoints fail-closed")
  royalty_free_dataset_handover_verified bool @description("True when 100% of deliverable training scans carry royalty-free provenance")
  zero_redevelopment_model_onboarding bool @description("True when new phone models register dynamically from parametric ECAD specs")
  sprint_milestones TwelveWeekSprintMilestone[] @description("3 x 4-week Agile sprint conversion plan")
  osint_ceiling_enforced bool @description("Always true per governance ceiling")
  licence_posture string @description("ADR-004 Option C royalty-free deliverable dataset + non-exclusive Authority licence")
  analyst_review_required bool @description("Always true for procurement sign-off")
}

function ExtractXRayInspectionVerdict(
  scan_telemetry_text: string,
  declared_make_model: string
) -> XRayInspectionVerdict {
  client Primary
  prompt #"
    {{ _.role("user") }}
    You are an air-gapped hardware forensics and non-destructive X-ray inspection analyst for the HMGCC Co-Creation Counterfeit Phone Finder prototype.

    Given the macro-topological X-ray verification telemetry and declared customs manifest make/model (`{{ declared_make_model }}`), emit a typed `XRayInspectionVerdict`.

    Rules:
    - Focus on macro-topological verification of batteries, PCBs, shield cans, security silicon, camera modules, antennas, and BGA solder grids.
    - Flag `MODEL_MISMATCH_COUNTERFEIT` whenever `predicted_make_model` differs from `declared_make_model`.
    - Enforce `osint_ceiling_enforced = true`.

    {{ ctx.output_format }}

    DECLARED MANIFEST MODEL: {{ declared_make_model }}
    X-RAY VERIFICATION TELEMETRY:
    {{ scan_telemetry_text }}
  "#
}

function AssessDatasetProvenance(
  dataset_manifest_text: string
) -> DatasetProvenanceAttestation {
  client Primary
  prompt #"
    {{ _.role("user") }}
    Evaluate the IP licensing and Cranfield University / HMGCC Co-Creation handover eligibility of the described X-ray or ECAD dataset.

    Rules:
    - Mark `deliverable_to_hmgcc = false` for ANY Non-Commercial (CC BY-NC, CC BY-NC-SA), Research-Only, or proprietary showcase dataset.
    - Mark `deliverable_to_hmgcc = true` ONLY for `GENERATED_ROYALTY_FREE` or `PERMISSIVE_ROYALTY_FREE` sources.

    {{ ctx.output_format }}

    DATASET MANIFEST:
    {{ dataset_manifest_text }}
  "#
}

function AssessTwelveWeekReadiness(
  poc_benchmark_summary: string
) -> TwelveWeekReadinessScorecard {
  client Primary
  prompt #"
    {{ _.role("user") }}
    Synthesize a 12-Week Conversion Readiness Scorecard for the HMGCC Co-Creation Counterfeit Phone Finder challenge (£60,000 ex-VAT cap, Stage 1 due 2027-01-14, Stage 2 due 2027-02-04, TRL 5 floor -> TRL 6 target).

    {{ ctx.output_format }}

    CONDENSED POC BENCHMARK SUMMARY:
    {{ poc_benchmark_summary }}
  "#
}
