"""HMGCC rolling-window & Co-Creation DLT sources (`dlt_sources.hmgcc`)."""
from __future__ import annotations

from .cocreation_catalog import (
    HMGCC_CHALLENGE_CATALOG,
    HMGCC_CLARIFICATION_INVARIANTS,
    HMGCC_PORTAL_URL,
    HMGCC_TWELVE_WEEK_WORK_PACKAGES,
    HMGCC_UKRI_TRL_GATES,
    fetch_hmgcc_cocreation_records,
    hmgcc_cocreation_catalog_source,
)
from .rolling_window import (
    HMGCC_PUBLICATIONS,
    HMGCC_ROLLING_WINDOW_WEEKS,
    build_hmgcc_rolling_window_rows,
    fetch_hmgcc_rolling_window,
    hmgcc_rolling_window_source,
)

__all__ = [
    "HMGCC_CHALLENGE_CATALOG",
    "HMGCC_CLARIFICATION_INVARIANTS",
    "HMGCC_PORTAL_URL",
    "HMGCC_PUBLICATIONS",
    "HMGCC_ROLLING_WINDOW_WEEKS",
    "HMGCC_TWELVE_WEEK_WORK_PACKAGES",
    "HMGCC_UKRI_TRL_GATES",
    "build_hmgcc_rolling_window_rows",
    "fetch_hmgcc_cocreation_records",
    "fetch_hmgcc_rolling_window",
    "hmgcc_cocreation_catalog_source",
    "hmgcc_rolling_window_source",
]
