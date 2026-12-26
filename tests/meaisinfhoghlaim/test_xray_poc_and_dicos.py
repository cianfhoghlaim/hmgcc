"""Tests for standalone Beer-Lambert X-ray physics, NEMA DICOS + 5 codecs, IP firewall, and <5s benchmark."""

from __future__ import annotations

import itertools
import time
from pathlib import Path

import numpy as np
import pytest

from meaisinfhoghlaim.hmgcc_poc import (
    SPECTRUM_HIGH_140KVP,
    SPECTRUM_LOW_60KVP,
    DeviceSegment,
    ImplantThreatCategory,
    InspectionDisposition,
    MacroTopologicalVerifier,
    NonDeliverableDatasetError,
    SupportedImageFormat,
    XRayLicenseTier,
    assert_deliverable_to_hmgcc,
    beer_lambert_polychromatic_transmission,
    build_twelve_week_readiness_scorecard,
    estimate_z_effective_from_dual_energy,
    evaluate_cohort_benchmark,
    filter_deliverable_scans_for_handover,
    generate_poc_cohort,
    get_phone_template,
    inject_threat_mutation,
    inspect_dicos_metadata,
    list_phone_templates,
    load_xray_image,
    make_benchmark_only_provenance,
    register_phone_template,
    save_xray_image,
    synthesize_xray_scan,
    unregister_phone_template,
)


def test_beer_lambert_monotonicity_and_dual_energy_z_effective() -> None:
    """Verify monotonic Beer-Lambert attenuation and 2D beam-hardening Z_eff recovery."""
    t_zero = float(
        beer_lambert_polychromatic_transmission(
            np.array([0.0]), np.array([29.0]), np.array([8.96]), SPECTRUM_LOW_60KVP
        )
    )
    assert t_zero == pytest.approx(1.0, rel=1e-9)

    trans_d = [
        float(
            beer_lambert_polychromatic_transmission(
                np.array([d]), np.array([29.0]), np.array([8.96]), SPECTRUM_LOW_60KVP
            )
        )
        for d in (0.0, 0.3, 0.8, 1.8, 3.5)
    ]
    assert all(b < a for a, b in itertools.pairwise(trans_d))

    materials = [
        ("FR-4", 11.2, 1.85),
        ("Silicon", 14.0, 2.33),
        ("Copper", 29.0, 8.96),
        ("SAC305_BGA", 49.4, 7.38),
        ("PbSn_Rework", 66.0, 9.40),
    ]
    recovered: list[float] = []
    for _name, z_true, rho in materials:
        tl = float(
            beer_lambert_polychromatic_transmission(
                np.array([0.6]), np.array([z_true]), np.array([rho]), SPECTRUM_LOW_60KVP
            )
        )
        th = float(
            beer_lambert_polychromatic_transmission(
                np.array([0.6]), np.array([z_true]), np.array([rho]), SPECTRUM_HIGH_140KVP
            )
        )
        z_hat = float(
            estimate_z_effective_from_dual_energy(
                np.array([-np.log(tl)], dtype=np.float32),
                np.array([-np.log(th)], dtype=np.float32),
            )[0]
        )
        recovered.append(z_hat)
        assert abs(z_hat - z_true) < 2.5

    assert all(b > a for a, b in itertools.pairwise(recovered))


def test_twelve_phone_library_and_dynamic_onboarding() -> None:
    """Verify >=12 models across >=4 OEMs (flagship + mid-range) and zero-code model onboarding."""
    templates = list_phone_templates()
    assert len(templates) >= 12
    assert len({t.manufacturer for t in templates}) >= 4
    assert {t.segment for t in templates} == {DeviceSegment.FLAGSHIP, DeviceSegment.MID_RANGE}

    base = get_phone_template("fairphone_5_modular")
    new_id = "fairphone_gen6_dynamic_test"
    try:
        register_phone_template(base.model_copy(update={"model_id": new_id}))
        assert get_phone_template(new_id).model_id == new_id
    finally:
        unregister_phone_template(new_id)


