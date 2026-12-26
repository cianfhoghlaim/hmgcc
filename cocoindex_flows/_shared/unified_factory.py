"""Unified CocoIndex 1.4 App factory for standalone `/Users/cianmacandeisigh/dev/hmgcc`."""
from __future__ import annotations

import hashlib
import inspect
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Annotated, Any, Literal

from numpy.typing import NDArray

from ._lifespan import (
    COCOINDEX_AVAILABLE,
    EMBED_DIM,
    EMBED_MODEL,
    EMBEDDER,
    LANCE_DB,
    LANCEDB_URI,
    coco,
    coco_lancedb,
    shared_lifespan,  # noqa: F401
)
from .live import COMMON_EXCLUDES, live_walk
from .provenance import (
    compute_content_hash,
    compute_dataset_digest,
    compute_field_provenance_hash,
    diff_pending_records,
)

SensitivityTier = Literal["public", "internal", "restricted"]


@dataclass(frozen=True)
class FlowSpec:
    app_name: str
    table_name: str
    source_dir: str = ""
    ducklake_tables: tuple[str, ...] = ()
    text_columns: tuple[str, ...] = ("title", "summary", "description", "markdown_text", "content_text")
    included_patterns: tuple[str, ...] = ("**/*.md", "**/*.txt", "**/*.json", "**/*.yaml")
    jurisdiction: str = "uk"
    subject: str = "hmgcc"
    language: str = "en"
    doc_kind: str = "cocreation_brief"
    embedder_id: str = EMBED_MODEL
    embed_dim: int = EMBED_DIM
    lance_uri: str = LANCEDB_URI
    chunk_size: int = 1400
    chunk_overlap: int = 200
    schema_version: str = "v2"
    sensitivity_tier: SensitivityTier = "internal"
    enable_provenance_diff: bool = True


@dataclass
class CorpusChunkRow:
    __coco_memo_type_id__ = "hmgcc.factory.CorpusChunkRow/v2"

    chunk_id: str
    source_uri: str
    jurisdiction: str
    subject: str
    language: str
    doc_kind: str
    text: str
    embedder_id: str
    embedding: Annotated[NDArray[Any], EMBEDDER]
    content_hash: str = ""
    field_provenance_hash: str = ""
    dataset_version: str = ""


def chunk_text_semantic(text: str, *, chunk_size: int = 1400, overlap: int = 200) -> list[str]:
    cleaned = text.strip()
    if not cleaned:
        return []
    if COCOINDEX_AVAILABLE:
        try:
            from cocoindex.ops.text import RecursiveSplitter

            pieces = RecursiveSplitter().split(
                cleaned,
                chunk_size=chunk_size,
                chunk_overlap=overlap,
                language="markdown",
            )
            extracted = [p.text.strip() for p in pieces if p.text.strip()]
            if extracted:
                return extracted
        except Exception:
            pass
    step = max(1, chunk_size - overlap)
    return [cleaned[i : i + chunk_size] for i in range(0, len(cleaned), step)]


async def embed_batch(embedder: Any, texts: Sequence[str]) -> list[Any]:
    items = list(texts)
    if not items:
        return []
    batch_fn = getattr(embedder, "embed_batch", None)
    if callable(batch_fn):
        res = batch_fn(items)
        if inspect.isawaitable(res):
            res = await res
        return list(res)
    out: list[Any] = []
    for item in items:
        vec = embedder.embed(item)
        if inspect.isawaitable(vec):
            vec = await vec
        out.append(vec)
    return out


