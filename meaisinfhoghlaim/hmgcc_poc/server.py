"""Stage 4 — Live Air-Gapped FastAPI Inference Server (`meaisinfhoghlaim.hmgcc_poc.server`).

Runs strictly on loopback (`127.0.0.1:8789`) behind `web/hono-api` (`:8788`) and serves:
  - `GET  /health` — Live DuckDB/LanceDB hydration counts, active phone count, Unsloth `:8888` probe
  - `GET  /models` — All registered smartphone ECAD models (12 built-in + dynamically onboarded)
  - `GET  /samples` — Ready-to-inspect multi-format `.dcs`/`.hif`/`.tiff`/`.bmp`/`.jpg`/`.png` samples
  - `POST /inspect/upload` — Multipart file upload verification returning 4 base64 PNG visualizations
    (Radiograph, Dual-Energy Z_eff, Structural Residual Heatmap, Annotated Component Overlay),
    verdict JSON, Gaffer topology graph, Bailo v2 summary, and Stroom `OFFICIAL` audit event
  - `POST /inspect/simulate` — Live physics synthesis / sample-file verification endpoint
  - `POST /models/onboard` — Live zero-code declarative JSON onboarding (Essential Requirement #6)
  - `GET  /dataset/handover-preview` — Live royalty-free provenance & hydration report
"""
from __future__ import annotations

import base64
import io
import json
import os
from pathlib import Path
from typing import Annotated, Any

import numpy as np
import uvicorn
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image
from pydantic import BaseModel

