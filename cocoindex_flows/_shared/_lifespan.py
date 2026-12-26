"""Shared CocoIndex 1.4 lifespan & ContextKeys (`cocoindex_flows._shared._lifespan`)."""
from __future__ import annotations

import hashlib
import inspect
import math
import os
from collections.abc import AsyncIterator, Callable
from contextlib import asynccontextmanager
from typing import Any

LANCEDB_URI = os.getenv("HMGCC_LANCEDB_URI", os.getenv("LANCEDB_URI", "./stedding/lancedb_hmgcc"))
EMBED_MODEL = os.getenv("HMGCC_EMBED_MODEL", "google/embeddinggemma-2")
EMBED_DIM = int(os.getenv("HMGCC_EMBED_DIM", "768"))

try:
    import cocoindex as coco
    from cocoindex.connectors import lancedb as coco_lancedb
    from cocoindex.ops.sentence_transformers import SentenceTransformerEmbedder

    COCOINDEX_AVAILABLE = True
except ImportError:  # pragma: no cover
    COCOINDEX_AVAILABLE = False
    coco = None  # type: ignore[assignment]
    coco_lancedb = None  # type: ignore[assignment]
    SentenceTransformerEmbedder = None  # type: ignore[assignment]

_LIFESPAN_PROVIDERS: dict[str, Callable[[Any], Any]] = {}


def register_lifespan_provider(name: str, provider_fn: Callable[[Any], Any]) -> None:
    _LIFESPAN_PROVIDERS[name] = provider_fn


if COCOINDEX_AVAILABLE:
    LANCE_DB = coco.ContextKey[coco_lancedb.LanceAsyncConnection]("hmgcc_lance_db")  # type: ignore[index]
    EMBEDDER = coco.ContextKey[SentenceTransformerEmbedder](  # type: ignore[index]
        "hmgcc_embedder",
        detect_change=True,
    )
    RESOLVED_FILE_REGISTRY = coco.ContextKey[dict]("hmgcc_resolved_file_registry")

    @coco.lifespan
    async def shared_lifespan(builder: coco.EnvironmentBuilder) -> AsyncIterator[None]:
        conn = await coco_lancedb.connect_async(LANCEDB_URI)
        builder.provide(LANCE_DB, conn)
        builder.provide(EMBEDDER, SentenceTransformerEmbedder(EMBED_MODEL))
        builder.provide(RESOLVED_FILE_REGISTRY, {})
        for hook_fn in list(_LIFESPAN_PROVIDERS.values()):
            maybe_coro = hook_fn(builder)
            if inspect.isawaitable(maybe_coro):
                await maybe_coro
        yield

    shared_lifespan_ctx = asynccontextmanager(shared_lifespan)
else:  # pragma: no cover
    LANCE_DB = None  # type: ignore[assignment]
    EMBEDDER = None  # type: ignore[assignment]
    RESOLVED_FILE_REGISTRY = None  # type: ignore[assignment]
    shared_lifespan = None  # type: ignore[assignment]
    shared_lifespan_ctx = None  # type: ignore[assignment]


def deterministic_offline_embed(text: str, *, dims: int = EMBED_DIM) -> list[float]:
    """Deterministic unit-norm hash projection fallback for 100% air-gapped testing without weight downloads."""
    vec: list[float] = []
    block = 0
    while len(vec) < dims:
        digest = hashlib.sha256(f"{block}:{text}".encode()).digest()
        for idx in range(0, len(digest), 2):
            if len(vec) >= dims:
                break
            raw = int.from_bytes(digest[idx : idx + 2], "little")
            vec.append((raw / 32767.5) - 1.0)
        block += 1
    norm = math.sqrt(sum(v * v for v in vec)) or 1.0
    return [round(v / norm, 6) for v in vec]


__all__ = [
    "COCOINDEX_AVAILABLE",
    "EMBEDDER",
    "EMBED_DIM",
    "EMBED_MODEL",
    "LANCEDB_URI",
    "LANCE_DB",
    "RESOLVED_FILE_REGISTRY",
    "coco",
    "coco_lancedb",
    "deterministic_offline_embed",
    "register_lifespan_provider",
    "shared_lifespan",
    "shared_lifespan_ctx",
]
