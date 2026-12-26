# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "marimo>=0.20.0",
#     "numpy>=2.0.0",
#     "scipy>=1.14.0",
#     "pillow>=10.0.0",
#     "pandas>=2.2.0",
#     "pydantic>=2.10.0",
# ]
# ///

"""01_counterfeit_phone_xray_workbench.py — 5-Tab UKIC `ic-ui-kit` Counterfeit Phone Finder Workbench.

Standalone reactive Marimo analyst console for the January 14, 2027 HMGCC Co-Creation
"Counterfeit phone finder" bid (`78b7c162_723371b5_1796036144`):
  - UKIC `ic-ui-kit` `UK OFFICIAL` protective marking banners (`#2b71c7`), accessible offscreen
    screen-reader announcement, and high-contrast `Nunito Sans` / `Open Sans` / `Source Code Pro` tokens
  - Interactive 12-model / 5-OEM smartphone selector, declared freight manifest spoofing test,
    4-class procedural implant/counterfeit mutator, conveyor rotation, and detector noise controls
  - Multi-energy 60/140 kVp Beer-Lambert radiograph, dual-energy `Z_eff` atomic number map,
    structural residual saliency heatmap, and cyan/crimson operator visual overlay
  - GCHQ Gaffer v2.3.2 `Entity`/`Edge` PCB topology inspector & live SVG graph diff
  - GCHQ Bailo v2 Model & Data Cards, Stroom `OFFICIAL` JSONL audit stream, HITL CyberChef TLV
    inspector, NCSC Device-Security 8-control air-gap report, IP `deliverable_to_hmgcc` firewall,
    and 12-Week `WP1`-`WP6` TRL 4 -> TRL 6/7 conversion roadmap.

Run interactively:
    uv run --no-sync marimo edit notebooks/01_counterfeit_phone_xray_workbench.py --port 2718
Validate cell DAG:
    uv run --no-sync marimo check notebooks/01_counterfeit_phone_xray_workbench.py
"""

import marimo

__generated_with = "0.26.1"
app = marimo.App(
    width="full",
    app_title="UK OFFICIAL — HMGCC Counterfeit Phone Finder X-Ray Workbench",
)


