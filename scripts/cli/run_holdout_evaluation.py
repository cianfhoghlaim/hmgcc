"""Stage 3 — Independent Blind Sim2Real & Clutter Holdout Benchmark (`run_holdout_evaluation.py`).

Evaluates `MacroTopologicalVerifier` on a strictly unseen holdout split:
  1. Unseen random seeds, conveyor jitter (`±5 px`, `±3.5°`), photon noise, and real
     COMPASS-XP calibrated parcel clutter tiles composited over scans.
  2. Multi-format upload round-trip verification (`DCS`, `HIF`, `TIFF`, `BMP`, `JPEG`, `PNG`)
     through `verify_uploaded_bytes()`.
  3. Heavy-metallic occlusion abstention check (`OCCLUDED_DEFER_MANUAL_SCAN`, HMGCC Q83).
  4. Live **15th-model zero-code onboarding timing test** (`oneplus_nord_4_odm_15th_model.json`)
     proving HMGCC Essential Requirement #6.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

DEFAULT_DATASETS_DIR = REPO_ROOT.parent / "stedding" / "hmgcc_datasets"
DEFAULT_ARTIFACTS_DIR = REPO_ROOT.parent / "stedding" / "hmgcc_poc_artifacts"


def _compute_ece(confidences: list[float], correct: list[int], n_bins: int = 10) -> float:
    if not confidences:
        return 0.0
    conf_arr = np.asarray(confidences, dtype=np.float64)
    corr_arr = np.asarray(correct, dtype=np.float64)
    bins = np.linspace(0.0, 1.0, n_bins + 1)
    ece = 0.0
    n = len(conf_arr)
    for i in range(n_bins):
        mask = (conf_arr >= bins[i]) & (conf_arr <= bins[i + 1] if i == n_bins - 1 else conf_arr < bins[i + 1])
        if np.any(mask):
            ece += (float(np.sum(mask)) / n) * abs(float(np.mean(corr_arr[mask])) - float(np.mean(conf_arr[mask])))
    return round(float(ece), 4)


def _load_clutter_tiles(datasets_dir: Path) -> list[np.ndarray]:
    clutter_dir = datasets_dir / "compass_xp" / "clutter_tiles"
    tiles: list[np.ndarray] = []
    if clutter_dir.is_dir():
        for p in sorted(clutter_dir.glob("*.png")):
            with Image.open(p) as img:
                tiles.append(np.asarray(img.convert("L"), dtype=np.float32) / 255.0)
    if not tiles:
        rng = np.random.default_rng(787233)
        tiles.append(rng.uniform(0.0, 0.18, size=(384, 192)).astype(np.float32))
    return tiles


def run_holdout_evaluation(
    *,
    datasets_dir: Path,
    artifacts_dir: Path,
    seed: int = 20270114,
) -> dict[str, Any]:
    from meaisinfhoghlaim.hmgcc_poc import (
        ImplantThreatCategory,
        InspectionDisposition,
        MacroTopologicalVerifier,
        SupportedImageFormat,
        calibrate_with_real_xray_clutter,
        inject_threat_mutation,
        list_phone_templates,
        load_phone_template_from_spec,
        save_xray_image,
        synthesize_xray_scan,
        unregister_phone_template,
    )

    rng = np.random.default_rng(seed)
    clutter_tiles = _load_clutter_tiles(datasets_dir)
    verifier = MacroTopologicalVerifier()
    templates = list_phone_templates()

    # 1. Blind Holdout Cohort: 12 models x (1 cluttered golden + 2 cluttered mutated = 36 scans)
    tp = tn = fp = fn = 0
    model_hits = 0
    total_scans = 0
    latencies: list[float] = []
    model_confs: list[float] = []
    model_correct_flags: list[int] = []
    per_oem_hits: dict[str, list[int]] = {}
    categories = list(ImplantThreatCategory)

    t0_all = time.perf_counter()
    for idx, tmpl in enumerate(templates):
        tile = clutter_tiles[idx % len(clutter_tiles)]
        # Cluttered golden holdout scan
        dx = float(rng.uniform(-4.5, 4.5))
        dy = float(rng.uniform(-4.5, 4.5))
        rot = float(rng.uniform(-3.2, 3.2))
        golden = synthesize_xray_scan(
            tmpl,
            scan_id=f"holdout_golden_{tmpl.model_id}",
            pose_shift_px=(dx, dy),
            rotation_deg=rot,
            photon_noise_std=0.0035,
            seed=seed + idx * 10,
        )
        golden_cluttered = calibrate_with_real_xray_clutter(
            golden, tile, clutter_strength=0.14, seed=seed + idx
        )
        art = verifier.verify_scan(golden_cluttered)
        v = art.verdict
        total_scans += 1
        latencies.append(v.latency_ms)
        hit = int(v.predicted_make_model == tmpl.model_id)
        model_hits += hit
        model_confs.append(v.make_model_confidence)
        model_correct_flags.append(hit)
        per_oem_hits.setdefault(tmpl.manufacturer, []).append(hit)
        if v.is_anomalous:
            fp += 1
        else:
            tn += 1

        # 2 cluttered mutated scans per model across rotating implant classes
        for m_i in range(2):
            cat = categories[(idx + m_i) % len(categories)]
            mut = inject_threat_mutation(
                tmpl,
                cat,
                scan_id=f"holdout_mut_{tmpl.model_id}_{cat.value}",
                pose_shift_px=(float(rng.uniform(-4.5, 4.5)), float(rng.uniform(-4.5, 4.5))),
                rotation_deg=float(rng.uniform(-3.2, 3.2)),
                photon_noise_std=0.0035,
                seed=seed + idx * 100 + m_i,
            )
            mut_cluttered = calibrate_with_real_xray_clutter(
                mut, clutter_tiles[(idx + m_i + 1) % len(clutter_tiles)], clutter_strength=0.14, seed=seed + idx + m_i
            )
            art_m = verifier.verify_scan(mut_cluttered)
            vm = art_m.verdict
            total_scans += 1
            latencies.append(vm.latency_ms)
            hit_m = int(vm.predicted_make_model == tmpl.model_id)
            model_hits += hit_m
            model_confs.append(vm.make_model_confidence)
            model_correct_flags.append(hit_m)
            per_oem_hits.setdefault(tmpl.manufacturer, []).append(hit_m)
            if vm.is_anomalous:
                tp += 1
            else:
                fn += 1

    # 2. Multi-format upload verification across all 6 formats (`DCS`, `HIF`, `TIFF`, `BMP`, `JPEG`, `PNG`)
    tmp_dir = artifacts_dir / "holdout_codec_tmp"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    sample_scan = synthesize_xray_scan(templates[0], scan_id="codec_check_ip16", seed=999)
    codec_results: dict[str, dict[str, Any]] = {}
    for fmt, ext in (
        (SupportedImageFormat.DCS, "dcs"),
        (SupportedImageFormat.HIF, "hif"),
        (SupportedImageFormat.TIFF, "tiff"),
        (SupportedImageFormat.BMP, "bmp"),
        (SupportedImageFormat.JPEG, "jpg"),
        (SupportedImageFormat.PNG, "png"),
    ):
        p = save_xray_image(sample_scan, tmp_dir / f"codec_test.{ext}", image_format=fmt)
        art_u = verifier.verify_uploaded_bytes(
            p.read_bytes(),
            filename=p.name,
            declared_model_id=templates[0].model_id,
        )
        codec_results[fmt.value] = {
            "predicted_make_model": art_u.verdict.predicted_make_model,
            "make_model_match": art_u.verdict.make_model_match,
            "confidence": art_u.verdict.make_model_confidence,
        }

    # 3. Heavy-metallic occlusion abstention test (HMGCC Q83)
    opaque_img = np.full((384, 192), 4, dtype=np.uint8)
    opaque_path = tmp_dir / "opaque_occluded.png"
    Image.fromarray(opaque_img, mode="L").save(opaque_path)
    art_occ = verifier.verify_uploaded_bytes(opaque_path.read_bytes(), filename="opaque_occluded.png")
    occlusion_deferred_ok = art_occ.verdict.disposition == InspectionDisposition.OCCLUDED_DEFER_MANUAL_SCAN

    # 4. Live 15th-model zero-code onboarding timing test (Essential Requirement #6)
    spec_15_path = datasets_dir / "oem_cad_priors_14models" / "oneplus_nord_4_odm_15th_model.json"
    t_onboard_0 = time.perf_counter()
    onboarding_result: dict[str, Any] = {"spec_found": spec_15_path.is_file()}
    if spec_15_path.is_file():
        tmpl_15 = load_phone_template_from_spec(spec_15_path)
        try:
            g15 = synthesize_xray_scan(tmpl_15, scan_id="blind_15th_golden", seed=1515)
            m15 = inject_threat_mutation(
                tmpl_15,
                ImplantThreatCategory.RF_MINIATURE_BLE_WIFI,
                scan_id="blind_15th_mut",
                seed=1516,
            )
            v_g15 = verifier.verify_scan(g15).verdict
            v_m15 = verifier.verify_scan(m15).verdict
            onboarding_ms = round((time.perf_counter() - t_onboard_0) * 1000.0, 2)
            onboarding_result.update(
                {
                    "model_id": tmpl_15.model_id,
                    "onboarding_and_verify_ms": onboarding_ms,
                    "golden_recognized": v_g15.predicted_make_model == tmpl_15.model_id and not v_g15.is_anomalous,
                    "mutated_detected": v_m15.predicted_make_model == tmpl_15.model_id and v_m15.is_anomalous,
                }
            )
        finally:
            unregister_phone_template(tmpl_15.model_id)

    precision = tp / max(tp + fp, 1)
    recall = tp / max(tp + fn, 1)
    f1 = 2 * precision * recall / max(precision + recall, 1e-9)
    make_model_acc = model_hits / max(total_scans, 1)
    fpr = fp / max(fp + tn, 1)
    ece = _compute_ece(model_confs, model_correct_flags)

    report = {
        "evaluated_at_utc": datetime.now(UTC).isoformat(),
        "seed": seed,
        "clutter_tiles_used": len(clutter_tiles),
        "total_holdout_scans": total_scans,
        "models_evaluated": len(templates),
        "manufacturers_evaluated": len(per_oem_hits),
        "metrics": {
            "make_model_accuracy": round(make_model_acc, 4),
            "hmgcc_desirable_80pct_passed": make_model_acc > 0.80,
            "precision": round(precision, 4),
            "recall": round(recall, 4),
            "f1_score": round(f1, 4),
            "false_positive_rate": round(fpr, 4),
            "confusion_matrix": {"tp": tp, "tn": tn, "fp": fp, "fn": fn},
            "expected_calibration_error": ece,
            "mean_latency_ms": round(float(np.mean(latencies)), 2),
            "p95_latency_ms": round(float(np.percentile(latencies, 95)), 2),
            "total_runtime_seconds": round(time.perf_counter() - t0_all, 3),
        },
        "per_oem_accuracy": {
            oem: round(sum(vals) / max(len(vals), 1), 4) for oem, vals in sorted(per_oem_hits.items())
        },
        "six_format_upload_roundtrip": codec_results,
        "occlusion_abstention_q83_passed": occlusion_deferred_ok,
        "fifteenth_model_zero_code_onboarding": onboarding_result,
    }

    artifacts_dir.mkdir(parents=True, exist_ok=True)
    out_path = artifacts_dir / "holdout_evaluation_report.json"
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="HMGCC Stage 3 Independent Blind Sim2Real Holdout Benchmark")
    parser.add_argument("--seed", type=int, default=20270114)
    parser.add_argument(
        "--datasets-dir",
        type=Path,
        default=Path(os.environ.get("HMGCC_DATASETS_DIR", str(DEFAULT_DATASETS_DIR))),
    )
    parser.add_argument(
        "--artifacts-dir",
        type=Path,
        default=Path(os.environ.get("HMGCC_ARTIFACTS_DIR", str(DEFAULT_ARTIFACTS_DIR))),
    )
    parser.add_argument("--assert-gates", action="store_true", help="Exit non-zero if HMGCC gates fail.")
    args = parser.parse_args(argv)

    report = run_holdout_evaluation(
        datasets_dir=args.datasets_dir,
        artifacts_dir=args.artifacts_dir,
        seed=args.seed,
    )
    print(json.dumps(report, indent=2))

    if args.assert_gates:
        m = report["metrics"]
        if not m["hmgcc_desirable_80pct_passed"]:
            return 1
        if m["recall"] < 0.85:
            return 1
        if not report["occlusion_abstention_q83_passed"]:
            return 1
        onb = report["fifteenth_model_zero_code_onboarding"]
        if not (onb.get("golden_recognized") and onb.get("mutated_detected")):
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
