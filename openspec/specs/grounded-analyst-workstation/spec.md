# grounded-analyst-workstation Capability

## Purpose

Delivers a self-contained, zero-egress security-researcher and intelligence-analyst workstation operable within a `4–8 GB VRAM` COTS GPU envelope on Ubuntu LTS and Windows 11, combining schematic/HTR OCR, live local corpus indexing, quantized open-weights multimodal reasoning, citation entailment verification, and explicit uncertainty abstention.

## Requirements

### Requirement: Constrained 4–8 GB VRAM Offline Execution and Multi-Modal Schematic Indexing

The system SHALL operate completely offline from first boot using quantized local open-weights models (`Gemma 4 E4B` / `26B-A4B`, Apache-2.0) and local document/schematic OCR (`meaisinfhoghlaim/ocr/`) within a `4–8 GB VRAM` budget without requiring macOS or external cloud APIs.

#### Scenario: Model registry and OCR router resolve strictly to local air-gapped backends

- **WHEN** `smart_assistant_agent` or `meaisinfhoghlaim/ocr` executes on an air-gapped `INTERNAL` workstation profile
- **THEN** model resolution SHALL select quantized local open-weights endpoints fitting within the configured `4–8 GB VRAM` profile
- **AND** nested technical manuals, schematics, and BOM tables SHALL be indexed locally into DuckLake and LanceDB without network egress

### Requirement: Two-Pass Citation Entailment Verification and Calibrated Uncertainty Abstention

The system SHALL bind every technical assertion to explicit local document, page, or bounding-box provenance, emit a calibrated confidence score, and abstain with a structured data-request prompt whenever retrieved local evidence is insufficient.

#### Scenario: Unanswerable or low-evidence query triggers deterministic abstention over fabrication

- **WHEN** a researcher queries `smart_assistant_agent` about a machine interface or vulnerability absent from the indexed local corpus (or yielding entailment confidence below threshold)
- **THEN** the assistant SHALL refuse to fabricate an ungrounded claim and SHALL return an explicit `insufficient_evidence` abstention state listing the missing schematic or datasheet artefacts needed
- **AND** every non-abstained claim SHALL include verifiable source document and span citations persisted in local session memory