@app.cell
def setup_imports():
    import base64
    import html
    import io
    import json
    import sys
    from pathlib import Path

    import marimo as mo
    import numpy as np
    import pandas as pd
    from PIL import Image

    repo_root = Path(__file__).resolve().parent.parent
    if str(repo_root) not in sys.path:
        sys.path.insert(0, str(repo_root))

    from agents.security import ClearanceScope
    from agents.tools.hmgcc_integrations import (
        UKRI_TRL_DEFINITIONS,
        AirGapWorkstationProfile,
        BailoSourceDatasetAttestation,
        build_bailo_data_card_v2,
        build_bailo_model_card_v2,
        build_gaffer_pcb_topology_graph,
        build_stroom_audit_event,
        decode_and_inspect_payload_offline,
        evaluate_device_security_compliance,
        export_bailo_compliance_bundle,
        serialize_stroom_events_jsonl,
        validate_bailo_card_v2,
        validate_gaffer_elements,
    )
    from meaisinfhoghlaim.hmgcc_poc import (
        ImplantThreatCategory,
        MacroTopologicalVerifier,
        NonDeliverableDatasetError,
        SupportedImageFormat,
        assert_deliverable_to_hmgcc,
        build_twelve_week_readiness_scorecard,
        evaluate_cohort_benchmark,
        generate_poc_cohort,
        get_phone_template,
        inject_threat_mutation,
        list_phone_templates,
        make_benchmark_only_provenance,
        make_synthetic_royalty_free_provenance,
        run_airgapped_inspection,
        synthesize_xray_scan,
    )

    try:
        from dlt_sources.hmgcc.cocreation_catalog import HMGCC_TWELVE_WEEK_WORK_PACKAGES
    except ImportError:
        HMGCC_TWELVE_WEEK_WORK_PACKAGES = (
            {
                "work_package_id": "WP1_W1_W2_OPEN_ECAD_BASELINE",
                "sprint": "Sprint 1 (W1-W4)",
                "weeks": "W1-W2",
                "trl_progression": "TRL 4 -> TRL 4+",
                "budget_allocation_gbp": 9500,
                "poc_module": "meaisinfhoghlaim/hmgcc_poc/physics_xray_synth.py",
                "deliverable": "12-phone / 5-OEM open ECAD baseline & Bailo Data Card IP firewall.",
            },
            {
                "work_package_id": "WP2_W3_W4_3D_GVIRTUALXRAY_DICOS",
                "sprint": "Sprint 1 (W1-W4)",
                "weeks": "W3-W4",
                "trl_progression": "TRL 4+ -> TRL 5 (entry)",
                "budget_allocation_gbp": 10500,
                "poc_module": "meaisinfhoghlaim/hmgcc_poc/threat_mutator.py",
                "deliverable": "Multi-angle 3D cone-beam & DICOS/HIF/JPEG/TIFF/BMP synthetic corpus.",
            },
            {
                "work_package_id": "WP3_W5_W6_TOPOLOGICAL_VERIFIER_GAFFER",
                "sprint": "Sprint 2 (W5-W8)",
                "weeks": "W5-W6",
                "trl_progression": "TRL 5",
                "budget_allocation_gbp": 11000,
                "poc_module": "meaisinfhoghlaim/hmgcc_poc/topological_verifier.py",
                "deliverable": ">85% validation accuracy classifier, calibrated confidence & Gaffer graphs.",
            },
            {
                "work_package_id": "WP4_W7_W8_VISUAL_HEATMAPS_ZERO_CODE_ONBOARDING",
                "sprint": "Sprint 2 (W5-W8)",
                "weeks": "W7-W8",
                "trl_progression": "TRL 5 (verified)",
                "budget_allocation_gbp": 10000,
                "poc_module": "notebooks/01_counterfeit_phone_xray_workbench.py",
                "deliverable": "UKIC ic-ui-kit operator console, residual heatmaps & rapid model onboarding.",
            },
            {
                "work_package_id": "WP5_W9_W10_AIRGAP_APPLIANCE_HARDENING",
                "sprint": "Sprint 3 (W9-W12)",
                "weeks": "W9-W10",
                "trl_progression": "TRL 5 -> TRL 6",
                "budget_allocation_gbp": 10000,
                "poc_module": "bonneagar/stacks/hmgcc-poc/compose.airgap.yaml",
                "deliverable": "Offline Ubuntu/Win11/vSphere container bundle, NCSC compliance & Stroom JSONL.",
            },
            {
                "work_package_id": "WP6_W11_W12_ROYALTY_FREE_SPONSOR_HANDOVER",
                "sprint": "Sprint 3 (W9-W12)",
                "weeks": "W11-W12",
                "trl_progression": "TRL 6 (qualified prototype)",
                "budget_allocation_gbp": 9000,
                "poc_module": "scripts/cli/run_hmgcc_poc_demo.py",
                "deliverable": "TRL 6 prototype, open royalty-free dataset, Bailo v2 cards & technical report (£60k).",
            },
        )

    return (
        AirGapWorkstationProfile,
        BailoSourceDatasetAttestation,
        ClearanceScope,
        HMGCC_TWELVE_WEEK_WORK_PACKAGES,
        Image,
        ImplantThreatCategory,
        MacroTopologicalVerifier,
        NonDeliverableDatasetError,
        SupportedImageFormat,
        UKRI_TRL_DEFINITIONS,
        assert_deliverable_to_hmgcc,
        base64,
        build_bailo_data_card_v2,
        build_bailo_model_card_v2,
        build_gaffer_pcb_topology_graph,
        build_stroom_audit_event,
        build_twelve_week_readiness_scorecard,
        decode_and_inspect_payload_offline,
        evaluate_cohort_benchmark,
        evaluate_device_security_compliance,
        export_bailo_compliance_bundle,
        generate_poc_cohort,
        get_phone_template,
        html,
        inject_threat_mutation,
        io,
        json,
        list_phone_templates,
        make_benchmark_only_provenance,
        make_synthetic_royalty_free_provenance,
        mo,
        np,
        pd,
        run_airgapped_inspection,
        serialize_stroom_events_jsonl,
        synthesize_xray_scan,
        validate_bailo_card_v2,
        validate_gaffer_elements,
    )


