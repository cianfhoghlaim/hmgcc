"""NCSC Device Security Guidance & UK Statutory Oversight (ISC / IPCO / IPT) OSINT DLT Source."""
from __future__ import annotations

from collections.abc import Iterator
from datetime import UTC, datetime
from typing import Any

import dlt

from ..common.allowlist import validate_osint_url
from ..common.local_scrapes import load_cached_records_or_default

NCSC_AND_OVERSIGHT_RECORDS: tuple[dict[str, Any], ...] = (
    {
        "advisory_id": "ncsc_device_security_guidance_packs_2025",
        "body": "National Cyber Security Centre (NCSC)",
        "category": "device_security_guidance",
        "title": "NCSC Device Security Guidance Configuration Packs (Windows 11, Ubuntu, ChromeOS, macOS)",
        "summary": "Official Crown Copyright Apache-2.0 MDM/AppLocker/LUKS2/BitLocker configuration baselines for air-gapped & high-assurance workstations.",
        "source_url": "https://www.ncsc.gov.uk/collection/device-security-guidance/platform-guides",
    },
    {
        "advisory_id": "ncsc_npsa_secure_innovation_supply_chain",
        "body": "NCSC & NPSA",
        "category": "trusted_research_supply_chain",
        "title": "NCSC & NPSA Trusted Research, Secure Innovation & NS&I Act Supply-Chain Guidance",
        "summary": "Protective security measures referenced in HMGCC Co-Creation briefs for early-stage technology providers and hardware supply chains.",
        "source_url": "https://www.ncsc.gov.uk/",
    },
    {
        "advisory_id": "uk_isc_annual_oversight_reports",
        "body": "Intelligence and Security Committee of Parliament (ISC)",
        "category": "statutory_oversight",
        "title": "UK Parliament ISC Annual Statutory Oversight Reports",
        "summary": "Parliamentary oversight reports covering UK intelligence community engineering, cyber resilience, and emerging AI governance.",
        "source_url": "https://isc.independent.gov.uk/annual-reports",
    },
    {
        "advisory_id": "uk_ipco_and_ipt_statutory_decisions",
        "body": "Investigatory Powers Commissioner's Office (IPCO)",
        "category": "statutory_oversight",
        "title": "IPCO Annual Inspection Reports & Investigatory Powers Safeguards",
        "summary": "Statutory audit and human-in-the-loop compliance safeguards aligned with Stroom OFFICIAL event-logging auditability.",
        "source_url": "https://www.ipco.org.uk/reports",
    },
)


def fetch_ncsc_and_oversight_records() -> list[dict[str, Any]]:
    def _defaults() -> list[dict[str, Any]]:
        now = datetime.now(UTC).isoformat()
        out: list[dict[str, Any]] = []
        for row in NCSC_AND_OVERSIGHT_RECORDS:
            validate_osint_url(row["source_url"])
            out.append(
                {
                    **row,
                    "description": row["summary"],
                    "markdown_text": f"# {row['title']}\n\n**{row['body']}**\n\n{row['summary']}",
                    "content_text": row["summary"],
                    "ingested_at": now,
                }
            )
        return out

    return load_cached_records_or_default("ncsc_and_oversight", _defaults)


@dlt.source(name="ncsc_and_oversight")
def ncsc_and_oversight_source():
    @dlt.resource(
        name="ncsc_and_oversight_advisories",
        write_disposition="merge",
        primary_key=["advisory_id"],
    )
    def ncsc_and_oversight_advisories() -> Iterator[dict[str, Any]]:
        yield from fetch_ncsc_and_oversight_records()

    return (ncsc_and_oversight_advisories,)


__all__ = [
    "NCSC_AND_OVERSIGHT_RECORDS",
    "fetch_ncsc_and_oversight_records",
    "ncsc_and_oversight_source",
]
