"""Deterministic SHA-256 content & field provenance hashing for CocoIndex 1.4 flows."""
from __future__ import annotations

import hashlib
from collections.abc import Callable, Iterable, Mapping, Sequence


def compute_content_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def compute_field_provenance_hash(
    content_hash: str,
    *,
    schema_version: str = "v2",
    model_id: str = "google/embeddinggemma-2",
    extra_salt: str = "",
) -> str:
    payload = f"{schema_version}:{model_id}:{content_hash}:{extra_salt}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def compute_dataset_digest(hashes: Iterable[str]) -> str:
    ordered = sorted(str(h) for h in hashes)
    return hashlib.sha256("|".join(ordered).encode("utf-8")).hexdigest()[:16]


def diff_pending_records[T](
    records: Sequence[T],
    prior_hashes: Mapping[str, str],
    *,
    key_fn: Callable[[T], str],
    hash_fn: Callable[[T], str],
) -> tuple[list[T], list[T]]:
    pending: list[T] = []
    skipped: list[T] = []
    for rec in records:
        if prior_hashes.get(key_fn(rec)) == hash_fn(rec):
            skipped.append(rec)
        else:
            pending.append(rec)
    return pending, skipped


__all__ = [
    "compute_content_hash",
    "compute_dataset_digest",
    "compute_field_provenance_hash",
    "diff_pending_records",
]