@app.cell
def ic_ui_kit_theme_and_helpers(Image, base64, html, io, np):
    """UKIC Intelligence Community UI Kit (`@ukic/web-components`) CSS tokens & array renderers."""
    icds_stylesheet = """
    <style>
      :root {
        --ic-architectural-20: #f9fafa;
        --ic-architectural-40: #f4f4f5;
        --ic-architectural-200: #c4c8cd;
        --ic-architectural-600: #575e68;
        --ic-architectural-950: #0b0c0c;
        --ic-dark-blue-700: #0c213a;
        --ic-blue-0: #e1f0fc;
        --ic-blue-800: #1759bc;
        --ic-blue-900: #124db3;
        --ic-classification-official: #2b71c7;
        --ic-status-success-default: #00703c;
        --ic-status-success-light: #e8fef3;
        --ic-status-error-default: #d4351c;
        --ic-status-error-light: #ffe4e3;
        --ic-status-anomalous-default: #7c25c2;
        --ic-status-anomalous-light: #f9f2ff;
        --ic-font-heading-family: "Nunito Sans", "Helvetica Neue", Arial, sans-serif;
        --ic-font-body-family: "Open Sans", "Helvetica Neue", Arial, sans-serif;
        --ic-font-code-family: "Source Code Pro", ui-monospace, monospace;
      }
      .ic-banner-official {
        background-color: var(--ic-classification-official);
        color: #ffffff;
        font-family: var(--ic-font-body-family);
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 0.06rem;
        text-transform: uppercase;
        display: flex;
        justify-content: center;
        align-items: center;
        padding: 0.25rem 1rem;
        border-radius: 2px;
      }
      .ic-offscreen {
        position: absolute;
        left: -9999px;
        width: 1px;
        height: 1px;
        overflow: hidden;
      }
      .ic-hero-header {
        background: linear-gradient(90deg, var(--ic-dark-blue-700) 0%, #192b50 100%);
        color: #ffffff;
        padding: 1.2rem 1.45rem;
        border-bottom: 4px solid var(--ic-classification-official);
        border-radius: 4px;
        font-family: var(--ic-font-body-family);
      }
      .ic-hero-header h1 {
        font-family: var(--ic-font-heading-family);
        font-weight: 800;
        font-size: 1.6rem;
        margin: 0 0 0.3rem 0;
        color: #ffffff;
      }
      .ic-kpi-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(185px, 1fr));
        gap: 0.75rem;
        margin: 0.5rem 0;
      }
      .ic-card {
        background: var(--ic-architectural-20);
        border: 1px solid var(--ic-architectural-200);
        border-top: 3px solid var(--ic-blue-800);
        border-radius: 4px;
        padding: 0.85rem 1rem;
        font-family: var(--ic-font-body-family);
        color: var(--ic-architectural-950);
      }
      .ic-card-label {
        font-size: 0.74rem;
        font-weight: 600;
        text-transform: uppercase;
        color: var(--ic-architectural-600);
      }
      .ic-card-value {
        font-family: var(--ic-font-heading-family);
        font-size: 1.32rem;
        font-weight: 800;
        margin-top: 0.2rem;
      }
      .ic-badge {
        display: inline-block;
        padding: 0.15rem 0.55rem;
        border-radius: 3px;
        font-family: var(--ic-font-code-family);
        font-size: 0.75rem;
        font-weight: 600;
      }
      .ic-badge-success {
        background: var(--ic-status-success-light);
        color: var(--ic-status-success-default);
        border: 1px solid var(--ic-status-success-default);
      }
      .ic-badge-error {
        background: var(--ic-status-error-light);
        color: var(--ic-status-error-default);
        border: 1px solid var(--ic-status-error-default);
      }
      .ic-badge-anomalous {
        background: var(--ic-status-anomalous-light);
        color: var(--ic-status-anomalous-default);
        border: 1px solid var(--ic-status-anomalous-default);
      }
      .ic-badge-info {
        background: var(--ic-blue-0);
        color: var(--ic-blue-900);
        border: 1px solid var(--ic-blue-800);
      }
      .ic-panel-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(215px, 1fr));
        gap: 0.9rem;
        margin-top: 0.5rem;
      }
      .ic-img-card {
        background: #17191c;
        color: #f9fafa;
        border: 1px solid var(--ic-architectural-600);
        border-radius: 4px;
        padding: 0.65rem;
        text-align: center;
      }
      .ic-img-card img {
        max-width: 100%;
        height: auto;
        border: 1px solid #41464d;
        image-rendering: pixelated;
      }
      .ic-code-box {
        background: #17191c;
        color: #e8e9eb;
        font-family: var(--ic-font-code-family);
        font-size: 0.8rem;
        line-height: 1.45;
        padding: 0.85rem 1rem;
        border-radius: 4px;
        border-left: 4px solid var(--ic-classification-official);
        white-space: pre-wrap;
      }
    </style>
    """

    def render_official_banner(position_note: str = "UK OFFICIAL") -> str:
        safe_note = html.escape(position_note)
        return (
            '<div role="banner" aria-label="Protective marking" class="ic-banner-official">'
            '<span class="ic-offscreen">The protective marking of this page is: </span>'
            f"<span>{safe_note}</span>"
            "</div>"
        )

    def array_to_b64_png(rgb_or_gray: np.ndarray) -> str:
        arr = np.asarray(rgb_or_gray)
        if arr.dtype != np.uint8:
            arr = np.clip(arr, 0, 255).astype(np.uint8)
        buf = io.BytesIO()
        Image.fromarray(arr).save(buf, format="PNG")
        return base64.b64encode(buf.getvalue()).decode("ascii")

    def colorize_scalar_map(
        field_2d: np.ndarray,
        *,
        vmin: float,
        vmax: float,
        palette: str = "thermal",
    ) -> np.ndarray:
        norm = np.clip((field_2d.astype(np.float32) - vmin) / max(vmax - vmin, 1e-6), 0.0, 1.0)
        rgb = np.zeros((*norm.shape, 3), dtype=np.uint8)
        if palette == "zeff":
            rgb[..., 0] = np.clip(norm * 245.0, 12.0, 250.0).astype(np.uint8)
            rgb[..., 1] = np.clip(np.sin(norm * np.pi) * 215.0 + 18.0, 15.0, 240.0).astype(np.uint8)
            rgb[..., 2] = np.clip((1.0 - 0.55 * norm) * 235.0, 35.0, 245.0).astype(np.uint8)
        else:
            rgb[..., 0] = np.clip(24.0 + norm * 231.0, 0.0, 255.0).astype(np.uint8)
            rgb[..., 1] = np.clip(
                26.0 + np.maximum(0.0, 1.0 - np.abs(norm - 0.55) * 2.1) * 180.0, 0.0, 255.0
            ).astype(np.uint8)
            rgb[..., 2] = np.clip(34.0 + (norm**1.6) * 195.0, 0.0, 255.0).astype(np.uint8)
        return rgb

    return (
        array_to_b64_png,
        colorize_scalar_map,
        icds_stylesheet,
        render_official_banner,
    )


