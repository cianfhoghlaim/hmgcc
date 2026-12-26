# five-stage-lakehouse-pipeline Capability

## Purpose

Orchestrates the standalone 5-stage multimodal data platform from allowlisted DLT ingestion through typed BAML extraction, CocoIndex 1.4 incremental `LanceDB v2.2` hybrid indexing, DuckLake 1.0 / DuckDB 1.5 OLAP analytics, and Dagster 1.13+ `@asset_check` governance gates including zero-PII H3 spatial risk scoring.

## Requirements

### Requirement: Five-Layer Dagster Asset Graph with OSINT Allowlist and H3 Zero-PII Guardrails

The system SHALL expose a clean `Definitions` object in `orchestration/definitions.py` spanning `0_foundation`, `1_ingestion`, `2_extraction`, `3_indexing`, `4_analytics`, and `5_agent_ops`, enforcing `osint_allowlist.yaml` URL compliance and H3-hexagon-only geospatial aggregation with zero PII.

#### Scenario: Dagster definitions load cleanly and reject unallowlisted URLs or PII keys

- **WHEN** `orchestration.definitions.defs` is imported and `lint_license.py` plus H3 geospatial privacy checks execute
- **THEN** all 5 asset layers and governance `@asset_check`s SHALL load with zero `sruth.*` or external `cianfhoghlaim` imports
- **AND** any unallowlisted OSINT URL SHALL fail licence lint while any personal-identifier key in `geospatial_forensics` SHALL raise `PrivacyBoundaryError`

### Requirement: Incremental CocoIndex 1.4 and Embedded DuckLake / LanceDB v2.2 Multimodal Storage

The system SHALL index HMGCC challenge corpora, hardware forensics ontologies, and sovereign OSINT records via CocoIndex 1.4 flows into `LanceDB v2.2` hybrid vector/FTS tables and normalized `DuckLake 1.0` relational schemas capable of 100% offline local NVMe execution.

#### Scenario: CocoIndex 1.4 API scan and offline DLT-to-DuckDB materialization succeed

- **WHEN** `cocoindex_api_scan.py` audits `cocoindex_flows/` and DLT resources materialize with `USE_LOCAL_SCRAPES=true`
- **THEN** zero deprecated CocoIndex APIs SHALL be present
- **AND** normalized tables and `HmgccCorpusChunkRow` records SHALL materialize deterministically without internet access