from agents.security import ClearanceScope
from agents.tools.hmgcc_integrations import (
    build_gaffer_pcb_topology_graph,
    build_stroom_audit_event,
)
from meaisinfhoghlaim.hmgcc_poc import (
    AirgappedForensicsInterpreter,
    ImplantThreatCategory,
    MacroTopologicalVerifier,
    VerificationArtifacts,
    get_phone_template,
    inject_threat_mutation,
    list_phone_templates,
    load_phone_template_from_spec,
    synthesize_xray_scan,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_STEDDING = REPO_ROOT.parent / "stedding"
DATASETS_DIR = Path(os.environ.get("HMGCC_DATASETS_DIR", str(DEFAULT_STEDDING / "hmgcc_datasets")))
LAKEHOUSE_DIR = Path(os.environ.get("HMGCC_LAKEHOUSE_DIR", str(DEFAULT_STEDDING / "hmgcc_lakehouse")))

app = FastAPI(
    title="HMGCC PHOTON-TOPO Air-Gapped X-Ray Forensics Worker",
    version="0.2.0",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:3088",
        "http://localhost:3088",
        "http://127.0.0.1:8788",
        "http://localhost:8788",
    ],
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

_VERIFIER = MacroTopologicalVerifier()
_INTERPRETER = AirgappedForensicsInterpreter(
    clearance_scope=ClearanceScope.INTERNAL,
    verifier=_VERIFIER,
)


def _array_to_png_b64(arr: np.ndarray, *, colormap: str = "gray") -> str:
    data = np.asarray(arr, dtype=np.float32)
    if data.ndim == 3 and data.shape[2] == 3:
        img = Image.fromarray(np.clip(data, 0, 255).astype(np.uint8), mode="RGB")
    else:
        lo, hi = float(np.min(data)), float(np.max(data))
        norm = (data - lo) / max(hi - lo, 1e-6)
        if colormap == "zeff":
            r = np.clip(norm * 1.4, 0.0, 1.0)
            g = np.clip(1.0 - np.abs(norm - 0.5) * 2.0, 0.0, 1.0)
            b = np.clip((1.0 - norm) * 1.3, 0.0, 1.0)
            rgb = np.stack([r, g, b], axis=-1)
            img = Image.fromarray(np.round(rgb * 255.0).astype(np.uint8), mode="RGB")
        elif colormap == "heat":
            mag = np.clip(np.abs(data) / max(float(np.max(np.abs(data))), 0.25), 0.0, 1.0)
            r = np.clip(mag * 1.8, 0.0, 1.0)
            g = np.clip((mag - 0.35) * 1.5, 0.0, 1.0)
            b = np.clip(0.18 * (1.0 - mag), 0.0, 1.0)
            rgb = np.stack([r, g, b], axis=-1)
            img = Image.fromarray(np.round(rgb * 255.0).astype(np.uint8), mode="RGB")
        else:
            img = Image.fromarray(np.round(np.clip(norm, 0.0, 1.0) * 255.0).astype(np.uint8), mode="L")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def _serialize_inspection_response(
    artifacts: VerificationArtifacts,
    *,
    radiograph_arr: np.ndarray,
    z_map_arr: np.ndarray,
    narrative: str | None = None,
    backend_used: str | None = None,
) -> dict[str, Any]:
    v = artifacts.verdict
    components_payload = [
        {
            "component_id": c.component_id,
            "component_type": c.component_type,
            "label": c.label,
            "z_effective": c.z_effective,
            "is_security_critical": c.is_security_critical,
        }
        for c in artifacts.observed_components
    ]
    anomalies_payload = [
        {
            "finding_id": f.finding_id,
            "category": f.category.value,
            "severity": f.severity,
            "confidence": f.confidence,
            "bbox": f.bbox.model_dump(),
            "rationale": f.rationale,
            "affected_components": list(f.affected_components),
        }
        for f in v.findings
    ]
    gaffer_graph = build_gaffer_pcb_topology_graph(
        device_id=v.scan_id,
        make=v.predicted_manufacturer,
        model=v.predicted_make_model,
        components=components_payload,
        adjacency_links=list(artifacts.observed_edges),
        anomalies=anomalies_payload,
    )
    stroom_event = build_stroom_audit_event(
        event_type_id="HMGCC_XRAY_VERIFICATION",
        description=v.visual_explanation_summary,
        classification="OFFICIAL",
        outcome_success=not v.is_anomalous,
        requires_hitl=v.analyst_review_required,
        hitl_confirmed=not v.analyst_review_required,
        object_type="SmartphoneFreightScan",
        object_id=v.scan_id,
        object_name=v.predicted_make_model,
        data_fields={
            "disposition": v.disposition.value,
            "confidence": v.overall_confidence,
            "graph_edit_distance": v.topological_graph_edit_distance,
        },
    )

    return {
        "classification": "OFFICIAL",
        "clearanceScope": v.clearance_scope,
        "allowCloudEgress": False,
        "inferenceBackend": backend_used or v.inference_backend,
        "verdict": v.model_dump(mode="json"),
        "narrative": narrative or v.visual_explanation_summary,
        "visuals": {
            "radiographPng": _array_to_png_b64(radiograph_arr, colormap="gray"),
            "zEffectivePng": _array_to_png_b64(z_map_arr, colormap="zeff"),
            "residualHeatmapPng": _array_to_png_b64(artifacts.anomaly_saliency_map, colormap="heat"),
            "annotatedOverlayPng": _array_to_png_b64(artifacts.annotated_overlay_rgb),
        },
        "gafferGraph": gaffer_graph,
        "stroomEvent": stroom_event,
    }


@app.get("/health")
def health() -> dict[str, Any]:
    hydration_path = LAKEHOUSE_DIR / "hydration_summary.json"
    hydration = (
        json.loads(hydration_path.read_text(encoding="utf-8"))
        if hydration_path.is_file()
        else {"status": "not_hydrated_yet"}
    )
    templates = list_phone_templates()
    return {
        "status": "ok",
        "classification": "OFFICIAL",
        "clearanceScope": "internal",
        "allowCloudEgress": False,
        "registeredModelsCount": len(templates),
        "manufacturersCount": len({t.manufacturer for t in templates}),
        "hydration": hydration,
    }


@app.get("/models")
def get_models() -> dict[str, Any]:
    templates = list_phone_templates()
    return {
        "count": len(templates),
        "models": [
            {
                "model_id": t.model_id,
                "manufacturer": t.manufacturer,
                "display_name": t.display_name,
                "segment": t.segment.value,
                "security_silicon": t.security_silicon,
                "component_count": len(t.components),
                "deliverable_to_hmgcc": t.provenance.deliverable_to_hmgcc,
            }
            for t in templates
        ],
    }


@app.get("/samples")
def get_samples() -> dict[str, Any]:
    uploads_dir = DATASETS_DIR / "sample_uploads"
    files = sorted(p.name for p in uploads_dir.iterdir() if p.is_file()) if uploads_dir.is_dir() else []
    return {"samplesDir": str(uploads_dir), "samples": files}


@app.post("/inspect/upload")
async def inspect_upload(
    file: Annotated[UploadFile, File(...)],
    declared_model_id: Annotated[str, Form()] = "auto_detect",
) -> dict[str, Any]:
    raw_bytes = await file.read()
    if not raw_bytes:
        raise HTTPException(status_code=400, detail="Empty file uploaded.")
    try:
        artifacts = _VERIFIER.verify_uploaded_bytes(
            raw_bytes,
            filename=file.filename or "uploaded_scan.png",
            declared_model_id=declared_model_id or "auto_detect",
        )
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Failed to decode/verify X-ray scan: {exc}") from exc

    from meaisinfhoghlaim.hmgcc_poc.physics_xray_synth import load_xray_image_bytes

    arr, _, z_plane = load_xray_image_bytes(raw_bytes)
    z_vis = z_plane if z_plane is not None else (artifacts.z_effective_delta_map + 18.0)
    return _serialize_inspection_response(
        artifacts,
        radiograph_arr=arr,
        z_map_arr=z_vis,
    )


class SimulateRequest(BaseModel):
    modelId: str = "apple_iphone_16_pro"
    declaredModelId: str | None = None
    mutation: str = "rf_miniature_ble_wifi_implant"
    sampleFilename: str | None = None


@app.post("/inspect/simulate")
def inspect_simulate(req: SimulateRequest) -> dict[str, Any]:
    if req.sampleFilename:
        sample_path = (DATASETS_DIR / "sample_uploads" / Path(req.sampleFilename).name).resolve()
        if not sample_path.is_file():
            raise HTTPException(status_code=404, detail=f"Sample not found: {req.sampleFilename}")
        raw_bytes = sample_path.read_bytes()
        artifacts = _VERIFIER.verify_uploaded_bytes(
            raw_bytes,
            filename=sample_path.name,
            declared_model_id=req.declaredModelId or "auto_detect",
        )
        from meaisinfhoghlaim.hmgcc_poc.physics_xray_synth import load_xray_image_bytes

        arr, _, z_plane = load_xray_image_bytes(raw_bytes)
        z_vis = z_plane if z_plane is not None else (artifacts.z_effective_delta_map + 18.0)
        return _serialize_inspection_response(artifacts, radiograph_arr=arr, z_map_arr=z_vis)

    tmpl = get_phone_template(req.modelId)
    declared = req.declaredModelId or req.modelId
    if req.mutation == "golden_genuine":
        scan = synthesize_xray_scan(tmpl, declared_model_id=declared, seed=42)
    else:
        cat = ImplantThreatCategory(req.mutation)
        scan = inject_threat_mutation(tmpl, cat, declared_model_id=declared, seed=42)

    report, artifacts = _INTERPRETER.inspect_scan(
        scan,
        declared_model_id=declared,
        attempt_local_llm=True,
    )
    return _serialize_inspection_response(
        artifacts,
        radiograph_arr=scan.to_float_radiograph(),
        z_map_arr=scan.z_effective_map,
        narrative=report.analyst_narrative,
        backend_used=(
            f"local_unsloth_gemma4:{report.selected_model}"
            if report.used_live_local_gemma4
            else f"deterministic_offline_fallback:{report.selected_model}"
        ),
    )


class OnboardModelRequest(BaseModel):
    spec: dict[str, Any] | None = None
    usePreset15thModel: bool = False


@app.post("/models/onboard")
def onboard_model(req: OnboardModelRequest) -> dict[str, Any]:
    if req.usePreset15thModel or req.spec is None:
        preset = DATASETS_DIR / "oem_cad_priors_14models" / "oneplus_nord_4_odm_15th_model.json"
        if not preset.is_file():
            raise HTTPException(status_code=404, detail="15th-model preset spec not found; run mise run data:fetch.")
        tmpl = load_phone_template_from_spec(preset)
    else:
        tmpl = load_phone_template_from_spec(req.spec)

    return {
        "status": "onboarded",
        "model_id": tmpl.model_id,
        "display_name": tmpl.display_name,
        "manufacturer": tmpl.manufacturer,
        "totalRegisteredModels": len(list_phone_templates()),
        "deliverable_to_hmgcc": tmpl.provenance.deliverable_to_hmgcc,
    }


@app.get("/dataset/handover-preview")
def dataset_handover_preview() -> dict[str, Any]:
    ledger_path = DATASETS_DIR / "dataset_provenance_ledger.json"
    hydration_path = LAKEHOUSE_DIR / "hydration_summary.json"
    holdout_path = DEFAULT_STEDDING / "hmgcc_poc_artifacts" / "holdout_evaluation_report.json"
    return {
        "classification": "OFFICIAL",
        "provenanceLedger": json.loads(ledger_path.read_text(encoding="utf-8")) if ledger_path.is_file() else None,
        "lakehouseHydration": json.loads(hydration_path.read_text(encoding="utf-8")) if hydration_path.is_file() else None,
        "holdoutEvaluation": json.loads(holdout_path.read_text(encoding="utf-8")) if holdout_path.is_file() else None,
    }


def main() -> int:
    port = int(os.environ.get("HMGCC_PY_API_PORT", "8789"))
    uvicorn.run(app, host="127.0.0.1", port=port)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