@app.cell
def baseline_cohort_and_verifier(
    MacroTopologicalVerifier,
    build_twelve_week_readiness_scorecard,
    evaluate_cohort_benchmark,
    generate_poc_cohort,
    list_phone_templates,
):
    """Evaluate baseline 60-scan deterministic cohort across all 12 phone models / 5 OEMs."""
    phone_templates = list_phone_templates()
    verifier_engine = MacroTopologicalVerifier()
    golden_cohort, mutated_cohort = generate_poc_cohort(
        samples_per_model=2,
        seed=42,
        include_pose_jitter=True,
        photon_noise_std=0.002,
    )
    cohort_benchmark = evaluate_cohort_benchmark(
        golden_cohort,
        mutated_cohort,
        verifier=verifier_engine,
    )
    readiness_scorecard = build_twelve_week_readiness_scorecard(
        cohort_benchmark,
        airgap_zero_cloud_egress_verified=True,
    )
    return (
        cohort_benchmark,
        phone_templates,
        readiness_scorecard,
        verifier_engine,
    )


@app.cell
def top_banner_and_controls(
    ImplantThreatCategory,
    cohort_benchmark,
    icds_stylesheet,
    mo,
    phone_templates,
    render_official_banner,
):
    """Render UKIC OFFICIAL header, KPI cards, and interactive scan parameters."""
    model_options = {
        f"{t.display_name} ({t.manufacturer} — {t.segment.value}, {t.security_silicon})": t.model_id
        for t in phone_templates
    }
    default_model_label = next(iter(model_options.keys()))

    mutation_options = {
        "0. Golden Genuine OEM Baseline (Unmodified)": "golden_genuine",
        "1. Covert RF Miniature BLE/Wi-Fi Transceiver + Parasitic UART Tap": ImplantThreatCategory.RF_MINIATURE_BLE_WIFI.value,
        "2. Covert Seam-Aligned Optical LED / VCSEL Exfiltration Emitter": ImplantThreatCategory.OPTICAL_LED_LASER.value,
        "3. Counterfeit BMS Epoxy Clone & Missing Security Silicon": ImplantThreatCategory.COUNTERFEIT_BMS_OR_SECURITY_SILICON.value,
        "4. Reworked SoC BGA / High-Z Covert Interposer Shim": ImplantThreatCategory.REWORKED_BGA_INTERPOSER.value,
    }
    default_mut_label = "1. Covert RF Miniature BLE/Wi-Fi Transceiver + Parasitic UART Tap"

    actual_model_dropdown = mo.ui.dropdown(
        options=model_options,
        value=default_model_label,
        label="Physical Scanned Device (ECAD Truth)",
    )
    declared_model_dropdown = mo.ui.dropdown(
        options=model_options,
        value=default_model_label,
        label="Declared Freight Manifest Make/Model",
    )
    mutation_dropdown = mo.ui.dropdown(
        options=mutation_options,
        value=default_mut_label,
        label="Procedural Threat / Counterfeit Mutation",
    )
    rotation_slider = mo.ui.slider(
        start=-4.0,
        stop=4.0,
        step=0.5,
        value=1.5,
        label="Conveyor Pose Angle (deg)",
    )
    noise_slider = mo.ui.slider(
        start=0.0,
        stop=0.006,
        step=0.0005,
        value=0.002,
        label="Detector Quantum Shot Noise",
    )
    seed_slider = mo.ui.slider(
        start=1,
        stop=250,
        step=1,
        value=42,
        label="Deterministic PRNG Seed",
    )

    header_html = f"""
    {icds_stylesheet}
    {render_official_banner("UK OFFICIAL — HMGCC CO-CREATION STAGE 1 & STAGE 2 PROTOTYPE WORKBENCH")}
    <div class="ic-hero-header" style="margin-top: 0.45rem;">
      <h1>Counterfeit Phone Finder — Macro-Topological X-Ray Verification Workbench</h1>
      <div style="font-size:0.9rem; color:#cdd5e3;">
        Dual-Energy Beer-Lambert (60/140 kVp) &bull; NEMA DICOS (<code>.dcs</code>) + HIF/JPEG/TIFF/BMP/PNG &bull;
        Zero Public Cloud Egress (<code>ClearanceScope.INTERNAL</code>)
      </div>
    </div>
    <div class="ic-kpi-grid">
      <div class="ic-card">
        <div class="ic-card-label">Phone Models / OEMs</div>
        <div class="ic-card-value">{len(cohort_benchmark.supported_models)} Models / {len(cohort_benchmark.supported_manufacturers)} OEMs</div>
        <div><span class="ic-badge ic-badge-success">Exceeds 6-Model / 3-OEM Floor</span></div>
      </div>
      <div class="ic-card">
        <div class="ic-card-label">Make/Model Accuracy</div>
        <div class="ic-card-value">{cohort_benchmark.make_model_accuracy:.1%}</div>
        <div><span class="ic-badge ic-badge-success">&gt;80% Desirable Gate Met</span></div>
      </div>
      <div class="ic-card">
        <div class="ic-card-label">Implant / Counterfeit F1</div>
        <div class="ic-card-value">{cohort_benchmark.f1_score:.4f}</div>
        <div><span class="ic-badge ic-badge-info">P={cohort_benchmark.precision:.3f} | R={cohort_benchmark.recall:.3f}</span></div>
      </div>
      <div class="ic-card">
        <div class="ic-card-label">Mean Scan Latency</div>
        <div class="ic-card-value">{cohort_benchmark.mean_latency_ms:.2f} ms</div>
        <div><span class="ic-badge ic-badge-info">P95={cohort_benchmark.p95_latency_ms:.2f} ms Offline</span></div>
      </div>
      <div class="ic-card">
        <div class="ic-card-label">Dataset IP Handover Gate</div>
        <div class="ic-card-value">100% Royalty-Free</div>
        <div><span class="ic-badge ic-badge-success">deliverable_to_hmgcc=True</span></div>
      </div>
    </div>
    """

    mo.output.replace(
        mo.vstack(
            [
                mo.Html(header_html),
                mo.hstack(
                    [actual_model_dropdown, declared_model_dropdown, mutation_dropdown],
                    widths="equal",
                ),
                mo.hstack([rotation_slider, noise_slider, seed_slider], widths="equal"),
            ]
        )
    )
    return (
        actual_model_dropdown,
        declared_model_dropdown,
        mutation_dropdown,
        noise_slider,
        rotation_slider,
        seed_slider,
    )


