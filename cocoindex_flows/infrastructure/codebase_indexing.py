"""Standalone repository codebase indexing CocoIndex 1.4 App (`cocoindex_flows.infrastructure.codebase_indexing`)."""
from __future__ import annotations

from pathlib import Path

from .._shared._lifespan import EMBEDDER, LANCE_DB, shared_lifespan
from .._shared.unified_factory import FlowSpec, build_corpus_app

REPO_ROOT = Path(__file__).resolve().parents[2]

CODEBASE_FLOW_SPEC = FlowSpec(
    app_name="hmgcc_codebase_indexing",
    table_name="hmgcc.infrastructure.codebase_chunks",
    source_dir=str(REPO_ROOT),
    included_patterns=(
        "**/*.py",
        "**/*.ts",
        "**/*.tsx",
        "**/*.baml",
        "**/*.yaml",
        "**/*.md",
    ),
    jurisdiction="uk",
    subject="hmgcc_codebase",
    language="en",
    doc_kind="source_code",
    sensitivity_tier="internal",
    chunk_size=1600,
    chunk_overlap=200,
)

codebase_indexing_app = build_corpus_app(CODEBASE_FLOW_SPEC)
app = codebase_indexing_app

__all__ = [
    "CODEBASE_FLOW_SPEC",
    "EMBEDDER",
    "LANCE_DB",
    "app",
    "codebase_indexing_app",
    "shared_lifespan",
]