def build_corpus_app(
    spec: FlowSpec,
    *,
    row_loader: Callable[[], Sequence[Mapping[str, Any]]] | None = None,
    existing_hashes: Mapping[str, str] | None = None,
) -> Any:
    """Build a CocoIndex 1.4 `coco.App` indexing in-memory/DuckLake rows and/or local `live_walk` files."""
    if not COCOINDEX_AVAILABLE:
        return None

    from cocoindex.resources.file import FileLike, PatternFilePathMatcher

    prior_hashes: Mapping[str, str] = existing_hashes or {}

    @coco.fn(memo=True)
    async def process_text_payload(
        source_uri: str,
        raw_text: str,
        table: Any,
        dataset_version: str = "",
    ) -> int:
        chunks = chunk_text_semantic(raw_text, chunk_size=spec.chunk_size, overlap=spec.chunk_overlap)
        if not chunks:
            return 0
        chunk_records: list[dict[str, str]] = []
        for idx, chunk in enumerate(chunks):
            chunk_id = hashlib.sha256(
                f"{spec.table_name}:{source_uri}:{idx}:{chunk[:64]}".encode()
            ).hexdigest()
            c_hash = compute_content_hash(chunk)
            p_hash = compute_field_provenance_hash(
                c_hash,
                schema_version=spec.schema_version,
                model_id=spec.embedder_id,
            )
            chunk_records.append(
                {
                    "chunk_id": chunk_id,
                    "text": chunk,
                    "content_hash": c_hash,
                    "field_provenance_hash": p_hash,
                }
            )
        if spec.enable_provenance_diff and prior_hashes:
            pending, _ = diff_pending_records(
                chunk_records,
                prior_hashes,
                key_fn=lambda r: r["chunk_id"],
                hash_fn=lambda r: r["field_provenance_hash"],
            )
        else:
            pending = chunk_records
        if not pending:
            return 0

        embedder = coco.use_context(EMBEDDER)
        vectors = await embed_batch(embedder, [rec["text"] for rec in pending])
        eff_ver = dataset_version or compute_dataset_digest(r["field_provenance_hash"] for r in pending)
        for rec, vector in zip(pending, vectors, strict=True):
            table.declare_row(
                row=CorpusChunkRow(
                    chunk_id=rec["chunk_id"],
                    source_uri=source_uri,
                    jurisdiction=spec.jurisdiction,
                    subject=spec.subject,
                    language=spec.language,
                    doc_kind=spec.doc_kind,
                    text=rec["text"],
                    embedder_id=spec.embedder_id,
                    embedding=vector,
                    content_hash=rec["content_hash"],
                    field_provenance_hash=rec["field_provenance_hash"],
                    dataset_version=eff_ver,
                )
            )
        return len(pending)

    @coco.fn(memo=True)
    async def process_file(file: FileLike, table: Any) -> int:
        raw = await file.read_text()
        return await process_text_payload(str(file.file_path), raw, table)

    @coco.fn
    async def app_main() -> None:
        schema = await coco_lancedb.TableSchema.from_class(
            CorpusChunkRow,
            primary_key=["chunk_id"],
        )
        target = await coco_lancedb.mount_table_target(
            LANCE_DB,
            table_name=spec.table_name,
            table_schema=schema,
        )
        target.declare_vector_index(column="embedding")
        target.declare_fts_index(column="text")

        if row_loader is not None:
            for row in row_loader():
                parts = [str(row[c]) for c in spec.text_columns if row.get(c)]
                if parts:
                    uri = str(row.get("source_url") or row.get("record_id") or row.get("challenge_id") or "ducklake")
                    await process_text_payload(uri, "\n\n".join(parts), target)

        if spec.source_dir:
            root = Path(spec.source_dir)
            if root.is_dir():
                files = live_walk(
                    root,
                    path_matcher=PatternFilePathMatcher(
                        included_patterns=list(spec.included_patterns),
                        excluded_patterns=list(COMMON_EXCLUDES),
                    ),
                )
                await coco.mount_each(process_file, files.items(), target)

    app_main.__name__ = f"{spec.app_name}_main"
    return coco.App(coco.AppConfig(name=spec.app_name), app_main)


__all__ = [
    "CorpusChunkRow",
    "FlowSpec",
    "SensitivityTier",
    "build_corpus_app",
    "chunk_text_semantic",
    "embed_batch",
]