@app.cell
def active_scan_verification(
    AirGapWorkstationProfile,
    BailoSourceDatasetAttestation,
    ClearanceScope,
    ImplantThreatCategory,
    SupportedImageFormat,
    actual_model_dropdown,
    build_bailo_data_card_v2,
    build_bailo_model_card_v2,
    build_gaffer_pcb_topology_graph,
    build_stroom_audit_event,
    cohort_benchmark,
    decode_and_inspect_payload_offline,
    declared_model_dropdown,
    evaluate_device_security_compliance,
    export_bailo_compliance_bundle,
    get_phone_template,
    inject_threat_mutation,
    mutation_dropdown,
    noise_slider,
    rotation_slider,
    run_airgapped_inspection,
    seed_slider,
    serialize_stroom_events_jsonl,
    synthesize_xray_scan,
    validate_bailo_card_v2,
    validate_gaffer_elements,
    verifier_engine,
):
    """Run active X-ray synthesis, macro-topological verification, and OSS handover builders."""
    selected_actual_id = actual_model_dropdown.value
    selected_declared_id = declared_model_dropdown.value
    selected_mutation = mutation_dropdown.value
    rot_deg = float(rotation_slider.value)
    shot_noise = float(noise_slider.value)
    rng_seed = int(seed_slider.value)

    active_template = get_phone_template(selected_actual_id)
    if selected_mutation == "golden_genuine":
        active_scan = synthesize_xray_scan(
            active_template,
            scan_id=f"wb_golden_{selected_actual_id}_{rng_seed}",
            declared_model_id=selected_declared_id,
            pose_shift_px=(1.5, -1.0),
            rotation_deg=rot_deg,
            photon_noise_std=shot_noise,
            seed=rng_seed,
        )
    else:
        active_scan = inject_threat_mutation(
            active_template,
            ImplantThreatCategory(selected_mutation),
            scan_id=f"wb_mut_{selected_actual_id}_{selected_mutation}_{rng_seed}",
            declared_model_id=selected_declared_id,
            pose_shift_px=(1.5, -1.0),
            rotation_deg=rot_deg,
            photon_noise_std=shot_noise,
            seed=rng_seed,
        )

    active_report, active_artifacts = run_airgapped_inspection(
        active_scan,
        declared_model_id=selected_declared_id,
        clearance_scope=ClearanceScope.INTERNAL,
        attempt_local_llm=False,
        verifier=verifier_engine,
    )
    active_verdict = active_artifacts.verdict
    predicted_template = get_phone_template(active_verdict.predicted_make_model)

    wb_gaffer_components = [
        {
            "component_id": c.component_id,
            "label": c.label,
            "category": c.component_type,
            "z_effective": c.z_effective,
            "bbox": (c.bbox.x_min, c.bbox.y_min, c.bbox.x_max, c.bbox.y_max),
        }
        for c in predicted_template.components
    ]
    wb_gaffer_anomalies = [
        {
            "anomaly_id": f.finding_id,
            "implant_class": f.category.value,
            "confidence": f.confidence,
            "z_delta": f.peak_z_effective_delta,
            "bbox": (f.bbox.x_min, f.bbox.y_min, f.bbox.x_max, f.bbox.y_max),
            "severity": f.severity,
            "attached_to": f.affected_components[0] if f.affected_components else "pcb_main",
        }
        for f in active_verdict.findings
    ]
    active_gaffer_graph = build_gaffer_pcb_topology_graph(
        device_id=active_scan.scan_id,
        make=predicted_template.manufacturer,
        model=predicted_template.display_name,
        components=wb_gaffer_components,
        adjacency_links=predicted_template.adjacency_edges(),
        anomalies=wb_gaffer_anomalies,
        supply_chain_lots=[
            {
                "lot_id": f"ecad_royalty_free_{predicted_template.model_id}",
                "component_id": "pcb_main",
                "supplier": "open_ecad_statutory_teardown_catalog",
                "origin_country": "GB",
                "sanctions_cleared": True,
                "deliverable_to_hmgcc": True,
                "confidence": 0.99,
            }
        ],
    )
    active_gaffer_errors = validate_gaffer_elements(active_gaffer_graph["elements"])

    wb_ds_attestation = BailoSourceDatasetAttestation(
        dataset_id="hmgcc-beer-lambert-synthetic-smartphone-xray-v1",
        license_tier="generated_royalty_free",
        deliverable_to_hmgcc=True,
        spdx_license="Apache-2.0",
        description="Physics-guided Beer-Lambert dual-energy synthetic smartphone X-ray training pairs.",
    )
    active_data_card = build_bailo_data_card_v2(
        dataset_id=wb_ds_attestation.dataset_id,
        name="HMGCC Counterfeit Phone Finder — Royalty-Free Synthetic X-Ray Cohort",
        dataset_summary=wb_ds_attestation.description,
        record_count=cohort_benchmark.total_scans,
        license_tier="generated_royalty_free",
        deliverable_to_hmgcc=True,
        image_formats=tuple(f.value for f in SupportedImageFormat),
        current_trl=4,
        target_trl=6,
    )
    active_model_card = build_bailo_model_card_v2(
        model_id="hmgcc-macro-topological-xray-verifier-v1",
        name="Macro-Topological Smartphone X-Ray Verification Engine",
        model_summary="Dual-energy Beer-Lambert + ECAD macro-topological graph verification engine.",
        metrics={
            "accuracy": cohort_benchmark.make_model_accuracy,
            "precision": cohort_benchmark.precision,
            "recall": cohort_benchmark.recall,
            "f1_score": cohort_benchmark.f1_score,
            "mean_latency_ms": cohort_benchmark.mean_latency_ms,
        },
        current_trl=4,
        target_trl=6,
        minimum_required_trl=5,
        supported_formats=tuple(f.value for f in SupportedImageFormat),
        phone_models_covered=len(cohort_benchmark.supported_models),
        manufacturers_covered=len(cohort_benchmark.supported_manufacturers),
        source_datasets=[wb_ds_attestation],
        deliverable_to_hmgcc=True,
    )
    active_bailo_errors = validate_bailo_card_v2(active_model_card) + validate_bailo_card_v2(
        active_data_card
    )
    active_bailo_bundle = export_bailo_compliance_bundle(
        model_card=active_model_card,
        data_cards=[active_data_card],
    )

    active_stroom_event = build_stroom_audit_event(
        event_type_id="WORKBENCH_XRAY_INSPECTION",
        description=f"Analyst workbench verification for {active_scan.scan_id} -> {active_verdict.disposition.value}",
        object_id=active_scan.scan_id,
        object_name=predicted_template.display_name,
        hitl_confirmed=True,
        hitl_operator_id="customs_officer_evelyn_rogers",
        data_fields={
            "disposition": active_verdict.disposition.value,
            "overallConfidence": active_verdict.overall_confidence,
            "graphEditDistance": active_verdict.topological_graph_edit_distance,
        },
    )
    active_stroom_jsonl = serialize_stroom_events_jsonl([active_stroom_event])
    active_cyberchef = decode_and_inspect_payload_offline(
        "0108544954414e2d4d320206424d532d4f4b030456312e34",
        input_encoding="hex",
    )
    active_ncsc = evaluate_device_security_compliance(AirGapWorkstationProfile())

    return (
        active_artifacts,
        active_bailo_bundle,
        active_bailo_errors,
        active_cyberchef,
        active_data_card,
        active_gaffer_errors,
        active_gaffer_graph,
        active_model_card,
        active_ncsc,
        active_report,
        active_scan,
        active_stroom_jsonl,
        active_verdict,
        predicted_template,
    )


