// UKRI / STFC Technology Readiness Level (TRL 1-9) Assessment Schema for HMGCC Co-Creation

class UKRITRLAssessment {
  change_id string @description("OpenSpec change identifier or work-package slug")
  title string @description("Capability or proposal title")
  current_trl int @description("Current empirically evidenced UKRI/STFC TRL (1-9)")
  minimum_required_trl int @description("Mandatory HMGCC challenge TRL floor (5 for 78b7c162; 6 for 4b8684bb & a176bba9)")
  target_trl int @description("Target UKRI/STFC TRL at milestone completion (1-9)")
  exceeds_minimum_trl bool @description("True when target_trl > minimum_required_trl")
  gap_analysis string @description("Concrete engineering work required to advance from current_trl to target_trl")
  evidence string[] @description("Verifiable code, benchmark, container, or Bailo/Gaffer/Stroom artefacts supporting current_trl")
  recommendation string @description("Next engineering milestone or sponsor validation step")
  trl_definitions_inline string[] @description("Verbatim UKRI/STFC TRL 1-9 definitions")
  osint_ceiling_enforced bool @description("Always true per governance ceiling")
  analyst_review_required bool @description("Always true for conservative TRL sign-off")
}

function ExtractUKRITRLAssessment(
  artifact_bundle_text: string,
  change_id: string
) -> UKRITRLAssessment {
  client Primary
  prompt #"
    {{ _.role("user") }}
    Evaluate the provided OpenSpec change and PoC evidence for `{{ change_id }}` against the 9 verbatim UKRI / STFC Technology Readiness Level definitions:
    - TRL 1: basic principles observed and reported
    - TRL 2: technology concept or application formulated
    - TRL 3: analytical and experimental critical function or characteristic proof-of-concept
    - TRL 4: technology basic validation in a laboratory environment
    - TRL 5: technology basic validation in a relevant environment
    - TRL 6: technology model or prototype demonstration in a relevant environment
    - TRL 7: technology prototype demonstration in an operational environment
    - TRL 8: actual technology completed and qualified through test and demonstration
    - TRL 9: actual technology qualified through successful mission operations.

    Rules:
    - Apply conservative engineering posture: never inflate `current_trl` without concrete test/benchmark evidence in `artifact_bundle_text`.
    - Enforce `osint_ceiling_enforced = true` and `analyst_review_required = true`.

    {{ ctx.output_format }}

    ARTEFACT BUNDLE ({{ change_id }}):
    {{ artifact_bundle_text }}
  "#
}
