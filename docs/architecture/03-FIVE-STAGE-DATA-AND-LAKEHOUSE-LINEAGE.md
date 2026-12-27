# 03 — Five-Stage Data Engineering & Lakehouse Lineage

> **Vector Schematic:** [`./assets/03-dagster-5stage-lineage.svg`](./assets/03-dagster-5stage-lineage.svg) · **Back to:** [`00-INDEX.md`](./00-INDEX.md)

![Dagster 5-Stage Orchestration Lineage](./assets/03-dagster-5stage-lineage.svg)

---

## 1. Persistent Local Lakehouse Storage Topology (`stedding/hmgcc_lakehouse/`)

```mermaid
flowchart LR
    DLT["dlt.pipeline('hmgcc_lakehouse')<br/>scripts/cli/hydrate_lakehouse.py"] --> Duck["hmgcc.duckdb (10.2 MB)<br/>14 persisted tables · 166 rows"]
    Coco["cocoindex_flows/hmgcc/<br/>Provenance-Hashed Chunks"] --> Lance["lancedb/<br/>xray_reference_signatures (12 multimodal rows)<br/>hmgcc_knowledge_chunks (32 rows + BM25 FTS)"]
    Duck --> Views["motherduck/ Federated Dives<br/>Hardware · Portfolio · H3 Corridors"]
    Lance --> FastAPI["FastAPI (:8789) & Marimo (00..02)"]
    Views --> FastAPI
```

---

## 2. Persisted DuckDB Entity-Relationship Schema (`hmgcc_core.*`)

```mermaid
erDiagram
    HMGCC_COCREATION_CHALLENGES ||--o{ HMGCC_TWELVE_WEEK_WORK_PACKAGES : defines
    HMGCC_COCREATION_CHALLENGES ||--o{ HMGCC_CLARIFICATION_INVARIANTS : constrains
    HMGCC_COCREATION_CHALLENGES ||--o{ HMGCC_COUNTERFEIT_PHONE_BID_MILESTONES : schedules
    HMGCC_TWELVE_WEEK_WORK_PACKAGES }o--|| HMGCC_UKRI_TRL_GATES : targets
    COUNTERFEIT_PHONE_DATASET_LICENSING ||--o{ ROYALTY_FREE_DATASET_ARTIFACTS : governs
    COUNTERFEIT_PHONE_REFERENCE_TOPOLOGIES ||--o{ FREIGHT_XRAY_SCANNER_SPECIFICATIONS : scanned_by
    COUNTERFEIT_PHONE_REFERENCE_TOPOLOGIES ||--o{ HARDWARE_IMPLANT_SIGNATURE_TAXONOMY : mutated_with

    COUNTERFEIT_PHONE_REFERENCE_TOPOLOGIES {
        string phone_model_id PK
        string manufacturer
        string model_name
        string device_tier
        boolean deliverable_to_hmgcc
    }
    ROYALTY_FREE_DATASET_ARTIFACTS {
        string dataset_id PK
        string spdx_license
        boolean deliverable_to_hmgcc
        string sha256
        string modality
    }
    HARDWARE_IMPLANT_SIGNATURE_TAXONOMY {
        string signature_id PK
        string modality
        string category
        string gaffer_edge_group
    }
    H3_FREIGHT_CORRIDOR_RISK_SCORES {
        string h3_index PK
        string entity_scope
        float risk_score
    }
```

---

## 3. CocoIndex 1.4 Provenance-Hashed Incremental Indexing

Every chunk indexed in `cocoindex_flows/hmgcc/flows.py` carries two deterministic SHA-256 hashes:
1. **`content_hash`**: Changes only when raw text or hardware metadata changes.
2. **`field_provenance_hash`**: Salted by `(schema_version="v2", model_id, doc_kind)` so schema or embedder upgrades invalidate only affected rows rather than triggering full corpus rebuilds.
