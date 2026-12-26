// 4-8 GB VRAM Offline Grounded Smart Personal Assistant Schema (HMGCC Challenge 4b8684bb & 2df27754 114-Q&A)

enum EpistemicCertaintyTier {
  KNOWN_VERIFIED @description("Directly stated and cross-checked across high-confidence corpus schematics or manuals")
  INFERRED_PLAUSIBLE @description("Logically inferred from connected topology or partial datasheet evidence")
  INSUFFICIENT_ABSTAIN @description("Not enough information in local offline corpus; system explicitly defers rather than guessing")
}

class CitedCorpusEvidence {
  source_doc_id string @description("Local offline document, schematic, or datasheet identifier")
  section_or_page string @description("Exact page, pinout table, or schematic sheet coordinate")
  verbatim_fact string @description("Concise grounded fact extracted from the cited source")
  source_confidence float @description("Document OCR/source reliability score in [0.0, 1.0]")
}

class AlternativeHypothesis {
  hypothesis_id string @description("Hypothesis identifier, e.g. HYP-01")
  summary string @description("Plausible engineering explanation or subsystem theory")
  supporting_source_ids string[] @description("Local corpus IDs supporting this hypothesis")
  missing_verification_step string @description("Concrete bench test, datasheet, or probe measurement needed to confirm")
}

class LanguageBiasCoverageAlert {
  manufacturer_country string @description("ISO country code or name of equipment/component OEM")
  expected_primary_language string @description("Expected OEM native engineering language code")
  english_share float @description("Proportion of loaded corpus in English in [0.0, 1.0]")
  native_language_share float @description("Proportion of loaded corpus in OEM native language in [0.0, 1.0]")
  alert_triggered bool @description("True under UK RTAU bias guidance when native-language OEM docs are under-represented")
  advisory_note string @description("Actionable researcher prompt regarding missing foreign-language vendor documentation")
}

class GroundedTechnicalAnswer {
  query_summary string @description("Normalized security researcher question")
  epistemic_tier EpistemicCertaintyTier @description("Explicit separation of known vs inferred vs insufficient-evidence abstention (Q12, Q83, Q84)")
  answer_markdown string @description("Grounded response or explicit 'Not enough information' deferral")
  overall_confidence float @description("Calibrated confidence score in [0.0, 1.0]")
  requires_more_source_data bool @description("True whenever confidence is below threshold or key schematics are missing")
  missing_data_requests string[] @description("Specific manuals, JTAG pinouts, or firmware dumps requested from the researcher")
  citations CitedCorpusEvidence[] @description("Cross-checked local corpus citations")
  alternative_hypotheses AlternativeHypothesis[] @description("Multiple plausible hypotheses when ambiguity exists (Q53)")
  detected_interfaces string[] @description("Physical and data interfaces identified, e.g. JTAG, UART, SPI, I2C, Modbus")
  bias_alert LanguageBiasCoverageAlert? @description("Optional UK RTAU linguistic/cultural corpus bias alert (Q15, Q114)")
}

function SynthesizeGroundedResearcherAnswer(
  researcher_question: string,
  retrieved_local_corpus: string,
  oem_country_hint: string
) -> GroundedTechnicalAnswer {
  client Primary
  prompt #"
    {{ _.role("user") }}
    You are an air-gapped technical tear-down assistant for ICS and hardware security researchers (HMGCC Challenge 4b8684bb / 2df27754).

    Core Anti-Hallucination & Grounding Rules:
    - Per HMGCC Q83: "A tool that says 'Not enough information' is more valuable than a tool that gives a confident wrong answer." If `retrieved_local_corpus` lacks direct evidence to answer `researcher_question`, set `epistemic_tier = INSUFFICIENT_ABSTAIN`, `requires_more_source_data = true`, and state clearly what schematic or datasheet is missing.
    - Explicitly distinguish `KNOWN_VERIFIED` facts from `INFERRED_PLAUSIBLE` hypotheses (`alternative_hypotheses`).
    - Evaluate linguistic/cultural bias (`oem_country_hint={{ oem_country_hint }}`) per UK RTAU guidance when non-English OEM hardware is analysed solely with English summaries.

    {{ ctx.output_format }}

    RESEARCHER QUESTION: {{ researcher_question }}
    OEM ORIGIN HINT: {{ oem_country_hint }}
    LOCAL OFFLINE CORPUS EXTRACTS:
    {{ retrieved_local_corpus }}
  "#
}