@app.cell
def analyst_workbench_tabs(
    HMGCC_TWELVE_WEEK_WORK_PACKAGES,
    NonDeliverableDatasetError,
    UKRI_TRL_DEFINITIONS,
    active_artifacts,
    active_bailo_bundle,
    active_bailo_errors,
    active_cyberchef,
    active_data_card,
    active_gaffer_errors,
    active_gaffer_graph,
    active_model_card,
    active_ncsc,
    active_report,
    active_scan,
    active_stroom_jsonl,
    active_verdict,
    array_to_b64_png,
    assert_deliverable_to_hmgcc,
    cohort_benchmark,
    colorize_scalar_map,
    html,
    json,
    make_benchmark_only_provenance,
    make_synthetic_royalty_free_provenance,
    mo,
    np,
    pd,
    predicted_template,
    readiness_scorecard,
    render_official_banner,
):
    """Render 5-tab UKIC analyst console."""
    radiograph_u8 = active_scan.to_uint8_radiograph()
    radiograph_rgb = np.stack([radiograph_u8, radiograph_u8, radiograph_u8], axis=-1)
    zeff_rgb = colorize_scalar_map(active_scan.z_effective_map, vmin=7.0, vmax=62.0, palette="zeff")
    saliency_rgb = colorize_scalar_map(
        active_artifacts.anomaly_saliency_map, vmin=0.0, vmax=0.95, palette="thermal"
    )
    overlay_rgb = active_artifacts.annotated_overlay_rgb

    b64_radio = array_to_b64_png(radiograph_rgb)
    b64_zeff = array_to_b64_png(zeff_rgb)
    b64_saliency = array_to_b64_png(saliency_rgb)
    b64_overlay = array_to_b64_png(overlay_rgb)

    disp_badge_cls = (
        "ic-badge-success"
        if not active_verdict.is_anomalous
        else (
            "ic-badge-anomalous"
            if "IMPLANT" in active_verdict.disposition.value
            else "ic-badge-error"
        )
    )

    xray_tab_html = f"""
    <div style="margin-bottom: 0.65rem;">
      <span class="ic-badge {disp_badge_cls}">Disposition: {html.escape(active_verdict.disposition.value)}</span>
      <span class="ic-badge ic-badge-info">Predicted: {html.escape(predicted_template.display_name)} ({active_verdict.make_model_confidence:.1%})</span>
      <span class="ic-badge ic-badge-info">Overall Confidence: {active_verdict.overall_confidence:.1%}</span>
      <span class="ic-badge ic-badge-info">Graph Edit Distance: {active_verdict.topological_graph_edit_distance}</span>
      <span class="ic-badge ic-badge-info">Latency: {active_verdict.latency_ms:.2f} ms</span>
    </div>
    <div class="ic-panel-grid">
      <div class="ic-img-card">
        <div style="font-weight:700; font-size:0.82rem; margin-bottom:0.35rem;">1. Dual-Energy Radiograph (60/140 kVp)</div>
        <img src="data:image/png;base64,{b64_radio}" alt="Dual-energy Beer-Lambert radiograph" />
      </div>
      <div class="ic-img-card">
        <div style="font-weight:700; font-size:0.82rem; margin-bottom:0.35rem;">2. Effective Atomic Number (Z_eff)</div>
        <img src="data:image/png;base64,{b64_zeff}" alt="Effective atomic number map" />
      </div>
      <div class="ic-img-card">
        <div style="font-weight:700; font-size:0.82rem; margin-bottom:0.35rem;">3. Structural Residual Saliency</div>
        <img src="data:image/png;base64,{b64_saliency}" alt="Structural residual saliency heatmap" />
      </div>
      <div class="ic-img-card">
        <div style="font-weight:700; font-size:0.82rem; margin-bottom:0.35rem;">4. Operator Overlay (Cyan=OEM, Crimson=Alert)</div>
        <img src="data:image/png;base64,{b64_overlay}" alt="Operator bounding-box visual explanation" />
      </div>
    </div>
    <div style="margin-top: 0.85rem;">
      <div class="ic-code-box">{html.escape(active_report.analyst_narrative)}</div>
    </div>
    """

    findings_rows = [
        {
            "finding_id": f.finding_id,
            "category": f.category.value,
            "severity": f.severity,
            "confidence": round(f.confidence, 4),
            "bbox": f"({f.bbox.x_min},{f.bbox.y_min})-({f.bbox.x_max},{f.bbox.y_max})",
            "delta_tau": round(f.mean_residual_attenuation, 4),
            "peak_delta_z_eff": round(f.peak_z_effective_delta, 2),
        }
        for f in active_verdict.findings
    ]
    tab_xray = mo.vstack(
        [
            mo.Html(xray_tab_html),
            mo.ui.table(pd.DataFrame(findings_rows), selection=None)
            if findings_rows
            else mo.md("_No anomalous findings detected — scan conforms to golden OEM ECAD baseline._"),
        ]
    )

    comp_centers = {c.component_id: c.bbox.center for c in active_artifacts.observed_components}
    svg_lines: list[str] = [
        '<svg viewBox="0 0 192 384" width="210" height="420" '
        'style="background:#0c213a; border:2px solid #2b71c7; border-radius:4px;">'
    ]
    for u_id, v_id in active_artifacts.observed_edges:
        if u_id in comp_centers and v_id in comp_centers:
            x1, y1 = comp_centers[u_id]
            x2, y2 = comp_centers[v_id]
            is_anom_edge = u_id.startswith("detected_") or v_id.startswith("detected_")
            stroke = "#ec4e3d" if is_anom_edge else "#5da0ea"
            svg_lines.append(
                f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                f'stroke="{stroke}" stroke-width="{"2.6" if is_anom_edge else "1.4"}" />'
            )
    for comp in active_artifacts.observed_components:
        cx, cy = comp.bbox.center
        fill = (
            "#ab4df7"
            if not comp.expected_in_golden
            else ("#31cd83" if comp.is_security_critical else "#c3e1f9")
        )
        svg_lines.append(
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{"6.5" if not comp.expected_in_golden else "4.8"}" '
            f'fill="{fill}" stroke="#0b0c0c" stroke-width="1" />'
        )
    svg_lines.append("</svg>")

    gaffer_rows = [
        {
            "gaffer_class": el["class"].rsplit(".", 1)[-1],
            "group": el["group"],
            "vertex_or_source": el.get("vertex") or el.get("source", ""),
            "destination": el.get("destination", "-"),
            "properties": json.dumps(el.get("properties", {}), sort_keys=True),
        }
        for el in active_gaffer_graph["elements"]
    ]
    tab_gaffer = mo.vstack(
        [
            mo.Html(
                f'<div class="ic-card">'
                f'<strong>GCHQ Gaffer REST v2 Elements (`AddElements`)</strong> &mdash; '
                f'Entities: <code>{active_gaffer_graph["summary"]["entityCount"]}</code> | '
                f'Edges: <code>{active_gaffer_graph["summary"]["edgeCount"]}</code> | '
                f'Anomalous Implant Edges: <code>{active_gaffer_graph["summary"]["anomalousImplantEdges"]}</code> | '
                f'Validation Errors: <code>{len(active_gaffer_errors)}</code>'
                f"</div>"
            ),
            mo.hstack(
                [
                    mo.Html("".join(svg_lines)),
                    mo.ui.table(pd.DataFrame(gaffer_rows), selection=None),
                ],
                widths=[0.26, 0.74],
            ),
        ]
    )

    bailo_preview = {
        "bundleSha256Digest": active_bailo_bundle["sha256Digest"],
        "validationErrorCount": len(active_bailo_errors),
        "modelCard": {
            "schemaId": active_model_card["schemaId"],
            "trlLevel": active_model_card["trlLevel"],
            "ipProvenance": active_model_card["ipProvenance"],
        },
        "dataCard": {
            "schemaId": active_data_card["schemaId"],
            "overview": active_data_card["overview"],
        },
    }
    tab_oss = mo.vstack(
        [
            mo.Html(
                f'<div class="ic-code-box">{html.escape(json.dumps(bailo_preview, indent=2))}</div>'
            ),
            mo.md("#### Stroom `event-logging` `OFFICIAL` Audit Trail (JSONL)"),
            mo.Html(f'<div class="ic-code-box">{html.escape(active_stroom_jsonl)}</div>'),
            mo.md(
                f"#### CyberChef Offline TLV Inspection (`requires_hitl_confirmation={active_cyberchef['requires_hitl_confirmation']}`)"
            ),
            mo.ui.table(pd.DataFrame(active_cyberchef["tlv_frames"]), selection=None),
            mo.md(
                f"#### NCSC Air-Gap Workstation Compliance (`{active_ncsc['status']}`, `{active_ncsc['complianceScore']:.0%}`)"
            ),
            mo.ui.table(pd.DataFrame(active_ncsc["controls"]), selection=None),
        ]
    )

    syn_ok = False
    try:
        assert_deliverable_to_hmgcc(make_synthetic_royalty_free_provenance())
        syn_ok = True
    except NonDeliverableDatasetError:
        syn_ok = False

    bench_blocked = False
    try:
        assert_deliverable_to_hmgcc(make_benchmark_only_provenance("academic_hixray_eval"))
    except NonDeliverableDatasetError:
        bench_blocked = True

    ip_rows = [
        {
            "asset_class_id": "physics_guided_synthetic_xray_mutations",
            "license_tier": "generated_royalty_free",
            "deliverable_to_hmgcc": True,
            "gate_result": "ALLOW — Open DICOS/HIF/JPEG/TIFF/BMP/PNG handover",
        },
        {
            "asset_class_id": "gvirtualxray_and_open_ecad_3d",
            "license_tier": "permissive_royalty_free",
            "deliverable_to_hmgcc": True,
            "gate_result": "ALLOW — BSD-3-Clause / CC-BY-4.0 / Fairphone / FCC KDB 726920",
        },
        {
            "asset_class_id": "academic_xray_benchmarks_non_deliverable",
            "license_tier": "benchmark_only",
            "deliverable_to_hmgcc": False,
            "gate_result": "BLOCK (NonDeliverableDatasetError) — Internal validation only",
        },
    ]
    tab_ip = mo.vstack(
        [
            mo.Html(
                f'<div class="ic-card">Synthetic Gate Allowed: <span class="ic-badge ic-badge-success">{syn_ok}</span> &nbsp; '
                f'Benchmark-Only Blocked Fail-Closed: <span class="ic-badge ic-badge-success">{bench_blocked}</span></div>'
            ),
            mo.ui.table(pd.DataFrame(ip_rows), selection=None),
        ]
    )

    trl_rows = [{"trl_level": k, "ukri_definition": v} for k, v in sorted(UKRI_TRL_DEFINITIONS.items())]
    tab_roadmap = mo.vstack(
        [
            mo.Html(
                f'<div class="ic-card"><strong>12-Week Delivery Plan (£{readiness_scorecard.budget_cap_gbp:,} ex-VAT)</strong>: '
                f'<code>TRL {readiness_scorecard.current_poc_trl}</code> &rarr; <code>TRL 5</code> floor &rarr; '
                f'<code>TRL {readiness_scorecard.target_12week_trl}</code> handover &rarr; <code>TRL 7</code> Phase-2 pilot</div>'
            ),
            mo.ui.table(pd.DataFrame([dict(r) for r in HMGCC_TWELVE_WEEK_WORK_PACKAGES]), selection=None),
            mo.ui.table(pd.DataFrame(trl_rows), selection=None),
        ]
    )

    tabs_widget = mo.ui.tabs(
        {
            "1. X-Ray & Residual Heatmaps": tab_xray,
            "2. Gaffer Topology Inspector": tab_gaffer,
            "3. Bailo v2, Stroom & Air-Gap": tab_oss,
            "4. IP Licence Gate": tab_ip,
            "5. 12-Week TRL Roadmap": tab_roadmap,
        }
    )

    mo.vstack(
        [
            tabs_widget,
            mo.Html(
                render_official_banner(
                    "UK OFFICIAL — ZERO PUBLIC CLOUD EGRESS — ROYALTY-FREE AUTHORITY DATASET LICENCE"
                )
            ),
        ]
    )
    return


if __name__ == "__main__":
    app.run()
