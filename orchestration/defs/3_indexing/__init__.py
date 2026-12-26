"""Stage 3 Indexing Dagster definitions."""
from __future__ import annotations

from .cocoindex_assets import (
    INDEXING_ASSETS,
    cocoindex_defence_osint_chunks,
    cocoindex_hardware_forensics_chunks,
    cocoindex_hmgcc_challenge_chunks,
)

__all__ = [
    "INDEXING_ASSETS",
    "cocoindex_defence_osint_chunks",
    "cocoindex_hardware_forensics_chunks",
    "cocoindex_hmgcc_challenge_chunks",
]
