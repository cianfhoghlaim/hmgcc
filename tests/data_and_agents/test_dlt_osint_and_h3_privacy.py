"""Tests for standalone HMGCC DLT sources, OSINT allowlist compliance & H3 zero-PII guardrails."""
from __future__ import annotations

import ast
import asyncio
from pathlib import Path

import pytest

from dlt_sources._cross import hmgcc_cross_challenge_matrix_source
from dlt_sources._shared import JurisdictionPipelineBase
from dlt_sources.common import (
    DestinationKind,
    OsintAllowlistError,
    load_osint_allowlist,
    resolve_dlt_destination,
    use_local_scrapes_enabled,
    validate_osint_url,
)
from dlt_sources.cyber_oversight import ncsc_and_oversight_source
from dlt_sources.defence import uk_defence_doctrine_source
from dlt_sources.geospatial_forensics import (
    ENTITY_SCOPE_H3,
    CorridorRiskInputs,
    PrivacyBoundaryError,
    assert_h3_only_no_pii,
    compute_freight_corridor_risk_score,
    estimate_travel_minutes_haversine,
    hmgcc_freight_corridor_forensics_source,
)
from dlt_sources.hardware_forensics import (
    IMPLANT_SIGNATURE_TAXONOMY,
    REFERENCE_PHONE_TOPOLOGIES,
    hmgcc_counterfeit_phone_ontology_source,
)
from dlt_sources.hmgcc import (
    HMGCC_CHALLENGE_CATALOG,
    HMGCC_CLARIFICATION_INVARIANTS,
    HMGCC_PUBLICATIONS,
    HMGCC_TWELVE_WEEK_WORK_PACKAGES,
    HMGCC_UKRI_TRL_GATES,
    fetch_hmgcc_rolling_window,
    hmgcc_cocreation_catalog_source,
    hmgcc_rolling_window_source,
)


def test_osint_allowlist_accepts_british_isles_and_rejects_unallowlisted_urls() -> None:
    allowlist = load_osint_allowlist()
    assert len(allowlist) >= 20
    assert validate_osint_url("https://www.hmgcc.gov.uk/") == "https://www.hmgcc.gov.uk/"
    assert validate_osint_url("https://www.ncsc.gov.uk/") == "https://www.ncsc.gov.uk/"
    assert validate_osint_url("http://bailo:8080") == "http://bailo:8080"

    with pytest.raises(OsintAllowlistError):
        validate_osint_url("https://untrusted-foreign-scraper.example.com/feed")


def test_all_urls_in_dlt_sources_and_agents_comply_with_osint_allowlist() -> None:
    repo_root = Path(__file__).resolve().parents[2]
    allowlist = load_osint_allowlist()
    for folder in ("dlt_sources", "agents"):
        for py_file in (repo_root / folder).rglob("*.py"):
            if "tests" in py_file.parts:
                continue
            tree = ast.parse(py_file.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.Constant) and isinstance(node.value, str):
                    val = node.value
                    if val.startswith(("http://", "https://")) and val not in {"http://", "https://"}:
                        validate_osint_url(val, allowlist=allowlist)


def test_dlt_sources_hydrate_all_hmgcc_challenges_12_phones_5_oems_and_60k_budget() -> None:
    supervisor = JurisdictionPipelineBase()
    assert use_local_scrapes_enabled() is True
    dest = resolve_dlt_destination(airgapped=True)
    assert dest.kind == DestinationKind.DUCKDB
    assert dest.airgapped_local is True

    rw = asyncio.run(fetch_hmgcc_rolling_window())
    assert len(rw) == len(HMGCC_PUBLICATIONS) == 12
    assert supervisor.summarize_source(hmgcc_rolling_window_source()).total_rows == 12

    cat_summary = supervisor.summarize_source(hmgcc_cocreation_catalog_source())
    assert cat_summary.table_counts["hmgcc_cocreation_challenges"] == len(HMGCC_CHALLENGE_CATALOG) == 4
    assert cat_summary.table_counts["hmgcc_clarification_invariants"] == len(HMGCC_CLARIFICATION_INVARIANTS) == 6
    assert cat_summary.table_counts["hmgcc_ukri_trl_gates"] == len(HMGCC_UKRI_TRL_GATES) == 9
    assert cat_summary.table_counts["hmgcc_twelve_week_work_packages"] == len(HMGCC_TWELVE_WEEK_WORK_PACKAGES) == 6
    assert sum(wp["budget_allocation_gbp"] for wp in HMGCC_TWELVE_WEEK_WORK_PACKAGES) == 60000

    hw_src = hmgcc_counterfeit_phone_ontology_source()
    hw_summary = supervisor.summarize_source(hw_src)
    assert hw_summary.table_counts["counterfeit_phone_dataset_licensing"] == 4
    assert hw_summary.table_counts["hardware_implant_signature_taxonomy"] == len(IMPLANT_SIGNATURE_TAXONOMY) == 4
    assert hw_summary.table_counts["counterfeit_phone_reference_topologies"] == len(REFERENCE_PHONE_TOPOLOGIES) == 12
    assert len({r["manufacturer"] for r in REFERENCE_PHONE_TOPOLOGIES}) == 5
    assert {"flagship", "mid_range"} <= {r["device_tier"] for r in REFERENCE_PHONE_TOPOLOGIES}

    assert supervisor.summarize_source(uk_defence_doctrine_source()).total_rows == 4
    assert supervisor.summarize_source(ncsc_and_oversight_source()).total_rows == 4
    assert supervisor.summarize_source(hmgcc_cross_challenge_matrix_source()).total_rows == 4


def test_h3_freight_corridor_risk_scoring_enforces_zero_pii_guardrails() -> None:
    assert_h3_only_no_pii({"entity_scope": ENTITY_SCOPE_H3, "h3_res9": "89195d2a4afffff"})

    for bad_scope in ("INDIVIDUAL", "VEHICLE", "PARCEL_RECIPIENT", "ADDRESS", ""):
        with pytest.raises(PrivacyBoundaryError):
            assert_h3_only_no_pii({"entity_scope": bad_scope, "h3_res9": "89195d2a4afffff"})

    for bad_key in ("plate", "vrm", "anpr", "consignee_name", "imei", "nin", "ppsn", "delivery_address"):
        with pytest.raises(PrivacyBoundaryError):
            assert_h3_only_no_pii(
                {"entity_scope": ENTITY_SCOPE_H3, "h3_res9": "89195d2a4afffff", bad_key: "redacted"}
            )

    minutes = estimate_travel_minutes_haversine(52.8311, -1.3280, 52.9548, -1.1581)
    assert minutes > 0.0

    res = compute_freight_corridor_risk_score(
        CorridorRiskInputs(
            h3_res9="89195d2a4afffff",
            valid_ts="2026-12-26T12:00:00Z",
            jurisdiction="uk_eng",
            parcel_throughput_norm=0.9,
            electronics_anomaly_rate_norm=0.8,
            route_disruption_norm=0.6,
            temporal_shift_norm=0.75,
            inspection_lab_distance_minutes=minutes,
        )
    )
    assert res.entity_scope == ENTITY_SCOPE_H3
    assert 0.0 < res.expected_corridor_risk_score <= 1.0
    assert res.risk_band in {"LOW", "MODERATE", "HIGH", "CRITICAL"}
    assert len(list(hmgcc_freight_corridor_forensics_source().resources["h3_freight_corridor_risk_scores"])) == 4
