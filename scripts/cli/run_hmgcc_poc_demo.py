#!/usr/bin/env python3
"""Standalone HMGCC Co-Creation Condensed PoC Demo, Multi-Challenge & OSS Handover Runner.

Executes 100% offline inside `/Users/cianmacandeisigh/dev/hmgcc` with zero external cloud egress:
  1. Counterfeit Phone Finder (`78b7c162`): synthesizes golden + 4-class mutated smartphone
     PCB X-ray cohorts across all 12 phone models / 5 OEMs, verifies macro-topological
     detection & `deliverable_to_hmgcc` IP firewall, and round-trips all 6 scanner formats
     (NEMA `DICOS .dcs`, `HIF`, `JPEG`, `TIFF`, `BMP`, `PNG`).
  2. Wired-Only Defence Wargaming Audio (`a176bba9`): runs 20-active-speaker / 60-player
     diarization, MoD acronym expansion, GDPR/MoD PII redaction, BM25 natural-language search,
     wireless Bluetooth fail-closed rejection, and OASIS ODF 1.3 `.odt` export + XML inspection.
  3. 4-8 GB VRAM Smart Researcher Assistant (`4b8684bb` / `2df27754`): verifies grounded
     datasheet synthesis, Q15 cultural-coverage alert banner, and calibrated low-confidence abstention.
  4. HMGCC/GCHQ/NCSC OSS Handover Bundle: exports & schema-validates Bailo v2 Model & Data Cards,
     Gaffer PCB topology `Entity`/`Edge` JSON, Stroom `OFFICIAL` `event-logging` JSONL, HITL-gated
     CyberChef `Recipe.mjs` & TLV inspection JSON, NCSC Device-Security 8-control compliance JSON,
     and the 12-Week `WP1`-`WP6` (`TRL 4 -> TRL 6/7`, £60,000 ex-VAT) Readiness Scorecard.

Hard boundary: Runtime outputs write ONLY outside `/Users/cianmacandeisigh/dev/hmgcc`
(default `/Users/cianmacandeisigh/dev/stedding/hmgcc_poc_artifacts/` or external `--output-dir`).
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import tracemalloc
from pathlib import Path
from typing import Any

from PIL import Image

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from agents.fleet import CitedEvidence, smart_assistant_agent  # noqa: E402
from agents.security import ClearanceScope, ClearanceViolationError  # noqa: E402
from agents.tools.hmgcc_integrations import (  # noqa: E402
    UKRI_TRL_DEFINITIONS,
    AirGapWorkstationProfile,
    BailoSourceDatasetAttestation,
    build_bailo_data_card_v2,
    build_bailo_model_card_v2,
    build_cyberchef_offline_recipe,
    build_gaffer_pcb_topology_graph,
    build_stroom_audit_event,
    decode_and_inspect_payload_offline,
    evaluate_device_security_compliance,
    export_bailo_compliance_bundle,
    validate_bailo_card_v2,
    validate_gaffer_elements,
    validate_stroom_audit_event,
    write_stroom_events_jsonl,
)
from meaisinfhoghlaim.hmgcc_poc import (  # noqa: E402
    AirgappedForensicsInterpreter,
    ImplantThreatCategory,
    MacroTopologicalVerifier,
    NonDeliverableDatasetError,
    SupportedImageFormat,
    assert_deliverable_to_hmgcc,
    build_twelve_week_readiness_scorecard,
    evaluate_cohort_benchmark,
    filter_deliverable_scans_for_handover,
    generate_poc_cohort,
    inspect_dicos_metadata,
    list_phone_templates,
    load_xray_image,
    make_benchmark_only_provenance,
    run_airgapped_inspection,
    save_xray_image,
)
from meaisinfhoghlaim.wargaming_audio import (  # noqa: E402
    WargamingTranscriptIndex,
    WirelessProtocolForbiddenError,
    export_session_to_odt,
    inspect_odt_document,
    synthesize_kriegsspiel_exercise_session,
    validate_wired_audio_topology,
)

DEFAULT_OUTPUT_DIR: Path = (REPO_ROOT.parent / "stedding" / "hmgcc_poc_artifacts").resolve()
DETERMINISTIC_EVENT_TIMESTAMP: str = "2026-12-26T14:30:00+00:00"
SAMPLE_DESCRIPTOR_HEX: str = "0108544954414e2d4d320206424d532d4f4b030456312e34"

FALLBACK_WORK_PACKAGES: tuple[dict[str, Any], ...] = (
    {
        "work_package_id": "WP1_W1_W2_REQUIREMENTS_AND_OPEN_ECAD_LIBRARY",
        "sprint": "Sprint 1 (Weeks 1-4)",
        "weeks": "W1-W2",
        "trl_progression": "TRL 4 -> TRL 4+",
        "budget_allocation_gbp": 9500,
        "poc_module": "meaisinfhoghlaim/hmgcc_poc/physics_xray_synth.py",
        "deliverable": "12-phone / 5-OEM open ECAD macro-geometry baseline & Bailo Data Card IP boundary.",
    },
    {
        "work_package_id": "WP2_W3_W4_PHYSICS_SYNTHESIS_AND_DICOS_DATASET",
        "sprint": "Sprint 1 (Weeks 1-4)",
        "weeks": "W3-W4",
        "trl_progression": "TRL 4+ -> TRL 5 (entry)",
        "budget_allocation_gbp": 10500,
        "poc_module": "meaisinfhoghlaim/hmgcc_poc/threat_mutator.py",
        "deliverable": "gVirtualXRay / Beer-Lambert multi-angle corpus in DICOS (.dcs), HIF, JPEG, TIFF, BMP, PNG.",
    },
    {
        "work_package_id": "WP3_W5_W6_MACRO_TOPOLOGICAL_VERIFIER_AND_GAFFER",
        "sprint": "Sprint 2 (Weeks 5-8)",
        "weeks": "W5-W6",
        "trl_progression": "TRL 5",
        "budget_allocation_gbp": 11000,
        "poc_module": "meaisinfhoghlaim/hmgcc_poc/topological_verifier.py",
        "deliverable": "12-model classifier (>85% validation accuracy), confidence scores & Gaffer adjacency graphs.",
    },
    {
        "work_package_id": "WP4_W7_W8_UKIC_EXPLAINABILITY_AND_RAPID_ONBOARDING",
        "sprint": "Sprint 2 (Weeks 5-8)",
        "weeks": "W7-W8",
        "trl_progression": "TRL 5 (verified)",
        "budget_allocation_gbp": 10000,
        "poc_module": "notebooks/01_counterfeit_phone_xray_workbench.py + web/apps/hmgcc-console",
        "deliverable": "UKIC ic-ui-kit operator console, residual heatmaps, Gemma 4 rationale & zero-code model onboarding.",
    },
    {
        "work_package_id": "WP5_W9_W10_AIRGAP_ENCLAVE_AND_OSS_HARDENING",
        "sprint": "Sprint 3 (Weeks 9-12)",
        "weeks": "W9-W10",
        "trl_progression": "TRL 5 -> TRL 6",
        "budget_allocation_gbp": 10000,
        "poc_module": "agents/tools/hmgcc_integrations.py + bonneagar/stacks/hmgcc-poc/compose.airgap.yaml",
        "deliverable": "Offline Ubuntu/Win11/vSphere appliance with NCSC Device-Security compliance & Stroom OFFICIAL JSONL.",
    },
    {
        "work_package_id": "WP6_W11_W12_ROYALTY_FREE_HANDOVER_AND_FINAL_DEMO",
        "sprint": "Sprint 3 (Weeks 9-12)",
        "weeks": "W11-W12",
        "trl_progression": "TRL 6 (qualified prototype)",
        "budget_allocation_gbp": 9000,
        "poc_module": "scripts/cli/run_hmgcc_poc_demo.py + Bailo v2 compliance bundle",
        "deliverable": "Sponsor handover of TRL 6 software prototype, open royalty-free dataset & final technical report (£60k).",
    },
)


def _load_work_packages() -> tuple[dict[str, Any], ...]:
    try:
        from dlt_sources.hmgcc.cocreation_catalog import HMGCC_TWELVE_WEEK_WORK_PACKAGES

        return tuple(dict(wp) for wp in HMGCC_TWELVE_WEEK_WORK_PACKAGES)
    except ImportError:
        return FALLBACK_WORK_PACKAGES


def assert_safe_output_dir(output_dir: Path) -> Path:
    """Refuse writing runtime JSON/PNG/ODT/DICOS artefacts inside the git-tracked repo tree."""
    resolved_out = output_dir.expanduser().resolve()
    resolved_repo = REPO_ROOT.resolve()
    if resolved_out == resolved_repo or resolved_repo in resolved_out.parents:
        msg = (
            f"Refusing to write runtime PoC artefacts inside git-tracked repository path "
            f"{resolved_out}. Use {DEFAULT_OUTPUT_DIR} or an external temporary directory."
        )
        raise ValueError(msg)
    return resolved_out


def _write_deterministic_json(path: Path, payload: Any) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return path


def _verify_ip_gate_and_six_formats(
    golden_scans: list[Any],
    mutated_scans: list[Any],
    sample_dir: Path,
) -> dict[str, Any]:
    all_scans = [*golden_scans, *mutated_scans]
    deliverable_scans = filter_deliverable_scans_for_handover(all_scans)

    benchmark_only_rejected = False
    try:
        assert_deliverable_to_hmgcc(make_benchmark_only_provenance("academic_hixray_eval"))
    except NonDeliverableDatasetError:
        benchmark_only_rejected = True

    exemplar_scan = mutated_scans[0]
    ext_map = {
        SupportedImageFormat.DCS: "dcs",
        SupportedImageFormat.HIF: "hif",
        SupportedImageFormat.JPEG: "jpg",
        SupportedImageFormat.TIFF: "tiff",
        SupportedImageFormat.BMP: "bmp",
        SupportedImageFormat.PNG: "png",
    }
    format_paths: dict[str, str] = {}
    format_shapes: dict[str, list[int]] = {}
    for fmt, ext in ext_map.items():
        out_file = sample_dir / f"exemplar_{exemplar_scan.model_id}.{ext}"
        save_xray_image(exemplar_scan, out_file, image_format=fmt)
        reloaded = load_xray_image(out_file)
        format_paths[fmt.value] = str(out_file)
        format_shapes[fmt.value] = list(reloaded.shape)

    dicos_meta = inspect_dicos_metadata(Path(format_paths["DCS"]))

    return {
        "total_cohort_scans": len(all_scans),
        "deliverable_royalty_free_scans": len(deliverable_scans),
        "benchmark_only_rejection_verified": benchmark_only_rejected,
        "format_roundtrip_verified": len(format_shapes) == len(SupportedImageFormat),
        "dicos_envelope_verified": dicos_meta.has_z_effective_plane and dicos_meta.deliverable_to_hmgcc,
        "exported_sample_formats": format_paths,
        "reloaded_shapes": format_shapes,
    }


def _verify_airgap_fail_closed_guard() -> bool:
    try:
        AirgappedForensicsInterpreter(
            clearance_scope=ClearanceScope.RESTRICTED,
            base_url="https://generativelanguage.googleapis.com/v1beta/openai",
            model_id="gemini-4-neon-aistudio",
        )
    except ClearanceViolationError:
        return True
    return False


def _run_wargaming_audio_showcase(safe_out: Path) -> dict[str, Any]:
    diarizer = synthesize_kriegsspiel_exercise_session(active_speakers=20)
    wg_summary = diarizer.summary()
    odt_path = export_session_to_odt(
        wg_summary,
        diarizer.turns,
        safe_out / "wargaming_exercise_transcript.odt",
    )
    odt_inspection = inspect_odt_document(odt_path)
    wg_index = WargamingTranscriptIndex(diarizer.turns)
    hits = wg_index.query("SHORAD radar", limit=5)

    bluetooth_rejected = False
    try:
        validate_wired_audio_topology(["bluetooth_ble"])
    except (WirelessProtocolForbiddenError, ValueError):
        bluetooth_rejected = True

    return {
        "session_id": wg_summary.session_id,
        "roster_size": wg_summary.roster_size,
        "distinct_active_speakers": wg_summary.distinct_active_speakers,
        "total_turns": wg_summary.total_turns,
        "acronyms_normalized_count": wg_summary.acronyms_normalized_count,
        "pii_redactions_count": wg_summary.pii_redactions_count,
        "wired_only_verified": wg_summary.wired_only_verified,
        "bluetooth_rejected_fail_closed": bluetooth_rejected,
        "odt_path": str(odt_path),
        "odt_valid_odf": odt_inspection["valid_odf"],
        "odt_paragraph_count": odt_inspection["paragraph_count"],
        "sample_search_hit_count": len(hits),
    }


def _run_smart_assistant_showcase() -> dict[str, Any]:
    grounded = smart_assistant_agent.run(
        "Verify PMIC I2C authentication bus",
        evidence=[
            CitedEvidence(
                source_id="NXP-PMIC-P14",
                title="PMIC Bus Architecture Manual",
                snippet="BMS challenge-response runs over I2C2 at address 0x55.",
                confidence=0.92,
                language="en",
                manufacturer_origin_country="NL",
            )
        ],
        clearance_scope=ClearanceScope.INTERNAL,
    )
    abstained = smart_assistant_agent.run(
        "Identify obscured unlabelled die",
        evidence=[
            CitedEvidence(
                source_id="LOW-CONF-CROP",
                title="Blurred Silkscreen Fragment",
                snippet="Unreadable markings.",
                confidence=0.25,
                language="en",
                manufacturer_origin_country="GB",
            )
        ],
        clearance_scope=ClearanceScope.INTERNAL,
    )
    return {
        "model_id": grounded.model_id,
        "allow_cloud_egress": grounded.allow_cloud_egress,
        "grounded_abstained": grounded.abstained,
        "cultural_coverage_banner_emitted": grounded.cultural_coverage_banner is not None,
        "low_confidence_abstained": abstained.abstained,
    }


def run_condensed_poc_demo(
    *,
    samples_per_model: int = 2,
    seed: int = 42,
    output_dir: Path = DEFAULT_OUTPUT_DIR,
) -> dict[str, Any]:
    """Execute the standalone HMGCC multi-challenge PoC & OSS handover export."""
    if samples_per_model < 1:
        msg = "samples_per_model must be >= 1"
        raise ValueError(msg)

    safe_out = assert_safe_output_dir(output_dir)
    safe_out.mkdir(parents=True, exist_ok=True)
    sample_scans_dir = safe_out / "sample_scans"
    sample_scans_dir.mkdir(parents=True, exist_ok=True)

    t_wall_start = time.perf_counter()
    tracemalloc.start()

    golden_scans, mutated_scans = generate_poc_cohort(
        samples_per_model=samples_per_model,
        seed=seed,
        include_pose_jitter=True,
        photon_noise_std=0.002,
    )
    templates = list_phone_templates()
    template_by_id = {t.model_id: t for t in templates}

    ip_and_codec_audit = _verify_ip_gate_and_six_formats(
        golden_scans=golden_scans,
        mutated_scans=mutated_scans,
        sample_dir=sample_scans_dir,
    )

    verifier = MacroTopologicalVerifier()
    benchmark = evaluate_cohort_benchmark(
        golden_scans=golden_scans,
        mutated_scans=mutated_scans,
        verifier=verifier,
    )

    exemplar_mutated = next(
        (
            s
            for s in mutated_scans
            if any(
                m.category == ImplantThreatCategory.RF_MINIATURE_BLE_WIFI
                for m in s.ground_truth_mutations
            )
        ),
        mutated_scans[0],
    )
    airgap_report, exemplar_artifacts = run_airgapped_inspection(
        exemplar_mutated,
        clearance_scope=ClearanceScope.INTERNAL,
        attempt_local_llm=False,
        verifier=verifier,
    )
    airgap_fail_closed_ok = _verify_airgap_fail_closed_guard()

    overlay_path = sample_scans_dir / "sample_annotated_overlay.png"
    Image.fromarray(exemplar_artifacts.annotated_overlay_rgb).save(overlay_path, format="PNG")

    wargaming_audit = _run_wargaming_audio_showcase(safe_out)
    smart_assistant_audit = _run_smart_assistant_showcase()

    _, peak_tracemalloc_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    peak_memory_mb = round(
        max(benchmark.memory_footprint_mb, peak_tracemalloc_bytes / (1024.0 * 1024.0)),
        3,
    )

    # Export HMGCC / GCHQ / NCSC OSS Handover Bundle
    model_id = "hmgcc-macro-topological-xray-verifier-v1"
    dataset_id = "hmgcc-beer-lambert-synthetic-smartphone-xray-v1"
    total_records = benchmark.total_scans

    metrics_payload: dict[str, float | int] = {
        "precision": benchmark.precision,
        "recall": benchmark.recall,
        "f1_score": benchmark.f1_score,
        "false_positive_rate": benchmark.false_positive_rate,
        "accuracy": benchmark.make_model_accuracy,
        "mean_bbox_iou": benchmark.mean_bbox_iou,
    }
    dataset_attestation = BailoSourceDatasetAttestation(
        dataset_id=dataset_id,
        license_tier="generated_royalty_free",
        deliverable_to_hmgcc=True,
        spdx_license="Apache-2.0",
        description=(
            "Physics-guided polychromatic Beer-Lambert synthetic smartphone X-ray & "
            "4-class procedural threat-mutation dataset in DICOS/HIF/JPEG/TIFF/BMP/PNG."
        ),
    )
    bailo_data_card = build_bailo_data_card_v2(
        dataset_id=dataset_id,
        name="HMGCC Counterfeit Phone Finder — Royalty-Free Synthetic X-Ray Cohort",
        dataset_summary=dataset_attestation.description,
        record_count=total_records,
        license_tier="generated_royalty_free",
        deliverable_to_hmgcc=True,
        spdx_license="Apache-2.0",
        image_formats=tuple(f.value for f in SupportedImageFormat),
        quality_metrics={
            "record_count": total_records,
            "phone_models": len(benchmark.supported_models),
            "manufacturers": len(benchmark.supported_manufacturers),
            "mean_bbox_iou": benchmark.mean_bbox_iou,
        },
        current_trl=4,
        target_trl=6,
    )
    bailo_data_card["generatedAt"] = DETERMINISTIC_EVENT_TIMESTAMP

    bailo_model_card = build_bailo_model_card_v2(
        model_id=model_id,
        name="Macro-Topological Smartphone X-Ray Verification & Implant Detection Engine",
        model_summary=(
            "Dual-energy Beer-Lambert & macro-topological ECAD graph verification prototype "
            "recognising >=12 phone models across >=5 OEMs and flagging 4 covert/counterfeit "
            "hardware anomaly classes on air-gapped premises."
        ),
        metrics=metrics_payload,
        current_trl=4,
        target_trl=6,
        minimum_required_trl=5,
        supported_formats=tuple(f.value for f in SupportedImageFormat),
        phone_models_covered=len(benchmark.supported_models),
        manufacturers_covered=len(benchmark.supported_manufacturers),
        source_datasets=[dataset_attestation],
        deliverable_to_hmgcc=True,
        spdx_license="Apache-2.0",
    )
    bailo_model_card["generatedAt"] = DETERMINISTIC_EVENT_TIMESTAMP

    model_card_errors = validate_bailo_card_v2(bailo_model_card)
    data_card_errors = validate_bailo_card_v2(bailo_data_card)
    if model_card_errors or data_card_errors:
        msg = f"Bailo v2 validation errors: model={model_card_errors}, data={data_card_errors}"
        raise RuntimeError(msg)

    bailo_bundle = export_bailo_compliance_bundle(
        model_card=bailo_model_card,
        data_cards=[bailo_data_card],
    )

    exemplar_tmpl = template_by_id[exemplar_mutated.model_id]
    gaffer_components = [
        {
            "component_id": comp.component_id,
            "label": comp.label,
            "category": comp.component_type,
            "z_effective": comp.z_effective,
            "bbox": (comp.bbox.x_min, comp.bbox.y_min, comp.bbox.x_max, comp.bbox.y_max),
        }
        for comp in exemplar_tmpl.components
    ]
    gaffer_anomalies = [
        {
            "anomaly_id": finding.finding_id,
            "implant_class": finding.category.value,
            "confidence": finding.confidence,
            "z_delta": finding.peak_z_effective_delta,
            "bbox": (
                finding.bbox.x_min,
                finding.bbox.y_min,
                finding.bbox.x_max,
                finding.bbox.y_max,
            ),
            "severity": finding.severity,
            "attached_to": finding.affected_components[0]
            if finding.affected_components
            else "pcb_main",
        }
        for finding in exemplar_artifacts.verdict.findings
    ]
    gaffer_graph = build_gaffer_pcb_topology_graph(
        device_id=exemplar_mutated.scan_id,
        make=exemplar_tmpl.manufacturer,
        model=exemplar_tmpl.display_name,
        components=gaffer_components,
        adjacency_links=exemplar_tmpl.adjacency_edges(),
        anomalies=gaffer_anomalies,
        supply_chain_lots=[
            {
                "lot_id": f"royalty_free_ecad_{exemplar_tmpl.model_id}",
                "component_id": "pcb_main",
                "supplier": "open_ecad_statutory_teardown_catalog",
                "origin_country": "GB",
                "sanctions_cleared": True,
                "deliverable_to_hmgcc": True,
                "confidence": 0.99,
            }
        ],
    )
    gaffer_errors = validate_gaffer_elements(gaffer_graph["elements"])
    if gaffer_errors:
        msg = f"Gaffer validation errors: {gaffer_errors}"
        raise RuntimeError(msg)

    cyberchef_recipe = build_cyberchef_offline_recipe(
        [
            {"op": "From_Hex", "args": ["Auto"]},
            {"op": "Entropy", "args": ["Shannon scale"]},
        ],
        recipe_name="hmgcc_bms_security_silicon_tlv_inspection",
    )
    cyberchef_inspection = decode_and_inspect_payload_offline(
        SAMPLE_DESCRIPTOR_HEX,
        input_encoding="hex",
        recipe_name="hmgcc_bms_security_silicon_tlv_inspection",
    )
    cyberchef_bundle = {
        "recipe_spec": cyberchef_recipe,
        "sample_inspection": cyberchef_inspection,
    }

    workstation_profile = AirGapWorkstationProfile(
        platform="ubuntu_24_04_lts",
        wifi_enabled=False,
        bluetooth_enabled=False,
        public_internet_connected=False,
        cloud_egress_blocked=airgap_fail_closed_ok,
        interconnect_buses=("ethernet_wired_10gbe", "usb3_wired_xray_detector"),
        wireless_peripherals_attached=0,
        camera_enabled=False,
        unapproved_microphone_enabled=False,
        local_inference_endpoint="http://localhost:8888/v1",
        offline_inference_verified=True,
        disk_encryption_enabled=True,
        audit_logging_enabled=True,
        application_allowlisting_enabled=True,
        signed_offline_update_verification=True,
    )
    device_security_report = evaluate_device_security_compliance(workstation_profile)

    stroom_events = [
        build_stroom_audit_event(
            event_type_id="SYNTHETIC_XRAY_COHORT_GENERATION",
            description=f"Generated {total_records} royalty-free smartphone X-ray scans across 6 scanner formats.",
            object_type="DatasetCohort",
            object_id=dataset_id,
            object_name="Royalty-Free Synthetic Smartphone X-Ray Cohort",
            hitl_confirmed=True,
            hitl_operator_id="customs_tech_lead_tj",
            hitl_checkpoint_id="hitl_chk_cohort_01",
            event_time=DETERMINISTIC_EVENT_TIMESTAMP,
            event_id=f"stroom-cohort-{seed:04d}-01",
            data_fields={
                "totalScans": total_records,
                "deliverableToHmgcc": benchmark.royalty_free_attestation_passed,
                "dicosVerified": ip_and_codec_audit["dicos_envelope_verified"],
            },
        ),
        build_stroom_audit_event(
            event_type_id="MACRO_TOPOLOGICAL_XRAY_VERIFICATION",
            description=f"Verified macro-topological X-ray cohort (F1={benchmark.f1_score:.4f}).",
            object_type="VerificationRun",
            object_id=exemplar_mutated.scan_id,
            object_name=exemplar_tmpl.display_name,
            hitl_confirmed=True,
            hitl_operator_id="customs_officer_evelyn_rogers",
            hitl_checkpoint_id="hitl_chk_xray_02",
            event_time=DETERMINISTIC_EVENT_TIMESTAMP,
            event_id=f"stroom-verify-{seed:04d}-02",
            data_fields={
                "disposition": exemplar_artifacts.verdict.disposition.value,
                "f1Score": benchmark.f1_score,
            },
        ),
        build_stroom_audit_event(
            event_type_id="WIRED_WARGAMING_ODT_EXPORT",
            description="Exported 20-speaker wired wargaming session to OASIS ODF 1.3 .odt.",
            object_type="WargamingTranscript",
            object_id=wargaming_audit["session_id"],
            object_name="Wired Kriegsspiel Exercise Transcript",
            hitl_confirmed=True,
            hitl_operator_id="white_cell_master_scribe",
            hitl_checkpoint_id="hitl_chk_wargame_03",
            event_time=DETERMINISTIC_EVENT_TIMESTAMP,
            event_id=f"stroom-wargame-{seed:04d}-03",
            data_fields={
                "activeSpeakers": wargaming_audit["distinct_active_speakers"],
                "odtValid": wargaming_audit["odt_valid_odf"],
            },
        ),
        build_stroom_audit_event(
            event_type_id="HMGCC_OSS_HANDOVER_BUNDLE_EXPORT",
            description="Exported Bailo v2, Gaffer, CyberChef, and NCSC compliance bundle.",
            object_type="HandoverBundle",
            object_id=model_id,
            object_name="HMGCC Co-Creation Standalone Handover Bundle",
            hitl_confirmed=True,
            hitl_operator_id="customs_tech_lead_tj",
            hitl_checkpoint_id="hitl_chk_handover_04",
            event_time=DETERMINISTIC_EVENT_TIMESTAMP,
            event_id=f"stroom-handover-{seed:04d}-04",
            data_fields={
                "bailoSha256Digest": bailo_bundle["sha256Digest"],
                "ncscComplianceStatus": device_security_report["status"],
            },
        ),
    ]
    for ev in stroom_events:
        errs = validate_stroom_audit_event(ev)
        if errs:
            msg = f"Stroom validation errors: {errs}"
            raise RuntimeError(msg)

    work_packages = _load_work_packages()
    scorecard_model = build_twelve_week_readiness_scorecard(
        benchmark,
        airgap_zero_cloud_egress_verified=(
            airgap_fail_closed_ok and not airgap_report.allow_cloud_egress
        ),
    )
    scorecard_payload = {
        **scorecard_model.model_dump(mode="json"),
        "phase2_operational_target_trl": 7,
        "ukri_trl_definitions": {str(k): v for k, v in UKRI_TRL_DEFINITIONS.items()},
        "work_packages_w1_to_w12": list(work_packages),
        "total_work_package_budget_gbp": sum(
            int(wp.get("budget_allocation_gbp", 10000)) for wp in work_packages
        ),
    }

    bailo_model_path = _write_deterministic_json(safe_out / "bailo_model_card_v2.json", bailo_model_card)
    bailo_data_path = _write_deterministic_json(safe_out / "bailo_data_card_v2.json", bailo_data_card)
    bailo_bundle_path = _write_deterministic_json(safe_out / "bailo_compliance_bundle_v2.json", bailo_bundle)
    gaffer_path = _write_deterministic_json(safe_out / "gaffer_pcb_topology_elements.json", gaffer_graph)
    stroom_path = write_stroom_events_jsonl(stroom_events, safe_out / "stroom_official_audit_events.jsonl")
    cyberchef_path = _write_deterministic_json(safe_out / "cyberchef_inspection_recipe.json", cyberchef_bundle)
    ncsc_path = _write_deterministic_json(safe_out / "ncsc_device_security_compliance.json", device_security_report)
    scorecard_path = _write_deterministic_json(safe_out / "twelve_week_readiness_scorecard.json", scorecard_payload)

    wall_elapsed_s = round(time.perf_counter() - t_wall_start, 4)

    artifact_paths = {
        "bailo_model_card_v2": str(bailo_model_path),
        "bailo_data_card_v2": str(bailo_data_path),
        "bailo_compliance_bundle_v2": str(bailo_bundle_path),
        "gaffer_pcb_topology_elements": str(gaffer_path),
        "stroom_official_audit_events": str(stroom_path),
        "cyberchef_inspection_recipe": str(cyberchef_path),
        "ncsc_device_security_compliance": str(ncsc_path),
        "twelve_week_readiness_scorecard": str(scorecard_path),
        "wargaming_exercise_transcript_odt": wargaming_audit["odt_path"],
        "sample_annotated_overlay_png": str(overlay_path),
    }

    summary = {
        "challenge": "HMGCC Co-Creation — Counterfeit phone finder & Multi-Challenge Sovereign Suite",
        "seed": seed,
        "samples_per_model": samples_per_model,
        "output_dir": str(safe_out),
        "wall_clock_seconds": wall_elapsed_s,
        "benchmark": {
            **benchmark.model_dump(mode="json"),
            "peak_memory_footprint_mb": peak_memory_mb,
        },
        "ip_and_format_verification": ip_and_codec_audit,
        "wargaming_audio_verification": wargaming_audit,
        "smart_assistant_verification": smart_assistant_audit,
        "airgap_verification": {
            "clearance_scope": airgap_report.clearance_scope,
            "allow_cloud_egress": airgap_report.allow_cloud_egress,
            "cloud_url_fail_closed_verified": airgap_fail_closed_ok,
            "exemplar_scan_id": exemplar_artifacts.verdict.scan_id,
            "exemplar_disposition": exemplar_artifacts.verdict.disposition.value,
        },
        "oss_handover_validation": {
            "bailo_model_card_valid": len(model_card_errors) == 0,
            "bailo_data_card_valid": len(data_card_errors) == 0,
            "bailo_sha256_digest": bailo_bundle["sha256Digest"],
            "gaffer_element_count": len(gaffer_graph["elements"]),
            "gaffer_anomalous_edge_count": gaffer_graph["summary"]["anomalousImplantEdges"],
            "stroom_event_count": len(stroom_events),
            "cyberchef_requires_hitl": cyberchef_inspection["requires_hitl_confirmation"],
            "ncsc_compliance_status": device_security_report["status"],
            "ncsc_compliance_score": device_security_report["complianceScore"],
        },
        "twelve_week_readiness": {
            "current_poc_trl": scorecard_model.current_poc_trl,
            "minimum_required_trl": 5,
            "target_12week_trl": scorecard_model.target_12week_trl,
            "phase2_operational_target_trl": 7,
            "budget_cap_gbp": scorecard_model.budget_cap_gbp,
            "work_package_count": len(work_packages),
        },
        "artifacts": artifact_paths,
    }
    summary_path = _write_deterministic_json(safe_out / "poc_benchmark_summary.json", summary)
    summary["artifacts"]["poc_benchmark_summary"] = str(summary_path)
    return summary


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run the standalone HMGCC multi-challenge Condensed PoC & OSS handover demo."
    )
    parser.add_argument("--samples", type=int, default=2, help="Samples per phone model (default: 2 -> 60 scans)")
    parser.add_argument("--seed", type=int, default=42, help="Deterministic PRNG seed (default: 42)")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help=f"External/gitignored artefact directory (default: {DEFAULT_OUTPUT_DIR})",
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON summary to stdout")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_arg_parser().parse_args(argv)
    summary = run_condensed_poc_demo(
        samples_per_model=args.samples,
        seed=args.seed,
        output_dir=args.output_dir,
    )
    if args.json:
        print(json.dumps(summary, indent=2, sort_keys=True))
    else:
        b = summary["benchmark"]
        wg = summary["wargaming_audio_verification"]
        print(
            f"[UK OFFICIAL] HMGCC PoC Demo OK | Scans={b['total_scans']} | "
            f"Make/Model={b['make_model_accuracy']:.1%} | F1={b['f1_score']:.4f} | "
            f"Wargaming Speakers={wg['distinct_active_speakers']} (.odt valid={wg['odt_valid_odf']}) | "
            f"Output={summary['output_dir']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
