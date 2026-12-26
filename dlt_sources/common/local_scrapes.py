"""`USE_LOCAL_SCRAPES=true` offline-first ingestion cache helper (`dlt_sources.common.local_scrapes`)."""
from __future__ import annotations

import json
import os
from collections.abc import Callable
from pathlib import Path
from typing import Any


def use_local_scrapes_enabled() -> bool:
    """Return True (the canonical default) when offline local scrape cache is active."""
    return os.getenv("USE_LOCAL_SCRAPES", "true").strip().lower() not in {"0", "false", "no"}


def resolve_local_scrape_cache_dir() -> Path:
    """Resolve the gitignored `stedding/ingest_queue/` cache path without mutating tracked files."""
    explicit = os.getenv("HMGCC_LOCAL_SCRAPE_CACHE_DIR")
    if explicit:
        return Path(explicit).resolve()
    repo_root = Path(__file__).resolve().parents[2]
    return repo_root / "stedding" / "ingest_queue"


def load_cached_records_or_default(
    cache_key: str,
    default_factory: Callable[[], list[dict[str, Any]]],
) -> list[dict[str, Any]]:
    """Read `cache_key.json` from `stedding/ingest_queue/` when present; otherwise return curated offline baseline."""
    if use_local_scrapes_enabled():
        cache_file = resolve_local_scrape_cache_dir() / f"{cache_key}.json"
        if cache_file.is_file():
            try:
                payload = json.loads(cache_file.read_text(encoding="utf-8"))
                if isinstance(payload, list):
                    return [dict(item) for item in payload if isinstance(item, dict)]
            except Exception:
                pass
    return default_factory()


__all__ = [
    "load_cached_records_or_default",
    "resolve_local_scrape_cache_dir",
    "use_local_scrapes_enabled",
]
