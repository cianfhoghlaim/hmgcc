"""UK Defence, Dstl, jHub, Cranfield Contracting & JSP/JDP Doctrine OSINT DLT Source (`dlt_sources.defence`)."""
from __future__ import annotations

from collections.abc import Iterator
from datetime import UTC, datetime
from typing import Any

import dlt

from ..common.allowlist import validate_osint_url
from ..common.local_scrapes import load_cached_records_or_default

UK_DEFENCE_DOCTRINE_RECORDS: tuple[dict[str, Any], ...] = (
    {
        "doc_id": "uk_mod_dstl_cocreation_partnership",
        "organisation": "HMGCC & Dstl Co-Creation (contracted via Cranfield University)",
        "series": "Co-Creation Commercial Framework",
        "title": "HMGCC & Dstl Co-Creation Agile Engineering Framework",
        "summary": "Joint HMGCC and Defence Science and Technology Laboratory collaborative prototyping vehicle funding 12-week Agile sprints via Cranfield University.",
        "source_url": "https://www.gov.uk/government/organisations/defence-science-and-technology-laboratory",
    },
    {
        "doc_id": "uk_jhub_defence_wargaming_modernisation",
        "organisation": "jHub — UK Defence Cyber & Specialist Operations Command",
        "series": "Defence Wargaming Modernisation",
        "title": "Modernising UK Defence Wargaming Data Capture & Evidence-Based AAR",
        "summary": "jHub & MoD initiative automating classified tabletop Kriegsspiel audio capture and decision attribution across 10-100 personnel.",
        "source_url": "https://cyberandspecialistoperationscommand.blog.gov.uk/2024/03/19/8-facts-to-level-up-your-knowledge-on-wargames/",
    },
    {
        "doc_id": "uk_mod_jsp_440_security_policy_framework",
        "organisation": "UK Ministry of Defence",
        "series": "JSP",
        "title": "Joint Service Publication (JSP) Defence Security & Assurance Collection",
        "summary": "UK MoD Joint Service Publications governing OFFICIAL protective marking, physical/wired enclave hygiene, and supply-chain assurance.",
        "source_url": "https://www.gov.uk/government/collections/jsp-",
    },
    {
        "doc_id": "uk_mod_jdp_joint_doctrine_wargaming",
        "organisation": "UK Ministry of Defence",
        "series": "JDP",
        "title": "Joint Doctrine Publication (JDP) Red/Blue Wargaming & ISTAR Decision Analysis",
        "summary": "UK Joint Doctrine series informing structured red-teaming, ISTAR adjudication, and post-exercise hypothesis testing.",
        "source_url": "https://www.gov.uk/government/collections/jdp-",
    },
)


def fetch_uk_defence_doctrine_records() -> list[dict[str, Any]]:
    def _defaults() -> list[dict[str, Any]]:
        now = datetime.now(UTC).isoformat()
        out: list[dict[str, Any]] = []
        for row in UK_DEFENCE_DOCTRINE_RECORDS:
            validate_osint_url(row["source_url"])
            out.append(
                {
                    **row,
                    "description": row["summary"],
                    "markdown_text": f"# {row['title']}\n\n**{row['organisation']}** ({row['series']})\n\n{row['summary']}",
                    "content_text": row["summary"],
                    "ingested_at": now,
                }
            )
        return out

    return load_cached_records_or_default("uk_defence_doctrine", _defaults)


@dlt.source(name="uk_defence_doctrine")
def uk_defence_doctrine_source():
    @dlt.resource(
        name="uk_defence_doctrine_publications",
        write_disposition="merge",
        primary_key=["doc_id"],
    )
    def uk_defence_doctrine_publications() -> Iterator[dict[str, Any]]:
        yield from fetch_uk_defence_doctrine_records()

    return (uk_defence_doctrine_publications,)


__all__ = [
    "UK_DEFENCE_DOCTRINE_RECORDS",
    "fetch_uk_defence_doctrine_records",
    "uk_defence_doctrine_source",
]
