"""HMGCC Co-Creation, Hardware Forensics, Research Corpus & Defence/Cyber OSINT CocoIndex 1.4 Apps."""
from __future__ import annotations

import hashlib
from dataclasses import dataclass
from typing import Annotated, Any

from numpy.typing import NDArray

from dlt_sources.cyber_oversight import fetch_ncsc_and_oversight_records
from dlt_sources.defence import fetch_uk_defence_doctrine_records
from dlt_sources.hardware_forensics import fetch_hardware_forensics_corpus_records
from dlt_sources.hmgcc import (
    build_hmgcc_rolling_window_rows,
    fetch_hmgcc_cocreation_records,
)

from .._shared._lifespan import (
    EMBED_MODEL,
    EMBEDDER,
    LANCE_DB,
    deterministic_offline_embed,
    shared_lifespan,
)
from .._shared.provenance import compute_content_hash, compute_field_provenance_hash
from .._shared.unified_factory import FlowSpec, build_corpus_app


@dataclass
class HmgccCorpusChunkRow:
    __coco_memo_type_id__ = "hmgcc.domain.HmgccCorpusChunkRow/v2"

    chunk_id: str
    record_id: str
    doc_kind: str
    jurisdiction: str
    text: str
    embedder_id: str
    embedding: Annotated[NDArray[Any], EMBEDDER]
    content_hash: str = ""
    field_provenance_hash: str = ""


HMGCC_CHALLENGES_FLOW_SPEC = FlowSpec(
    app_name="hmgcc_cocreation_challenges_embedding",
    table_name="hmgcc.lakehouse.cocreation_challenge_chunks",
    source_dir="docs/bid",
    ducklake_tables=("hmgcc_lakehouse.hmgcc_cocreation_challenges",),
    doc_kind="cocreation_challenge_brief",
    sensitivity_tier="internal",
)

HMGCC_HARDWARE_FORENSICS_FLOW_SPEC = FlowSpec(
    app_name="hmgcc_hardware_forensics_embedding",
    table_name="hmgcc.lakehouse.hardware_forensics_chunks",
    ducklake_tables=("hmgcc_lakehouse.counterfeit_phone_dataset_licensing",),
    doc_kind="hardware_forensics_ontology",
    sensitivity_tier="internal",
)

HMGCC_RESEARCH_CORPUS_FLOW_SPEC = FlowSpec(
    app_name="hmgcc_research_corpus_embedding",
    table_name="hmgcc.lakehouse.research_corpus_chunks",
    source_dir="docs/corpus",
    ducklake_tables=("hmgcc_lakehouse.hmgcc_rolling_window",),
    doc_kind="research_corpus",
    sensitivity_tier="internal",
)

HMGCC_DEFENCE_CYBER_OSINT_FLOW_SPEC = FlowSpec(
    app_name="hmgcc_defence_cyber_osint_embedding",
    table_name="hmgcc.lakehouse.defence_cyber_osint_chunks",
    source_dir="docs/adjacent-research",
    ducklake_tables=(
        "hmgcc_lakehouse.uk_defence_doctrine_publications",
        "hmgcc_lakehouse.ncsc_and_oversight_advisories",
    ),
    doc_kind="defence_cyber_osint",
    sensitivity_tier="public",
)

HMGCC_FLOW_SPEC = HMGCC_CHALLENGES_FLOW_SPEC

hmgcc_challenges_app = build_corpus_app(
    HMGCC_CHALLENGES_FLOW_SPEC,
    row_loader=fetch_hmgcc_cocreation_records,
)
hmgcc_hardware_forensics_app = build_corpus_app(
    HMGCC_HARDWARE_FORENSICS_FLOW_SPEC,
    row_loader=fetch_hardware_forensics_corpus_records,
)
hmgcc_research_corpus_app = build_corpus_app(
    HMGCC_RESEARCH_CORPUS_FLOW_SPEC,
    row_loader=build_hmgcc_rolling_window_rows,
)
hmgcc_defence_cyber_osint_app = build_corpus_app(
    HMGCC_DEFENCE_CYBER_OSINT_FLOW_SPEC,
    row_loader=lambda: [*fetch_uk_defence_doctrine_records(), *fetch_ncsc_and_oversight_records()],
)
hmgcc_app = hmgcc_challenges_app


def prepare_hmgcc_indexable_records(
    *,
    include_embeddings: bool = False,
) -> list[dict[str, Any]]:
    """Deterministically assemble & provenance-hash all HMGCC & OSINT chunks for Stage 3 indexing."""
    groups: list[tuple[str, list[dict[str, Any]], str]] = [
        ("cocreation_challenge_brief", fetch_hmgcc_cocreation_records(), "challenge_id"),
        ("hardware_forensics_ontology", fetch_hardware_forensics_corpus_records(), "record_id"),
        ("research_bulletin", build_hmgcc_rolling_window_rows(), "record_id"),
        ("uk_defence_doctrine", fetch_uk_defence_doctrine_records(), "doc_id"),
        ("ncsc_cyber_oversight", fetch_ncsc_and_oversight_records(), "advisory_id"),
    ]
    prepared: list[dict[str, Any]] = []
    for doc_kind, rows, key_field in groups:
        for row in rows:
            rec_id = str(row[key_field])
            text = str(row.get("markdown_text") or row.get("content_text") or row.get("summary") or "")
            c_hash = compute_content_hash(text)
            p_hash = compute_field_provenance_hash(
                c_hash,
                schema_version="v2",
                model_id=EMBED_MODEL,
                extra_salt=doc_kind,
            )
            chunk_id = hashlib.sha256(f"hmgcc:{doc_kind}:{rec_id}".encode()).hexdigest()
            entry: dict[str, Any] = {
                "chunk_id": chunk_id,
                "record_id": rec_id,
                "doc_kind": doc_kind,
                "jurisdiction": "uk",
                "title": str(row.get("title") or rec_id),
                "text": text,
                "source_url": str(row.get("source_url") or "https://www.hmgcc.gov.uk/"),
                "embedder_id": EMBED_MODEL,
                "content_hash": c_hash,
                "field_provenance_hash": p_hash,
            }
            if include_embeddings:
                entry["embedding"] = deterministic_offline_embed(text)
            prepared.append(entry)
    return prepared


__all__ = [
    "EMBEDDER",
    "HMGCC_CHALLENGES_FLOW_SPEC",
    "HMGCC_DEFENCE_CYBER_OSINT_FLOW_SPEC",
    "HMGCC_FLOW_SPEC",
    "HMGCC_HARDWARE_FORENSICS_FLOW_SPEC",
    "HMGCC_RESEARCH_CORPUS_FLOW_SPEC",
    "LANCE_DB",
    "HmgccCorpusChunkRow",
    "hmgcc_app",
    "hmgcc_challenges_app",
    "hmgcc_defence_cyber_osint_app",
    "hmgcc_hardware_forensics_app",
    "hmgcc_research_corpus_app",
    "prepare_hmgcc_indexable_records",
    "shared_lifespan",
]
