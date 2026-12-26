"""Tests for standalone MODEL_REGISTRY, OCR ensemble, evaluation metrics, air-gap guard, isolation & BAML."""

from __future__ import annotations

import ast
import json
import shutil
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import pytest

from meaisinfhoghlaim.evaluation import (
    compute_bbox_iou,
    compute_binary_classification_metrics,
    compute_expected_calibration_error,
    evaluate_grounded_rag_response,
)
from meaisinfhoghlaim.hmgcc_poc import (
    AirgappedForensicsInterpreter,
    ClearanceScope,
    ClearanceViolationError,
    ImplantThreatCategory,
    get_phone_template,
    inject_threat_mutation,
    run_airgapped_inspection,
    synthesize_xray_scan,
)
from meaisinfhoghlaim.models import MODEL_REGISTRY, model_for
from meaisinfhoghlaim.ocr import (
    BiasAlertMode,
    DocumentInputKind,
    OfflineOCREnsembleRouter,
    compute_language_coverage_bias,
)

STANDALONE_ROOT = Path(__file__).resolve().parents[2]
BAML_SRC_DIR = STANDALONE_ROOT / "baml_src"


def test_unified_model_registry_and_4_to_8gb_laptop_airgap_routing() -> None:
    """Verify 3-tier model resolution and 4-8 GB VRAM air-gap filtering (2df27754 Q2/Q49)."""
    assert model_for("text_llm", "default") == "gemini-4-neon-aistudio"
    assert model_for("text_llm", "strong") == "gemini-4-carbon-aistudio"
    assert model_for("text_llm", "default", airgap_only=True, max_vram_gb=6.0) == "gemma-4-e4b"
    assert model_for("text_llm", "default", airgap_only=True, max_vram_gb=24.0) == "gemma-4-26b-a4b"
    assert (
        model_for("ocr_vision", "default", airgap_only=True, max_vram_gb=6.0)
        == "gemma-4-e4b-vision"
    )
    assert model_for("embedder", "default", airgap_only=True) == "google/embeddinggemma-2"
    assert model_for("voice", "default", airgap_only=True) == "whisper-large-v3-turbo-int8"

    laptop_models = MODEL_REGISTRY.airgap_safe_models(max_vram_gb=8.0)
    assert len(laptop_models) >= 6
    assert all(m.airgap_permitted and m.min_vram_gb <= 8.0 for m in laptop_models)


def test_offline_ocr_ensemble_rtau_bias_and_q83_abstention() -> None:
    """Verify schematic designator OCR, UK RTAU language-bias alert (Q114), and Q83 abstention."""
    router = OfflineOCREnsembleRouter(
        airgap_only=True, max_vram_gb=6.0, abstention_confidence_floor=0.60
    )
    res = router.extract_from_text_pages(
        "thermo_t200_schem",
        [
            "Main controller U12 connects via JTAG header CN3, SPI flash IC4, and UART debug bus TP7.",
            "Power protection BMS2 monitors I2C telemetry and RS-485 industrial fieldbus.",
        ],
        input_kind=DocumentInputKind.PCB_SCHEMATIC,
        simulated_scan_quality=0.94,
    )
    assert res.airgap_enforced is True
    assert res.selected_vlm_key == "gemma-4-e4b-vision"
    assert res.requires_more_source_data is False
    assert {"BMS2", "CN3", "IC4", "TP7", "U12"} <= set(res.hardware_designators)
    assert {"I2C", "JTAG", "RS-485", "SPI", "UART"} <= set(res.hardware_interfaces)

    # Low-quality / empty input must abstain explicitly rather than hallucinate
    low_res = router.extract_from_text_pages(
        "blurred_note",
        ["U1?"],
        input_kind=DocumentInputKind.HANDWRITTEN_ANNOTATION,
        simulated_scan_quality=0.45,
    )
    assert low_res.requires_more_source_data is True
    assert low_res.abstention_reason is not None
    assert "Not enough information" in low_res.abstention_reason

    # UK RTAU language bias check: Dutch OEM with 100% English docs triggers Pro-active alert
    bias = compute_language_coverage_bias(
        manufacturer_country="NL",
        doc_language_counts={"en": 9, "nl": 0},
        alert_mode=BiasAlertMode.PRO_ACTIVE,
    )
    assert bias.bias_alert_triggered is True
    assert "NL 0%" in bias.summary_message


def test_evaluation_metrics_and_grounded_rag_abstention() -> None:
    """Verify binary classification, calibration ECE, bbox IoU, and grounded RAG evaluation."""
    cls_m = compute_binary_classification_metrics(
        [True, True, False, False],
        [True, True, False, False],
    )
    assert cls_m.f1_score == 1.0 and cls_m.false_positive_rate == 0.0
    assert compute_expected_calibration_error([0.95, 0.90], [True, True]) < 0.10
    assert compute_bbox_iou((10, 10, 30, 30), (10, 10, 30, 30)) == 1.0

    grounded = evaluate_grounded_rag_response(
        answer_text="Controller U12 exposes JTAG on header CN3 and SPI flash IC4.",
        retrieved_contexts=[
            "Schematic Sheet 2: Controller U12 exposes JTAG on header CN3 and SPI flash IC4."
        ],
        cited_source_ids=["doc_sheet_2"],
        available_source_ids=["doc_sheet_2", "doc_manual_1"],
    )
    assert grounded.hallucination_flagged is False
    assert grounded.overall_quality_score >= 0.85

    abstained = evaluate_grounded_rag_response(
        answer_text="Not enough information in the loaded offline corpus to verify firmware keys.",
        retrieved_contexts=[],
        cited_source_ids=[],
        available_source_ids=["doc_manual_1"],
        insufficient_evidence_expected=True,
    )
    assert abstained.abstained_appropriately is True
    assert abstained.hallucination_flagged is False


