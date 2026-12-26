"""Stage 1 — Ingestion: DLT hydration of HMGCC challenges, hardware forensics, defence, cyber & H3 corridors."""
from __future__ import annotations

from typing import Any

import dagster as dg

from dlt_sources._shared.pipeline_base import JurisdictionPipelineBase
from dlt_sources.cyber_oversight import ncsc_and_oversight_source
from dlt_sources.defence import uk_defence_doctrine_source
from dlt_sources.geospatial_forensics import hmgcc_freight_corridor_forensics_source
from dlt_sources.hardware_forensics import hmgcc_counterfeit_phone_ontology_source
from dlt_sources.hmgcc import hmgcc_cocreation_catalog_source

_supervisor = JurisdictionPipelineBase()


@dg.asset(
    group_name="1_ingestion",
    deps=["osint_allowlist_manifest"],
    description="Hydrates HMGCC Co-Creation challenges, 114-Q&A invariants, UKRI TRL 1-9 gates & W1-W12 milestones.",
)
def dlt_hmgcc_cocreation_catalog() -> dict[str, Any]:
    src = hmgcc_cocreation_catalog_source()
    summary = _supervisor.summarize_source(src)
    return {
        "table_counts": summary.table_counts,
        "total_rows": summary.total_rows,
        "challenges": list(src.resources["hmgcc_cocreation_challenges"]),
        "work_packages": list(src.resources["hmgcc_twelve_week_work_packages"]),
    }


@dg.asset(
    group_name="1_ingestion",
    deps=["osint_allowlist_manifest"],
    description="Hydrates 12-phone/5-OEM topologies, deliverable_to_hmgcc IP firewall, and 4-class implant signatures.",
)
def dlt_hardware_forensics_ontology() -> dict[str, Any]:
    src = hmgcc_counterfeit_phone_ontology_source()
    summary = _supervisor.summarize_source(src)
    return {
        "table_counts": summary.table_counts,
        "total_rows": summary.total_rows,
        "licensing": list(src.resources["counterfeit_phone_dataset_licensing"]),
        "topologies": list(src.resources["counterfeit_phone_reference_topologies"]),
        "signatures": list(src.resources["hardware_implant_signature_taxonomy"]),
    }


@dg.asset(
    group_name="1_ingestion",
    deps=["osint_allowlist_manifest"],
    description="Hydrates allowlisted UK MoD, Dstl, jHub & JSP/JDP doctrine records.",
)
def dlt_uk_defence_doctrine() -> dict[str, Any]:
    src = uk_defence_doctrine_source()
    summary = _supervisor.summarize_source(src)
    return {
        "table_counts": summary.table_counts,
        "rows": list(src.resources["uk_defence_doctrine_publications"]),
    }


@dg.asset(
    group_name="1_ingestion",
    deps=["osint_allowlist_manifest"],
    description="Hydrates NCSC Device Security Guidance & UK ISC/IPCO/IPT statutory oversight metadata.",
)
def dlt_ncsc_cyber_oversight() -> dict[str, Any]:
    src = ncsc_and_oversight_source()
    summary = _supervisor.summarize_source(src)
    return {
        "table_counts": summary.table_counts,
        "rows": list(src.resources["ncsc_and_oversight_advisories"]),
    }


@dg.asset(
    group_name="1_ingestion",
    deps=["osint_allowlist_manifest"],
    description="Hydrates zero-PII H3 resolution-9 UK freight & mail-sorting corridor screening scores.",
)
def dlt_h3_freight_corridor_scores() -> dict[str, Any]:
    src = hmgcc_freight_corridor_forensics_source()
    summary = _supervisor.summarize_source(src)
    return {
        "table_counts": summary.table_counts,
        "rows": list(src.resources["h3_freight_corridor_risk_scores"]),
    }


INGESTION_ASSETS = [
    dlt_hmgcc_cocreation_catalog,
    dlt_hardware_forensics_ontology,
    dlt_uk_defence_doctrine,
    dlt_ncsc_cyber_oversight,
    dlt_h3_freight_corridor_scores,
]

__all__ = [
    "INGESTION_ASSETS",
    "dlt_h3_freight_corridor_scores",
    "dlt_hardware_forensics_ontology",
    "dlt_hmgcc_cocreation_catalog",
    "dlt_ncsc_cyber_oversight",
    "dlt_uk_defence_doctrine",
]
