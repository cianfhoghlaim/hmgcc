"""Shared base classes for British Isles jurisdiction & domain DLT pipelines."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ..common.allowlist import validate_osint_url
from ..common.local_scrapes import use_local_scrapes_enabled


@dataclass(frozen=True)
class PipelineRunSummary:
    domain: str
    jurisdiction: str
    table_counts: dict[str, int]
    offline_mode: bool

    @property
    def total_rows(self) -> int:
        return sum(self.table_counts.values())


class JurisdictionPipelineBase:
    """Base supervisor validating OSINT URLs and summarizing offline DLT source hydration."""

    domain: str = "hmgcc"
    jurisdiction: str = "uk"

    def validate_records(self, rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
        for row in rows:
            url = row.get("source_url") or row.get("official_portal_url")
            if isinstance(url, str) and url.startswith(("http://", "https://")):
                validate_osint_url(url)
        return rows

    def summarize_source(self, dlt_source_obj: Any) -> PipelineRunSummary:
        counts: dict[str, int] = {}
        resources = getattr(dlt_source_obj, "resources", {})
        for name, res in resources.items():
            rows = list(res)
            self.validate_records(rows)
            counts[name] = len(rows)
        return PipelineRunSummary(
            domain=self.domain,
            jurisdiction=self.jurisdiction,
            table_counts=counts,
            offline_mode=use_local_scrapes_enabled(),
        )


__all__ = ["JurisdictionPipelineBase", "PipelineRunSummary"]
