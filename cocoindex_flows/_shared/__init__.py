"""Shared CocoIndex 1.4 helpers (`cocoindex_flows._shared`)."""
from __future__ import annotations

from ._lifespan import (
    COCOINDEX_AVAILABLE,
    EMBED_DIM,
    EMBED_MODEL,
    EMBEDDER,
    LANCE_DB,
    LANCEDB_URI,
    RESOLVED_FILE_REGISTRY,
    deterministic_offline_embed,
    register_lifespan_provider,
    shared_lifespan,
    shared_lifespan_ctx,
)
from .live import COMMON_EXCLUDES, live_walk
from .provenance import (
    compute_content_hash,
    compute_dataset_digest,
    compute_field_provenance_hash,
    diff_pending_records,
)
from .unified_factory import (
    CorpusChunkRow,
    FlowSpec,
    SensitivityTier,
    build_corpus_app,
    chunk_text_semantic,
    embed_batch,
)

__all__ = [
    "COCOINDEX_AVAILABLE",
    "COMMON_EXCLUDES",
    "EMBEDDER",
    "EMBED_DIM",
    "EMBED_MODEL",
    "LANCEDB_URI",
    "LANCE_DB",
    "RESOLVED_FILE_REGISTRY",
    "CorpusChunkRow",
    "FlowSpec",
    "SensitivityTier",
    "build_corpus_app",
    "chunk_text_semantic",
    "compute_content_hash",
    "compute_dataset_digest",
    "compute_field_provenance_hash",
    "deterministic_offline_embed",
    "diff_pending_records",
    "embed_batch",
    "live_walk",
    "register_lifespan_provider",
    "shared_lifespan",
    "shared_lifespan_ctx",
]
