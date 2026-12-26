"""Tests for CocoIndex 1.4 flows, DuckDB/MotherDuck SQL Dives & 5-Stage Dagster `Definitions`."""
from __future__ import annotations

import dagster as dg

from cocoindex_flows._shared.provenance import diff_pending_records
from cocoindex_flows.hmgcc import (
    HMGCC_CHALLENGES_FLOW_SPEC,
    HMGCC_DEFENCE_CYBER_OSINT_FLOW_SPEC,
    HMGCC_HARDWARE_FORENSICS_FLOW_SPEC,
    HMGCC_RESEARCH_CORPUS_FLOW_SPEC,
    HmgccCorpusChunkRow,
    hmgcc_app,
    prepare_hmgcc_indexable_records,
)
from cocoindex_flows.infrastructure import CODEBASE_FLOW_SPEC, codebase_indexing_app
from motherduck import (
    HMGCC_DIVES,
    DuckLakeStorageMode,
    execute_all_hmgcc_dives,
    resolve_storage_mode,
)
from orchestration.definitions import ALL_HMGCC_ASSET_CHECKS, ALL_HMGCC_ASSETS, defs
from orchestration.resources import all_resources


def test_cocoindex_14_flow_specs_provenance_diff_and_deterministic_embeddings() -> None:
    assert HmgccCorpusChunkRow.__coco_memo_type_id__ == "hmgcc.domain.HmgccCorpusChunkRow/v2"
    assert HMGCC_CHALLENGES_FLOW_SPEC.sensitivity_tier == "internal"
    assert HMGCC_HARDWARE_FORENSICS_FLOW_SPEC.sensitivity_tier == "internal"
    assert HMGCC_RESEARCH_CORPUS_FLOW_SPEC.sensitivity_tier == "internal"
    assert HMGCC_DEFENCE_CYBER_OSINT_FLOW_SPEC.sensitivity_tier == "public"
    assert CODEBASE_FLOW_SPEC.doc_kind == "source_code"
    _ = (hmgcc_app, codebase_indexing_app)

    records = prepare_hmgcc_indexable_records(include_embeddings=True)
    assert len(records) == 32  # 4 challenges + 8 hw forensics + 12 rolling window + 4 defence + 4 ncsc
    assert all(len(r["embedding"]) == 768 for r in records)

    prior = {records[0]["chunk_id"]: records[0]["field_provenance_hash"]}
    pending, skipped = diff_pending_records(
        records,
        prior,
        key_fn=lambda r: r["chunk_id"],
        hash_fn=lambda r: r["field_provenance_hash"],
    )
    assert len(skipped) == 1
    assert len(pending) == len(records) - 1


def test_motherduck_storage_router_and_three_federated_sql_dives() -> None:
    assert resolve_storage_mode(airgapped=True) == DuckLakeStorageMode.LOCAL_DUCKDB
    assert len(HMGCC_DIVES) == 3

    results = execute_all_hmgcc_dives()
    assert results["hardware_forensics"]["total_models"] == 12
    assert results["hardware_forensics"]["total_manufacturers"] == 5
    assert results["hardware_forensics"]["deliverable_asset_classes"] == 3
    assert results["hardware_forensics"]["quarantined_benchmark_classes"] == 1

    assert results["cocreation_portfolio"]["total_budget_gbp_ex_vat"] == 60000
    assert results["cocreation_portfolio"]["challenge_count"] == 4
    assert len(results["cocreation_portfolio"]["sprints"]) == 3

    assert results["geospatial_corridor"]["zero_pii_columns_verified"] is True
    assert len(results["geospatial_corridor"]["corridors"]) == 4


def test_dagster_five_stage_definitions_load_and_materialize_end_to_end() -> None:
    import importlib

    assert isinstance(defs, dg.Definitions)
    assert len(ALL_HMGCC_ASSETS) == 18
    assert len(ALL_HMGCC_ASSET_CHECKS) == 3

    result = dg.materialize(
        assets=[*ALL_HMGCC_ASSETS, *ALL_HMGCC_ASSET_CHECKS],
        resources=dict(all_resources),
    )
    assert result.success

    report = result.output_for_node("twelve_week_trl_readiness_report")
    assert report["current_trl"] == 4
    assert report["minimum_required_trl"] == 5
    assert report["target_12_week_trl"] == 6
    assert report["exceeds_minimum_trl"] is True
    assert report["all_deliverable_royalty_free"] is True
    assert report["airgap_status"] == "compliant"
    assert report["allow_cloud_egress"] is False
    assert report["total_sprint_budget_gbp"] == 60000

    for check_eval in result.get_asset_check_evaluations():
        assert check_eval.passed is True

    mod_0 = importlib.import_module("orchestration.defs.0_foundation")
    sensor_ctx = dg.build_sensor_context()
    first_eval = mod_0.hmgcc_corpus_change_sensor(sensor_ctx)
    assert len(first_eval.run_requests) == 1
    second_ctx = dg.build_sensor_context(cursor=first_eval.cursor)
    second_eval = mod_0.hmgcc_corpus_change_sensor(second_ctx)
    assert not second_eval.run_requests
