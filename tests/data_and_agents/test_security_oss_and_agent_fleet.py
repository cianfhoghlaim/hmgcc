"""Tests for standalone RBAC/HITL security, all 5 HMGCC OSS adapters, Agent Fleet & standalone isolation."""
from __future__ import annotations

import ast
import asyncio
import base64
import json
from pathlib import Path

import pytest

from agents.fleet import (
    CitedEvidence,
    osint_defence_agent,
    oss_compliance_agent,
    root_agent,
    smart_assistant_agent,
    wargaming_audio_agent,
    xray_forensics_agent,
)
from agents.security import (
    ClearanceScope,
    ClearanceViolationError,
    clearance_context,
    enforce_clearance_scope,
    get_clearance_policy,
    hitl_approved,
    resolve_model_for_clearance,
    validate_model_for_clearance,
)
from agents.tools.hmgcc_integrations import (
    GAFFER_EDGE_CLASS,
    GAFFER_ENTITY_CLASS,
    AirGapWorkstationProfile,
    BailoSourceDatasetAttestation,
    build_bailo_data_card_v2,
    build_bailo_model_card_v2,
    build_cyberchef_offline_recipe,
    build_gaffer_pcb_topology_graph,
    build_hmgcc_oss_handover_bundle,
    build_stroom_audit_event,
    compute_shannon_entropy,
    cyberchef_offline_inspect,
    decode_and_inspect_payload_offline,
    evaluate_device_security_compliance,
    export_bailo_compliance_bundle,
    validate_bailo_card_v2,
    validate_gaffer_elements,
    validate_stroom_audit_event,
    write_stroom_events_jsonl,
)


def test_rbac_zero_cloud_egress_enforcement() -> None:
    for scope in (ClearanceScope.INTERNAL, ClearanceScope.RESTRICTED):
        policy = get_clearance_policy(scope, unsloth_base_url="http://localhost:8888/v1")
        assert policy.allow_cloud_egress is False
        assert "gemma-4" in policy.primary_model.lower()
        assert "gemini" not in resolve_model_for_clearance(scope).lower()

        with pytest.raises(ClearanceViolationError):
            validate_model_for_clearance("gemini-4-carbon-aistudio", scope)

        with pytest.raises(ClearanceViolationError):
            get_clearance_policy(scope, unsloth_base_url="https://generativelanguage.googleapis.com/v1beta")

        with pytest.raises(ClearanceViolationError):
            enforce_clearance_scope(
                scope,
                active_scope=ClearanceScope.PUBLIC,
            )


def test_all_five_hmgcc_oss_integrations_end_to_end(tmp_path: Path) -> None:
    att = BailoSourceDatasetAttestation(
        dataset_id="physics_guided_synthetic_xray_mutations_v1",
        license_tier="generated_royalty_free",
        deliverable_to_hmgcc=True,
    )
    dc = build_bailo_data_card_v2(
        dataset_id=att.dataset_id,
        name="Synthetic X-Ray Dataset",
        dataset_summary="Beer-Lambert synthetic smartphone radiographs",
        record_count=60,
    )
    mc = build_bailo_model_card_v2(
        model_id="hmgcc-xray-v1",
        name="Macro-Topological Verifier",
        model_summary="Offline smartphone X-ray verifier",
        metrics={"make_model_accuracy": 1.0, "f1_score": 1.0},
        source_datasets=[att],
    )
    assert validate_bailo_card_v2(dc) == []
    assert validate_bailo_card_v2(mc) == []
    bundle = export_bailo_compliance_bundle(model_card=mc, data_cards=[dc])
    assert bundle["allDeliverableRoyaltyFree"] is True

    with pytest.raises(ValueError, match="benchmark_only"):
        build_bailo_data_card_v2(
            dataset_id="hixray_benchmark",
            name="HiXray",
            dataset_summary="Academic benchmark",
            record_count=10,
            license_tier="benchmark_only",
            deliverable_to_hmgcc=True,
        )

    graph = build_gaffer_pcb_topology_graph(
        device_id="dev_01",
        make="Google",
        model="Pixel 9 Pro",
        components=[{"component_id": "titan_m2", "category": "titan_security_ic", "z_effective": 14.2}],
        anomalies=[{"anomaly_id": "imp_1", "implant_class": "optical_led_laser_implant", "confidence": 0.95}],
    )
    assert validate_gaffer_elements(graph["elements"]) == []
    assert any(
        e["class"] == GAFFER_EDGE_CLASS and e["group"] == "OpticalExfiltrationPath"
        for e in graph["elements"]
    )
    assert any(
        e["class"] == GAFFER_ENTITY_CLASS and e["group"] == "CovertImplantAnomaly"
        for e in graph["elements"]
    )

    evt = build_stroom_audit_event(
        event_type_id="XRAY_SCAN_VERIFIED",
        description="Verified air-gapped freight parcel scan",
    )
    assert validate_stroom_audit_event(evt) == []
    jsonl_file = write_stroom_events_jsonl([evt], tmp_path / "audit.jsonl")
    assert json.loads(jsonl_file.read_text(encoding="utf-8").strip())["Classification"] == "OFFICIAL"

    edid = bytearray(128)
    edid[0:8] = bytes.fromhex("00ffffffffffff00")
    edid[8:10] = (8615).to_bytes(2, "big")  # "HMG"
    edid[16] = 10
    edid[17] = 36  # 2026
    edid[127] = (256 - (sum(edid[:127]) % 256)) % 256
    inspected = decode_and_inspect_payload_offline(
        base64.b64encode(bytes(edid)).decode("ascii"),
        input_encoding="base64",
    )
    assert inspected["descriptor_inspection"]["edidDetected"] is True
    assert inspected["descriptor_inspection"]["manufacturerId"] == "HMG"
    assert compute_shannon_entropy(b"\x00" * 32) == 0.0
    assert build_cyberchef_offline_recipe(["From_Hex", "Parse_TLV"])["requires_hitl_confirmation"] is True

    with clearance_context(ClearanceScope.INTERNAL):
        checkpoint = asyncio.run(cyberchef_offline_inspect("010454455354", input_encoding="hex"))
        assert checkpoint["status"] == "hitl_confirmation_required"
        with hitl_approved(True):
            approved = asyncio.run(cyberchef_offline_inspect("010454455354", input_encoding="hex"))
            assert approved["status"] == "ok"
            assert approved["tlv_frames"][0]["asciiPreview"] == "TEST"

    assert evaluate_device_security_compliance()["status"] == "compliant"
    bad_dev = evaluate_device_security_compliance(AirGapWorkstationProfile(bluetooth_enabled=True))
    assert bad_dev["status"] == "non_compliant"
    assert "NCSC-DSG-RF-02" in bad_dev["checks_failed"]

    handover = build_hmgcc_oss_handover_bundle(
        model_id="hmgcc-xray-v1",
        model_name="Macro-Topological Verifier",
        model_summary="Offline smartphone X-ray verifier",
        metrics={"make_model_accuracy": 1.0, "f1_score": 1.0},
        dataset_id="synthetic_60",
        dataset_record_count=60,
        device_id="pkg_1",
        device_make="Apple",
        device_model="iPhone 16 Pro",
        pcb_components=[{"component_id": "se", "category": "secure_enclave"}],
    )
    assert handover["device_security"]["status"] == "compliant"


