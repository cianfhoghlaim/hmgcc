"""Stage 4 — Analytics & HMGCC OSS Exports: Bailo v2, Gaffer v2.3.2, Stroom OFFICIAL JSONL & DuckLake Dives."""
from __future__ import annotations

from typing import Any

import dagster as dg

from agents.tools.hmgcc_integrations import (
    BailoSourceDatasetAttestation,
    build_bailo_data_card_v2,
    build_bailo_model_card_v2,
    build_gaffer_pcb_topology_graph,
    build_stroom_audit_event,
    export_bailo_compliance_bundle,
    serialize_stroom_events_jsonl,
)
from motherduck import execute_all_hmgcc_dives


@dg.asset(
    group_name="4_analytics",
    description="Exports GCHQ Bailo v2 Model Card & Data Card compliance bundle with SHA-256 attestation.",
)
def bailo_v2_compliance_cards(
    synthetic_xray_cohort_manifest: dict[str, Any],
    typed_hardware_anomaly_extractions: dict[str, Any],
) -> dict[str, Any]:
    ds_id = synthetic_xray_cohort_manifest["dataset_id"]
    count = int(synthetic_xray_cohort_manifest["synthetic_scan_count"])
    att = BailoSourceDatasetAttestation(
        dataset_id=ds_id,
        license_tier="generated_royalty_free",
        deliverable_to_hmgcc=True,
        spdx_license="Apache-2.0",
        description="Beer-Lambert synthetic smartphone PCB & 4-class implant X-ray corpus.",
    )
    dc = build_bailo_data_card_v2(
        dataset_id=ds_id,
        name="HMGCC Counterfeit Phone Finder Royalty-Free Synthetic X-Ray Dataset",
        dataset_summary=att.description,
        record_count=count,
        current_trl=4,
        target_trl=6,
    )
    mc = build_bailo_model_card_v2(
        model_id="hmgcc-macro-topological-xray-verifier-v1",
        name="Physics-Guided Macro-Topological X-Ray Verification Engine",
        model_summary="Air-gapped smartphone make/model & covert implant X-ray verifier.",
        metrics={
            "make_model_accuracy": float(typed_hardware_anomaly_extractions["make_model_accuracy"]),
            "precision": float(typed_hardware_anomaly_extractions["precision"]),
            "recall": float(typed_hardware_anomaly_extractions["recall"]),
            "f1_score": float(typed_hardware_anomaly_extractions["f1_score"]),
        },
        current_trl=4,
        target_trl=6,
        minimum_required_trl=5,
        phone_models_covered=int(synthetic_xray_cohort_manifest["phone_model_count"]),
        manufacturers_covered=int(synthetic_xray_cohort_manifest["manufacturer_count"]),
        source_datasets=[att],
        deliverable_to_hmgcc=True,
    )
    return export_bailo_compliance_bundle(model_card=mc, data_cards=[dc])


@dg.asset(
    group_name="4_analytics",
    description="Builds GCHQ Gaffer Entity & Edge PCB component topology and implant graph payload.",
)
def gaffer_pcb_topology_graph_bundle(
    typed_hardware_anomaly_extractions: dict[str, Any],
) -> dict[str, Any]:
    ex = typed_hardware_anomaly_extractions["exemplar_device"]
    return build_gaffer_pcb_topology_graph(
        device_id=ex["device_id"],
        make=ex["make"],
        model=ex["model"],
        components=ex["components"],
        anomalies=ex["anomalies"],
    )


@dg.asset(
    group_name="4_analytics",
    description="Emits GCHQ Stroom event-logging:v4.2 OFFICIAL JSONL audit records for pipeline verification.",
)
def stroom_official_audit_log_stream(
    bailo_v2_compliance_cards: dict[str, Any],
    gaffer_pcb_topology_graph_bundle: dict[str, Any],
    airgap_enclave_posture: dict[str, Any],
) -> dict[str, Any]:
    evt = build_stroom_audit_event(
        event_type_id="DAGSTER_STAGE4_OSS_HANDOVER_EXPORT",
        description="Exported validated Bailo v2 bundle and Gaffer PCB graph in air-gapped enclave",
        classification="OFFICIAL",
        hitl_confirmed=True,
        data_fields={
            "bailoSha256": bailo_v2_compliance_cards["sha256Digest"],
            "gafferElements": len(gaffer_pcb_topology_graph_bundle["elements"]),
            "ncscStatus": airgap_enclave_posture["status"],
        },
    )
    return {
        "event_count": 1,
        "events": [evt],
        "jsonl": serialize_stroom_events_jsonl([evt]),
    }


@dg.asset(
    group_name="4_analytics",
    deps=[
        "dlt_hmgcc_cocreation_catalog",
        "dlt_hardware_forensics_ontology",
        "dlt_h3_freight_corridor_scores",
    ],
    description="Executes the 3 analytical DuckDB / DuckLake / MotherDuck SQL Dives offline.",
)
def motherduck_federated_dive_snapshots() -> dict[str, Any]:
    return execute_all_hmgcc_dives()


ANALYTICS_ASSETS = [
    bailo_v2_compliance_cards,
    gaffer_pcb_topology_graph_bundle,
    stroom_official_audit_log_stream,
    motherduck_federated_dive_snapshots,
]

__all__ = [
    "ANALYTICS_ASSETS",
    "bailo_v2_compliance_cards",
    "gaffer_pcb_topology_graph_bundle",
    "motherduck_federated_dive_snapshots",
    "stroom_official_audit_log_stream",
]
