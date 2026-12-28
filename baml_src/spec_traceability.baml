// HMGCC Co-Creation Structured Specification-to-Pipeline Traceability Schema
// Maps verbatim clauses from official HMGCC PDFs (78b7c162, 4b8684bb, 2df27754, a176bba9)
// directly to verified standalone /Users/cianmacandeisigh/dev/hmgcc pipeline layers & symbols.

enum ClauseCategory {
  MANDATORY_DELIVERABLE @description("Mandatory Week-12 contract deliverable (M1-M3)")
  ESSENTIAL_REQUIREMENT @description("Mandatory Essential technical requirement (E1-E6)")
  DESIRABLE_REQUIREMENT @description("High-scoring Desirable differentiator (D1-D3)")
  HARD_CONSTRAINT @description("Non-negotiable deployment or air-gap constraint (C1)")
  EXPLICIT_EXCLUSION @description("Explicitly 'Not required' scope boundary (X1-X4)")
  COMMERCIAL_IP_SECURITY @description("Cranfield contracting, royalty-free IP, OFFICIAL/BPSS, NS&I, or sanctions rule")
  TRL_MATURITY_GATE @description("UKRI/STFC Technology Readiness Level floor or stretch target")
  RUBRIC_CRITERION @description("Stage 1 or Stage 2 evaluation rubric scoring clause")
  CROSS_CHALLENGE_QA_INVARIANT @description("Architecture-shaping mandate from sibling HMGCC challenges / 114 Q&As")
}

enum ImplementationStatus {
  IMPLEMENTED_AND_VERIFIED @description("Verified end-to-end in standalone /dev/hmgcc code & automated tests")
  PARTIAL_POC_SCALES_IN_12W @description("Working Day-0 TRL 4 PoC foundation; full real-world scale delivered in Weeks 1-12")
  OUT_OF_SCOPE_INTENTIONALLY_EXCLUDED @description("Deliberately avoided per official HMGCC 'Not required' exclusion")
  DEFERRED_TO_PHASE_2 @description("Planned post-Phase-1 under PLAN-01..PLAN-05")
}

enum PipelineLayer {
  DATA_INGESTION_DLT @description("dlt_sources/ pipelines and osint_allowlist.yaml")
  PHYSICS_AND_CODECS @description("meaisinfhoghlaim/hmgcc_poc/ Beer-Lambert synth and 6-format codecs")
  TYPED_EXTRACTION_BAML @description("baml_src/*.baml schemas and generated clients")
  INDEXING_COCOINDEX_LANCEDB @description("cocoindex_flows/ and persisted LanceDB vector + FTS tables")
  ORCHESTRATION_DAGSTER @description("orchestration/ 5-stage Dagster assets, checks, and sensors")
  VERIFICATION_AND_EVAL @description("topological_verifier.py, run_holdout_evaluation.py, and pytest suites")
  AGENTS_AND_OSS_ADAPTERS @description("agents/ security, specialist fleet, and Bailo/Gaffer/Stroom/CyberChef")
  WEB_AND_MARIMO_UX @description("web/ UKIC console, Hono AG-UI SSE API, and notebooks/00..02")
  INFRA_BONNEAGAR_AIRGAP @description("bonneagar/ 18 GOLD_STANDARD stacks and compose.airgap.yaml overlays")
  COMMERCIAL_AND_GOVERNANCE @description("LICENSE.md, docs/bid/, openspec/, and TRL/IP enforcement")
}

class PipelineDesignLink {
  layer PipelineLayer @description("Architectural layer housing the implementation")
  file_path string @description("Repo-relative file path inside /Users/cianmacandeisigh/dev/hmgcc")
  symbol_name string @description("Function, class, asset, table, or stack identifier verified on disk")
  design_rationale string @description("Concise explanation of why this symbol satisfies the clause")
  verified_on_disk bool @description("True strictly when file_path exists and symbol_name is present")
}

class SpecRequirementClause {
  clause_id string @description("Stable clause identifier, e.g. 78b7c162-E1 or 2df27754-Q83")
  source_pdf string @description("Official HMGCC challenge PDF identifier")
  source_section string @description("Section, page, or Q&A reference inside the source brief")
  category ClauseCategory @description("Requirement, constraint, exclusion, rubric, or Q&A invariant category")
  verbatim_quote string @description("Exact or tightly quoted clause from official HMGCC text")
  pipeline_design_decision string @description("Engineering design decision directly derived from this clause")
  status ImplementationStatus @description("Honest Day-0 PoC vs Week-12 implementation status")
  design_links PipelineDesignLink[] @description("Verified code, schema, asset, stack, and doc links")
  evidence_command string @description("Reproducible offline CLI or pytest command proving compliance")
  measured_metric string? @description("Live empirical metric pulled from holdout or hydration JSON")
  twelve_week_scaleup_note string @description("How Day-0 foundation scales across Weeks 1-12 or Phase 2")
}

class SpecTraceabilityMatrix {
  challenge_code string @description("Primary HMGCC challenge code (78b7c162)")
  extracted_at_utc string @description("UTC ISO-8601 extraction timestamp")
  total_clauses int @description("Total structured clauses extracted")
  implemented_count int @description("Clauses classified IMPLEMENTED_AND_VERIFIED")
  partial_12w_count int @description("Clauses classified PARTIAL_POC_SCALES_IN_12W")
  excluded_count int @description("Clauses classified OUT_OF_SCOPE_INTENTIONALLY_EXCLUDED")
  deferred_phase2_count int @description("Clauses classified DEFERRED_TO_PHASE_2")
  all_links_verified_on_disk bool @description("True strictly when 100% of design_links pass filesystem & symbol checks")
  clauses SpecRequirementClause[] @description("Complete ordered clause-to-pipeline matrix")
}

function ExtractSpecTraceabilityClause(
  raw_spec_excerpt: string,
  clause_id: string,
  source_pdf: string
) -> SpecRequirementClause {
  client Primary
  prompt #"
    {{ _.role("user") }}
    You are a systems architect mapping official HMGCC Co-Creation specification text into typed pipeline traceability records.

    Extract a single `SpecRequirementClause` for `{{ clause_id }}` from `{{ source_pdf }}`.
    Rules:
    - Preserve exact meaning and numbers from `raw_spec_excerpt` in `verbatim_quote`.
    - Classify scope honestly (`IMPLEMENTED_AND_VERIFIED` vs `PARTIAL_POC_SCALES_IN_12W` vs `OUT_OF_SCOPE_INTENTIONALLY_EXCLUDED`).
    - Set `verified_on_disk = false` until the deterministic repository verifier confirms every cited path and symbol.

    {{ ctx.output_format }}

    RAW SPECIFICATION EXCERPT:
    {{ raw_spec_excerpt }}
  "#
}