def test_hmgcc_agent_fleet_routing_abstention_hypotheses_and_cultural_banner() -> None:
    # 1. Empty evidence -> explicit abstention (HMGCC Q54/Q56)
    abstained, audit_evt = root_agent.dispatch("Identify covert BGA shim on unknown parcel X-ray", evidence=[])
    assert abstained.agent_name == xray_forensics_agent.name
    assert abstained.abstained is True
    assert abstained.allow_cloud_egress is False
    assert audit_evt["Classification"] == "OFFICIAL"

    # 2. Ambiguous low-confidence evidence -> abstains & surfaces multiple plausible hypotheses (HMGCC Q53)
    ambiguous = smart_assistant_agent.run(
        "Determine ThermoCo PLC UART debug pinout",
        evidence=[
            CitedEvidence(
                source_id="thermoco_en_manual",
                title="ThermoCo T200 English Manual",
                snippet="Header J4 carries 3.3V service signals",
                confidence=0.42,
                language="en",
                manufacturer_origin_country="NL",
            ),
            CitedEvidence(
                source_id="forum_note_2",
                title="Teardown Note",
                snippet="Pin 2 may be UART TX or SPI MOSI",
                confidence=0.45,
                language="en",
                manufacturer_origin_country="NL",
            ),
        ],
    )
    assert ambiguous.abstained is True
    assert len(ambiguous.plausible_hypotheses) == 2
    # HMGCC Q15 Dutch-origin hardware with 100% English docs triggers cultural coverage banner!
    assert ambiguous.cultural_coverage_banner is not None
    assert "Dutch" in ambiguous.cultural_coverage_banner

    # 3. High-confidence routing across all 5 specialists
    wargame_resp, _ = root_agent.dispatch(
        "Summarize Kriegsspiel 18-speaker wargaming ODT turn decisions",
        evidence=[CitedEvidence(source_id="wg_1", title="Turn 4 Blue Team", snippet="ISTAR screen advanced", confidence=0.93)],
        clearance_scope=ClearanceScope.RESTRICTED,
    )
    assert wargame_resp.agent_name == wargaming_audio_agent.name
    assert wargame_resp.abstained is False

    oss_resp, _ = root_agent.dispatch(
        "Verify Bailo v2 royalty-free data card digest",
        evidence=[CitedEvidence(source_id="bailo_1", title="Bailo Bundle", snippet="60/60 deliverable", confidence=0.96)],
    )
    assert oss_resp.agent_name == oss_compliance_agent.name

    osint_resp, _ = root_agent.dispatch(
        "Fetch Dstl and JSP doctrine references",
        evidence=[CitedEvidence(source_id="jsp_1", title="JSP Security", snippet="OFFICIAL marking policy", confidence=0.91)],
        clearance_scope=ClearanceScope.PUBLIC,
    )
    assert osint_resp.agent_name == osint_defence_agent.name


def test_standalone_isolation_zero_cianfhoghlaim_or_sruth_imports() -> None:
    repo_root = Path(__file__).resolve().parents[2]
    owned_dirs = ("agents", "dlt_sources", "cocoindex_flows", "orchestration", "motherduck", "tests/data_and_agents")
    forbidden = ("sruth.", "sruth.cianchosaint", "cianfhoghlaim.")
    for rel in owned_dirs:
        for py_file in (repo_root / rel).rglob("*.py"):
            tree = ast.parse(py_file.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        assert not alias.name.startswith(forbidden), f"{py_file}: {alias.name}"
                elif isinstance(node, ast.ImportFrom) and node.module:
                    assert not node.module.startswith(forbidden), f"{py_file}: {node.module}"
