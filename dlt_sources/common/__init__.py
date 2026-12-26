"""Common DLT destination, allowlist, and offline-cache helpers for `/Users/cianmacandeisigh/dev/hmgcc`."""
from __future__ import annotations

from .allowlist import (
    ALLOWLIST_PATH,
    BRITISH_ISLES_PUBLIC_DOMAINS,
    OsintAllowlistError,
    is_allowed_osint_url,
    is_british_isles_public_url,
    load_osint_allowlist,
    validate_osint_url,
)
from .destinations import (
    DestinationKind,
    ResolvedDltDestination,
    build_hmgcc_pipeline,
    resolve_dlt_destination,
)
from .local_scrapes import (
    load_cached_records_or_default,
    resolve_local_scrape_cache_dir,
    use_local_scrapes_enabled,
)

__all__ = [
    "ALLOWLIST_PATH",
    "BRITISH_ISLES_PUBLIC_DOMAINS",
    "DestinationKind",
    "OsintAllowlistError",
    "ResolvedDltDestination",
    "build_hmgcc_pipeline",
    "is_allowed_osint_url",
    "is_british_isles_public_url",
    "load_cached_records_or_default",
    "load_osint_allowlist",
    "resolve_dlt_destination",
    "resolve_local_scrape_cache_dir",
    "use_local_scrapes_enabled",
    "validate_osint_url",
]
