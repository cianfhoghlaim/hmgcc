"""CocoIndex 1.4 live directory walk helper (`cocoindex_flows._shared.live`)."""
from __future__ import annotations

from datetime import timedelta
from pathlib import Path
from typing import Any

COMMON_EXCLUDES: tuple[str, ...] = (
    "**/.*",
    "**/__pycache__/**",
    "**/node_modules/**",
    "**/dist/**",
    "**/stedding/**",
    "**/hmgcc_corpus_raw/**",
    "**/.venv/**",
)


def live_walk(
    root: Path,
    *,
    path_matcher: Any = None,
    rescan_seconds: int = 3600,
) -> Any:
    """Wrap `localfs.walk_dir` with CocoIndex 1.4 `live=True` & `rescan_interval`."""
    from cocoindex.connectors import localfs

    return localfs.walk_dir(
        root,
        recursive=True,
        path_matcher=path_matcher,
        live=True,
        rescan_interval=timedelta(seconds=rescan_seconds),
    )


__all__ = ["COMMON_EXCLUDES", "live_walk"]
