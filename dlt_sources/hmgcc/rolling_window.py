"""HMGCC 12-week rolling-window publications DLT source (`dlt_sources.hmgcc.rolling_window`)."""
from __future__ import annotations

from collections.abc import Iterator
from datetime import UTC, datetime, timedelta
from typing import Any

import dlt

HMGCC_ROLLING_WINDOW_WEEKS = 12

HMGCC_PUBLICATIONS: tuple[str, ...] = (
    "Cabinet Papers",
    "Command Papers",
    "Treasury Minutes",
    "Treaty Series",
    "Statistical Bulletins",
    "Departmental Reports",
    "White Papers",
    "Green Papers",
    "Consultation Responses",
    "Bills (pre-legislative)",
    "Public Inquiries",
    "Select Committee Reports",
)


def _slugify(value: str) -> str:
    return value.lower().replace("(", "").replace(")", "").replace("-", "_").replace(" ", "_")


def build_hmgcc_rolling_window_rows(
    lookback_weeks: int = HMGCC_ROLLING_WINDOW_WEEKS,
) -> list[dict[str, Any]]:
    now = datetime.now(UTC)
    cutoff = now - timedelta(weeks=lookback_weeks)
    rows: list[dict[str, Any]] = []
    for pub in HMGCC_PUBLICATIONS:
        slug = _slugify(pub)
        summary = (
            f"HMGCC {lookback_weeks}-week rolling-window monitoring digest for UK {pub} "
            f"(cutoff {cutoff.date().isoformat()})."
        )
        rows.append(
            {
                "record_id": f"hmgcc_rw_{slug}_{lookback_weeks}w",
                "publication": pub,
                "title": f"HMGCC Rolling Window — {pub}",
                "summary": summary,
                "description": summary,
                "markdown_text": f"# {pub}\n\n{summary}",
                "content_text": summary,
                "source_url": "https://www.hmgcc.gov.uk/",
                "lookback_weeks": lookback_weeks,
                "fetched_at": now.isoformat(),
                "cutoff": cutoff.isoformat(),
                "tag": "hmgcc",
            }
        )
    return rows


async def fetch_hmgcc_rolling_window(
    lookback_weeks: int = HMGCC_ROLLING_WINDOW_WEEKS,
) -> list[dict[str, Any]]:
    return build_hmgcc_rolling_window_rows(lookback_weeks=lookback_weeks)


@dlt.source(name="hmgcc_rolling_window_source")
def hmgcc_rolling_window_source(lookback_weeks: int = HMGCC_ROLLING_WINDOW_WEEKS):
    @dlt.resource(
        name="hmgcc_rolling_window",
        write_disposition="merge",
        primary_key=["record_id"],
    )
    def hmgcc_rolling_window() -> Iterator[dict[str, Any]]:
        yield from build_hmgcc_rolling_window_rows(lookback_weeks=lookback_weeks)

    return (hmgcc_rolling_window,)


__all__ = [
    "HMGCC_PUBLICATIONS",
    "HMGCC_ROLLING_WINDOW_WEEKS",
    "build_hmgcc_rolling_window_rows",
    "fetch_hmgcc_rolling_window",
    "hmgcc_rolling_window_source",
]
