"""Stage 3 — Indexing: CocoIndex 1.4 provenance-diffed hybrid vector + BM25 FTS chunk indices."""
from __future__ import annotations

from typing import Any

import dagster as dg

from cocoindex_flows.hmgcc import (
    HMGCC_CHALLENGES_FLOW_SPEC,
    HMGCC_DEFENCE_CYBER_OSINT_FLOW_SPEC,
    HMGCC_HARDWARE_FORENSICS_FLOW_SPEC,
    prepare_hmgcc_indexable_records,
)


@dg.asset(
    group_name="3_indexing",
    deps=["dlt_hmgcc_cocreation_catalog"],
    description="Indexes HMGCC Co-Creation challenge briefs & rolling-window bulletins with CocoIndex 1.4.",
)
def cocoindex_hmgcc_challenge_chunks() -> dict[str, Any]:
    all_records = prepare_hmgcc_indexable_records(include_embeddings=True)
    subset = [
        r for r in all_records if r["doc_kind"] in {"cocreation_challenge_brief", "research_bulletin"}
    ]
    return {
        "table_name": HMGCC_CHALLENGES_FLOW_SPEC.table_name,
        "embedder_id": HMGCC_CHALLENGES_FLOW_SPEC.embedder_id,
        "embed_dim": HMGCC_CHALLENGES_FLOW_SPEC.embed_dim,
        "chunk_count": len(subset),
    }


@dg.asset(
    group_name="3_indexing",
    deps=["dlt_hardware_forensics_ontology", "typed_hardware_anomaly_extractions"],
    description="Indexes hardware forensics IP rules & covert implant signatures with CocoIndex 1.4.",
)
def cocoindex_hardware_forensics_chunks() -> dict[str, Any]:
    all_records = prepare_hmgcc_indexable_records(include_embeddings=True)
    subset = [r for r in all_records if r["doc_kind"] == "hardware_forensics_ontology"]
    return {
        "table_name": HMGCC_HARDWARE_FORENSICS_FLOW_SPEC.table_name,
        "embedder_id": HMGCC_HARDWARE_FORENSICS_FLOW_SPEC.embedder_id,
        "embed_dim": HMGCC_HARDWARE_FORENSICS_FLOW_SPEC.embed_dim,
        "chunk_count": len(subset),
    }


@dg.asset(
    group_name="3_indexing",
    deps=["dlt_uk_defence_doctrine", "dlt_ncsc_cyber_oversight"],
    description="Indexes allowlisted UK Defence & NCSC/ISC/IPCO oversight corpus chunks with CocoIndex 1.4.",
)
def cocoindex_defence_osint_chunks() -> dict[str, Any]:
    all_records = prepare_hmgcc_indexable_records(include_embeddings=True)
    subset = [r for r in all_records if r["doc_kind"] in {"uk_defence_doctrine", "ncsc_cyber_oversight"}]
    return {
        "table_name": HMGCC_DEFENCE_CYBER_OSINT_FLOW_SPEC.table_name,
        "embedder_id": HMGCC_DEFENCE_CYBER_OSINT_FLOW_SPEC.embedder_id,
        "embed_dim": HMGCC_DEFENCE_CYBER_OSINT_FLOW_SPEC.embed_dim,
        "chunk_count": len(subset),
    }


INDEXING_ASSETS = [
    cocoindex_hmgcc_challenge_chunks,
    cocoindex_hardware_forensics_chunks,
    cocoindex_defence_osint_chunks,
]

__all__ = [
    "INDEXING_ASSETS",
    "cocoindex_defence_osint_chunks",
    "cocoindex_hardware_forensics_chunks",
    "cocoindex_hmgcc_challenge_chunks",
]
