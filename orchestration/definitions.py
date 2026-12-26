"""Canonical Dagster 1.13+ `Definitions` for the 5-Stage Standalone HMGCC Platform (`orchestration.definitions`).

Assembles all 6 horizontal layers:
- `0_foundation`: OSINT allowlist, NCSC wired air-gap compliance & SHA-256 corpus sensor
- `1_ingestion`: DLT sources (HMGCC challenges, hardware forensics, defence, NCSC/oversight, H3 corridors)
- `2_extraction`: Beer-Lambert synthetic X-ray cohort, typed BAML anomaly extractions & wargaming audio
- `3_indexing`: CocoIndex 1.4 hybrid vector + BM25 FTS chunk indices
- `4_analytics`: Bailo v2 cards, Gaffer PCB topology graphs, Stroom OFFICIAL JSONL & DuckLake Dives
- `5_agent_ops`: 12-week TRL readiness report + royalty-free IP, TRL >= 5, and zero-egress `@asset_check`s
"""
from __future__ import annotations

import importlib

import dagster as dg

from .resources import all_resources

_mod_0 = importlib.import_module("orchestration.defs.0_foundation")
_mod_1 = importlib.import_module("orchestration.defs.1_ingestion")
_mod_2 = importlib.import_module("orchestration.defs.2_extraction")
_mod_3 = importlib.import_module("orchestration.defs.3_indexing")
_mod_4 = importlib.import_module("orchestration.defs.4_analytics")
_mod_5 = importlib.import_module("orchestration.defs.5_agent_ops")

ALL_HMGCC_ASSETS = [
    *_mod_0.FOUNDATION_ASSETS,
    *_mod_1.INGESTION_ASSETS,
    *_mod_2.EXTRACTION_ASSETS,
    *_mod_3.INDEXING_ASSETS,
    *_mod_4.ANALYTICS_ASSETS,
    *_mod_5.AGENT_OPS_ASSETS,
]

ALL_HMGCC_ASSET_CHECKS = [
    *_mod_5.AGENT_OPS_CHECKS,
]

hmgcc_five_stage_pipeline_job = dg.define_asset_job(
    name="hmgcc_five_stage_pipeline_job",
    description="End-to-end offline execution of Foundation -> DLT Ingestion -> Extraction -> CocoIndex -> Analytics & OSS Handover.",
    selection=dg.AssetSelection.all(),
)

hmgcc_airgap_verification_job = dg.define_asset_job(
    name="hmgcc_airgap_verification_job",
    description="Fast air-gap posture, Bailo IP firewall, and 12-week TRL >= 5 gate verification job.",
    selection=dg.AssetSelection.groups("0_foundation", "4_analytics", "5_agent_ops"),
)

hmgcc_daily_offline_reindex_schedule = dg.ScheduleDefinition(
    name="hmgcc_daily_offline_reindex_schedule",
    job=hmgcc_five_stage_pipeline_job,
    cron_schedule="0 3 * * *",
    default_status=dg.DefaultScheduleStatus.STOPPED,
)

defs = dg.Definitions(
    assets=ALL_HMGCC_ASSETS,
    asset_checks=ALL_HMGCC_ASSET_CHECKS,
    jobs=[hmgcc_five_stage_pipeline_job, hmgcc_airgap_verification_job],
    schedules=[hmgcc_daily_offline_reindex_schedule],
    sensors=[*_mod_0.FOUNDATION_SENSORS],
    resources=dict(all_resources),
)

__all__ = [
    "ALL_HMGCC_ASSETS",
    "ALL_HMGCC_ASSET_CHECKS",
    "defs",
    "hmgcc_airgap_verification_job",
    "hmgcc_daily_offline_reindex_schedule",
    "hmgcc_five_stage_pipeline_job",
]
