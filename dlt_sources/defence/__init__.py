"""UK Defence & Dstl OSINT DLT sources (`dlt_sources.defence`)."""
from __future__ import annotations

from .uk_defence_doctrine import (
    UK_DEFENCE_DOCTRINE_RECORDS,
    fetch_uk_defence_doctrine_records,
    uk_defence_doctrine_source,
)

__all__ = [
    "UK_DEFENCE_DOCTRINE_RECORDS",
    "fetch_uk_defence_doctrine_records",
    "uk_defence_doctrine_source",
]
