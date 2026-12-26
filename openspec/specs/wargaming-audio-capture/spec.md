# wargaming-audio-capture Capability

## Purpose

Provides 100% offline, wired-only multi-channel Defence wargaming audio diarization (`>= 18` simultaneous speakers across `60`-player rosters), MoD acronym normalization, dual confidence scoring, deterministic UK GDPR PII redaction, natural-language transcript retrieval, and valid OASIS OpenDocument Text (`.odt`) export.

## Requirements

### Requirement: Wired Multi-Speaker Diarization, MoD Acronym Normalization, and PII Redaction

The system SHALL process multi-speaker wargaming audio turns across at least 18 simultaneous speaker channels and 60 exercise roles completely offline over wired audio interfaces, normalize MoD/military acronyms, emit separate transcription and speaker-attribution confidence scores, and strip personal identifiers.

#### Scenario: Multi-speaker exercise session normalizes acronyms and redacts participant PII

- **WHEN** `meaisinfhoghlaim/wargaming_audio` processes a multi-cell wargaming session containing military acronyms and injected participant personal names, emails, or service numbers
- **THEN** speaker turns SHALL map to tactical role identifiers (`>= 18` concurrent speakers supported) with calibrated transcription and speaker confidence scores in `[0.0, 1.0]`
- **AND** all personal identifiers SHALL be deterministically redacted prior to transcript storage or search indexing

### Requirement: Schema-Valid OpenDocument Text (.ODT) Export and Natural-Language AAR Search

The system SHALL export completed or streaming wargaming transcripts as valid OASIS OpenDocument Text (`.odt`) ZIP/XML archives (`META-INF/manifest.xml` and `content.xml`) while retaining raw audio references and supporting offline natural-language team/context queries.

#### Scenario: Exported .odt archive validates structurally and answers tagged team queries

- **WHEN** a wargaming session is exported to `.odt` and queried by tactical cell tag or natural-language question
- **THEN** the resulting `.odt` file SHALL be a valid ZIP archive containing well-formed `META-INF/manifest.xml` and `content.xml` entries including confidence and role metadata
- **AND** natural-language search SHALL return matching time-stamped utterances filtered by cell membership and exercise phase