def test_royalty_free_ip_firewall_rejects_academic_nc_benchmarks() -> None:
    """Reject CC BY-NC / research-only datasets from HMGCC deliverable exports fail-closed."""
    tmpl = get_phone_template("google_pixel_10_pro")
    ok_scan = synthesize_xray_scan(tmpl, scan_id="rf_ok")
    assert ok_scan.provenance.license_tier == XRayLicenseTier.GENERATED_ROYALTY_FREE
    assert_deliverable_to_hmgcc(ok_scan.provenance)

    nc_scan = synthesize_xray_scan(
        tmpl,
        scan_id="nc_eval",
        provenance=make_benchmark_only_provenance("hixray_cc_by_nc"),
    )
    with pytest.raises(NonDeliverableDatasetError):
        assert_deliverable_to_hmgcc(nc_scan.provenance)
    with pytest.raises(NonDeliverableDatasetError):
        filter_deliverable_scans_for_handover([ok_scan, nc_scan], strict=True)
    assert [s.scan_id for s in filter_deliverable_scans_for_handover([ok_scan, nc_scan], strict=False)] == ["rf_ok"]


@pytest.mark.parametrize(
    ("ext", "fmt"),
    [
        (".dcs", SupportedImageFormat.DCS),
        (".hif", SupportedImageFormat.HIF),
        (".jpg", SupportedImageFormat.JPEG),
        (".tiff", SupportedImageFormat.TIFF),
        (".bmp", SupportedImageFormat.BMP),
        (".png", SupportedImageFormat.PNG),
    ],
)
def test_six_format_scanner_codecs_including_nema_dicos(
    tmp_path: Path, ext: str, fmt: SupportedImageFormat
) -> None:
    """Verify lossless NEMA DICOS (.dcs) metadata/16-bit envelope alongside HIF, JPEG, TIFF, BMP, PNG."""
    scan = synthesize_xray_scan(get_phone_template("apple_iphone_17_pro"), scan_id="dicos_probe_01")
    target = tmp_path / f"freight_scan{ext}"
    saved = save_xray_image(scan, target, image_format=fmt)
    assert saved.exists() and saved.stat().st_size > 160

    if fmt == SupportedImageFormat.DCS:
        raw_bytes = saved.read_bytes()
        assert raw_bytes[128:132] == b"DICM"
        meta = inspect_dicos_metadata(saved)
        assert meta.scan_id == "dicos_probe_01"
        assert meta.declared_model_id == "apple_iphone_17_pro"
        assert meta.bits_allocated == 16
        assert meta.rows == 384 and meta.columns == 192
        assert meta.has_z_effective_plane is True
        assert meta.deliverable_to_hmgcc is True

    reloaded = load_xray_image(saved)
    assert reloaded.shape == (384, 192)
    assert reloaded.dtype == np.float32
    expected = scan.to_float_radiograph()
    tol = 0.08 if fmt == SupportedImageFormat.JPEG else 0.005
    assert float(np.mean(np.abs(reloaded - expected))) <= tol


@pytest.mark.parametrize("category", list(ImplantThreatCategory))
def test_four_implant_mutations_and_manifest_spoofing(category: ImplantThreatCategory) -> None:
    """Verify all 4 threat mutation classes and customs manifest spoofing detection."""
    verifier = MacroTopologicalVerifier()
    scan = inject_threat_mutation(
        "samsung_galaxy_s25_ultra",
        category,
        pose_shift_px=(2.5, -2.0),
        rotation_deg=1.8,
        photon_noise_std=0.002,
        seed=101,
    )
    art = verifier.verify_scan(scan)
    assert art.verdict.is_anomalous is True
    assert category in {f.category for f in art.verdict.findings}
    gt_bbox = scan.ground_truth_mutations[0].bbox
    assert max(f.bbox.iou(gt_bbox) for f in art.verdict.findings) >= 0.35

    spoof = synthesize_xray_scan(
        get_phone_template("nothing_phone_2a_odm"),
        declared_model_id="apple_iphone_17_pro",
    )
    spoof_verdict = verifier.verify_scan(spoof).verdict
    assert spoof_verdict.make_model_match is False
    assert spoof_verdict.disposition == InspectionDisposition.MODEL_MISMATCH_COUNTERFEIT


def test_sixty_scan_cohort_benchmark_under_five_seconds() -> None:
    """Verify 60-scan 12-model cohort runs in <5s offline with >95% precision/recall/accuracy."""
    t0 = time.perf_counter()
    golden, mutated = generate_poc_cohort(samples_per_model=2, seed=42)
    report = evaluate_cohort_benchmark(golden, mutated)
    elapsed = time.perf_counter() - t0

    assert elapsed < 5.0
    assert report.make_model_accuracy >= 0.95
    assert report.precision >= 0.95
    assert report.recall >= 0.95
    assert report.f1_score >= 0.95
    assert report.royalty_free_attestation_passed is True

    scorecard = build_twelve_week_readiness_scorecard(report)
    assert "DCS" in scorecard.supported_image_formats
    assert "HIF" in scorecard.supported_image_formats
    assert scorecard.target_12week_trl == 6