def test_airgap_zero_cloud_egress_loopback_gemma4_and_offline_fallback() -> None:
    """Verify fail-closed cloud blocking, loopback Gemma 4 completion, and offline fallback."""
    for cloud_url in (
        "https://generativelanguage.googleapis.com/v1beta/openai",
        "https://api.openai.com/v1",
        "https://api.anthropic.com/v1",
    ):
        with pytest.raises(ClearanceViolationError):
            AirgappedForensicsInterpreter(
                clearance_scope=ClearanceScope.RESTRICTED,
                base_url=cloud_url,
                model_id="gemma-4-e4b",
            )

    with pytest.raises(ClearanceViolationError):
        AirgappedForensicsInterpreter(
            clearance_scope=ClearanceScope.INTERNAL,
            base_url="http://localhost:8888/v1",
            model_id="gemini-4-neon-aistudio",
        )

    # Offline fallback on closed loopback port
    scan = inject_threat_mutation(
        "google_pixel_9a", ImplantThreatCategory.RF_MINIATURE_BLE_WIFI, seed=91
    )
    offline_rep, _ = run_airgapped_inspection(
        scan,
        clearance_scope=ClearanceScope.RESTRICTED,
        base_url="http://127.0.0.1:18891/v1",
        model_id="gemma-4-e4b",
        probe_timeout_seconds=0.05,
    )
    assert offline_rep.allow_cloud_egress is False
    assert offline_rep.used_live_local_gemma4 is False
    assert "OFFICIAL // AIR-GAPPED INSPECTION REPORT" in offline_rep.analyst_narrative

    # Live local loopback mock Unsloth Gemma 4 server
    class _Handler(BaseHTTPRequestHandler):
        def do_POST(self) -> None:
            length = int(self.headers.get("Content-Length", "0"))
            _ = self.rfile.read(length)
            payload = json.dumps(
                {
                    "choices": [
                        {
                            "message": {
                                "role": "assistant",
                                "content": "- Air-gapped local Gemma 4 verified covert RF implant.",
                            }
                        }
                    ]
                }
            ).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

        def log_message(self, format: str, *args: object) -> None:
            return

    server = HTTPServer(("127.0.0.1", 0), _Handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        live_rep, _ = run_airgapped_inspection(
            synthesize_xray_scan(get_phone_template("google_pixel_10_pro")),
            clearance_scope=ClearanceScope.INTERNAL,
            base_url=f"http://127.0.0.1:{port}/v1",
            model_id="gemma-4-26b-a4b",
            probe_timeout_seconds=1.0,
        )
        assert live_rep.used_live_local_gemma4 is True
        assert "Air-gapped local Gemma 4" in live_rep.analyst_narrative
    finally:
        server.shutdown()
        server.server_close()


def test_standalone_isolation_and_baml_cli_validation() -> None:
    """Confirm ZERO legacy parent-monorepo imports and 0 errors in standalone `baml-cli check`."""
    legacy_sruth_prefix = "sruth" + "."
    legacy_monorepo_pkg = "cian" + "fhoghlaim"
    py_roots = [
        STANDALONE_ROOT / "meaisinfhoghlaim",
        STANDALONE_ROOT / "tests" / "meaisinfhoghlaim",
    ]
    for root in py_roots:
        for py_file in sorted(root.rglob("*.py")):
            tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
            for node in ast.walk(tree):
                imported: list[str] = []
                if isinstance(node, ast.Import):
                    imported.extend(a.name for a in node.names)
                elif isinstance(node, ast.ImportFrom) and node.module:
                    imported.append(node.module)
                for mod_name in imported:
                    assert not mod_name.startswith(legacy_sruth_prefix), (
                        f"Forbidden legacy import {mod_name!r} in {py_file}"
                    )
                    assert legacy_monorepo_pkg not in mod_name, (
                        f"Forbidden legacy import {mod_name!r} in {py_file}"
                    )

    expected_baml_files = {
        "clients.baml",
        "generators.baml",
        "hardware_forensics.baml",
        "cocreation_challenges.baml",
        "trl_assessment.baml",
        "wargaming_audio.baml",
        "smart_assistant.baml",
        "oss_governance.baml",
    }
    actual_baml_files = {p.name for p in BAML_SRC_DIR.glob("*.baml")}
    assert expected_baml_files <= actual_baml_files

    venv_baml_cli = Path(sys.executable).resolve().parent / "baml-cli"
    baml_cli = shutil.which("baml-cli") or (str(venv_baml_cli) if venv_baml_cli.exists() else None)
    assert baml_cli is not None, "baml-cli binary not found in PATH or active virtualenv"
    proc = subprocess.run(
        [baml_cli, "check", "--from", str(BAML_SRC_DIR)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, f"baml-cli check failed:\n{proc.stdout}\n{proc.stderr}"
