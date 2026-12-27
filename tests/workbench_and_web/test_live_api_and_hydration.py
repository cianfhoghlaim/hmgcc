"""Stage 4 integration tests for the live FastAPI worker, multipart upload, and 15th-model onboarding."""
from __future__ import annotations

import io
from pathlib import Path

from fastapi.testclient import TestClient

from meaisinfhoghlaim.hmgcc_poc import (
    ImplantThreatCategory,
    SupportedImageFormat,
    get_phone_template,
    save_xray_image,
    synthesize_xray_scan,
    unregister_phone_template,
)
from meaisinfhoghlaim.hmgcc_poc.server import app


def test_live_fastapi_health_models_and_simulate() -> None:
    client = TestClient(app)
    h = client.get("/health")
    assert h.status_code == 200
    body = h.json()
    assert body["status"] == "ok"
    assert body["allowCloudEgress"] is False
    assert body["registeredModelsCount"] >= 12

    m = client.get("/models")
    assert m.status_code == 200
    assert m.json()["count"] >= 12

    sim = client.post(
        "/inspect/simulate",
        json={
            "modelId": "apple_iphone_16_pro",
            "declaredModelId": "apple_iphone_16_pro",
            "mutation": ImplantThreatCategory.RF_MINIATURE_BLE_WIFI.value,
        },
    )
    assert sim.status_code == 200
    payload = sim.json()
    assert payload["verdict"]["is_anomalous"] is True
    assert payload["visuals"]["radiographPng"].startswith("data:image/png;base64,")
    assert payload["visuals"]["annotatedOverlayPng"].startswith("data:image/png;base64,")
    assert len(payload["gafferGraph"]["elements"]) > 0
    assert payload["stroomEvent"]["EventDetail"]["Classification"] == "OFFICIAL" or payload["stroomEvent"].get("Classification") == "OFFICIAL" or "OFFICIAL" in str(payload["stroomEvent"])


def test_live_fastapi_multipart_upload_dcs_and_hif(tmp_path: Path) -> None:
    client = TestClient(app)
    golden = synthesize_xray_scan(get_phone_template("apple_iphone_16_pro"), seed=77)
    dcs_path = save_xray_image(golden, tmp_path / "test_upload.dcs", image_format=SupportedImageFormat.DCS)
    hif_path = save_xray_image(golden, tmp_path / "test_upload.hif", image_format=SupportedImageFormat.HIF)

    for p in (dcs_path, hif_path):
        resp = client.post(
            "/inspect/upload",
            files={"file": (p.name, io.BytesIO(p.read_bytes()), "application/octet-stream")},
            data={"declared_model_id": "apple_iphone_16_pro"},
        )
        assert resp.status_code == 200
        v = resp.json()["verdict"]
        assert v["predicted_make_model"] == "apple_iphone_16_pro"
        assert v["make_model_match"] is True


def test_live_fastapi_zero_code_15th_model_onboarding() -> None:
    client = TestClient(app)
    try:
        resp = client.post("/models/onboard", json={"usePreset15thModel": True})
        assert resp.status_code == 200
        body = resp.json()
        assert body["model_id"] == "oneplus_nord_4_odm"
        assert body["deliverable_to_hmgcc"] is True
        assert body["totalRegisteredModels"] >= 13

        # Verify mutated scan of newly onboarded 15th model via /inspect/simulate
        mut_resp = client.post(
            "/inspect/simulate",
            json={
                "modelId": "oneplus_nord_4_odm",
                "mutation": ImplantThreatCategory.OPTICAL_LED_LASER.value,
            },
        )
        assert mut_resp.status_code == 200
        assert mut_resp.json()["verdict"]["is_anomalous"] is True
    finally:
        unregister_phone_template("oneplus_nord_4_odm")
