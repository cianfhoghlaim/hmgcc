# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "marimo>=0.20.0",
#     "pandas>=2.2.0",
#     "pydantic>=2.10.0",
# ]
# ///

"""00_hmgcc_control_panel.py — Sovereign Enclave, `MODEL_REGISTRY`, `ClearanceScope` & Air-Gap Stack Control Panel.

Standalone UKIC `ic-ui-kit`-styled Marimo operator control panel for the HMGCC Co-Creation platform:
  - Interactive `ClearanceScope` (`PUBLIC` / `INTERNAL` / `RESTRICTED`) & VRAM budget (`4 GB` / `8 GB` / `24 GB`) simulator
  - Live `MODEL_REGISTRY` (`meaisinfhoghlaim.models.model_registry`) filtering across 3 tiers:
    Tier 1 Google AI Ultra (Zone A Dev Only) -> Tier 2 Vertex AI -> Tier 3 Local Unsloth Gemma 4 (`:8888`)
  - Live `ClearanceViolationError` fail-closed zero-egress verification matrix
  - NCSC / HMGCC Device-Security-Guidance 8-control air-gap workstation audit
  - 18-Stack Bonneagar `GOLD_STANDARD` & `compose.airgap.yaml` sovereign enclave inventory

Run interactively:
    uv run --no-sync marimo edit notebooks/00_hmgcc_control_panel.py --port 2718
Validate cell DAG:
    uv run --no-sync marimo check notebooks/00_hmgcc_control_panel.py
"""

import marimo

__generated_with = "0.26.1"
app = marimo.App(
    width="full",
    app_title="UK OFFICIAL — HMGCC Sovereign Enclave & Model Registry Control Panel",
)


@app.cell
def setup_imports():
    import html
    import sys
    from pathlib import Path

    import marimo as mo
    import pandas as pd

    repo_root = Path(__file__).resolve().parent.parent
    if str(repo_root) not in sys.path:
        sys.path.insert(0, str(repo_root))

    from agents.security import ClearanceScope, ClearanceViolationError
    from agents.tools.hmgcc_integrations import (
        AirGapWorkstationProfile,
        evaluate_device_security_compliance,
    )
    from meaisinfhoghlaim.hmgcc_poc import AirgappedForensicsInterpreter
    from meaisinfhoghlaim.models.model_registry import (
        CLASSICAL_OCR,
        EMBEDDING_GEMMA_2_SPEC,
        MODEL_REGISTRY,
        filter_models,
        model_for,
    )

    return (
        AirGapWorkstationProfile,
        AirgappedForensicsInterpreter,
        CLASSICAL_OCR,
        ClearanceScope,
        ClearanceViolationError,
        EMBEDDING_GEMMA_2_SPEC,
        MODEL_REGISTRY,
        evaluate_device_security_compliance,
        filter_models,
        html,
        mo,
        model_for,
        pd,
        repo_root,
    )


@app.cell
def ukic_header_and_controls(MODEL_REGISTRY, html, mo):
    """UKIC OFFICIAL protective marking header and interactive enclave posture controls."""
    summary = MODEL_REGISTRY.summary()
    icds_css = """
    <style>
      .ic-banner-official {
        background-color: #2b71c7;
        color: #ffffff;
        font-family: "Open Sans", "Helvetica Neue", Arial, sans-serif;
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
      .ic-hero {
        background: linear-gradient(90deg, #0c213a 0%, #192b50 100%);
        color: #ffffff;
        padding: 1.15rem 1.4rem;
        border-bottom: 4px solid #2b71c7;
        border-radius: 4px;
        margin-top: 0.4rem;
        font-family: "Open Sans", Arial, sans-serif;
      }
      .ic-hero h1 {
        font-family: "Nunito Sans", Arial, sans-serif;
        font-size: 1.55rem;
        font-weight: 800;
        margin: 0 0 0.25rem 0;
        color: #ffffff;
      }
      .ic-kpi-row {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
        gap: 0.75rem;
        margin: 0.6rem 0;
      }
      .ic-kpi {
        background: #f9fafa;
        border: 1px solid #c4c8cd;
        border-top: 3px solid #1759bc;
        border-radius: 4px;
        padding: 0.8rem 1rem;
      }
      .ic-kpi-label {
        font-size: 0.74rem;
        font-weight: 600;
        text-transform: uppercase;
        color: #575e68;
      }
      .ic-kpi-val {
        font-family: "Nunito Sans", Arial, sans-serif;
        font-size: 1.35rem;
        font-weight: 800;
        color: #0b0c0c;
      }
    </style>
    """

    def official_banner(label: str) -> str:
        return (
            '<div role="banner" aria-label="Protective marking" class="ic-banner-official">'
            '<span class="ic-offscreen">The protective marking of this page is: </span>'
            f"<span>{html.escape(label)}</span></div>"
        )

    scope_dropdown = mo.ui.dropdown(
        options={
            "Zone B — INTERNAL (Air-Gapped On-Premises, Zero Cloud Egress)": "internal",
            "Zone B — RESTRICTED (High-Assurance Wired Enclave, Zero Cloud Egress)": "restricted",
            "Zone A — PUBLIC (Cloud Dev & Synthetic Generation Only)": "public",
        },
        value="Zone B — INTERNAL (Air-Gapped On-Premises, Zero Cloud Egress)",
        label="Active ClearanceScope",
    )
    vram_slider = mo.ui.slider(
        start=4.0,
        stop=32.0,
        step=2.0,
        value=8.0,
        label="Workstation VRAM Budget (GB)",
    )
    airgap_only_switch = mo.ui.switch(
        value=True,
        label="Filter MODEL_REGISTRY to Air-Gap Permitted Models Only",
    )

    top_html = f"""
    {icds_css}
    {official_banner("UK OFFICIAL — HMGCC SOVEREIGN ENCLAVE & MODEL REGISTRY CONTROL PANEL")}
    <div class="ic-hero">
      <h1>HMGCC Sovereign Control Panel — 3-Tier Model Routing &amp; Air-Gap Governance</h1>
      <div style="font-size:0.88rem; color:#cdd5e3;">
        Total Registered Models: <strong>{summary['total']}</strong> &bull;
        Air-Gap Permitted: <strong>{summary['airgap_permitted']}</strong> &bull;
        Families: <code>{html.escape(str(summary['by_family']))}</code>
      </div>
    </div>
    """

    mo.output.replace(
        mo.vstack(
            [
                mo.Html(top_html),
                mo.hstack([scope_dropdown, vram_slider, airgap_only_switch], widths="equal"),
            ]
        )
    )
    return airgap_only_switch, official_banner, scope_dropdown, vram_slider


@app.cell
def control_panel_tabs(
    AirGapWorkstationProfile,
    AirgappedForensicsInterpreter,
    CLASSICAL_OCR,
    ClearanceScope,
    ClearanceViolationError,
    EMBEDDING_GEMMA_2_SPEC,
    airgap_only_switch,
    evaluate_device_security_compliance,
    filter_models,
    mo,
    model_for,
    official_banner,
    pd,
    repo_root,
    scope_dropdown,
    vram_slider,
):
    """Four-tab sovereign control console: Model Registry, Egress Guard, NCSC Air-Gap & Bonneagar Fleet."""
    active_scope = ClearanceScope(scope_dropdown.value)
    max_vram = float(vram_slider.value)
    only_airgap = bool(airgap_only_switch.value) or active_scope in (
        ClearanceScope.INTERNAL,
        ClearanceScope.RESTRICTED,
    )

    entries = filter_models(
        airgap_permitted=True if only_airgap else None,
        max_vram_gb=max_vram,
    )
    model_rows = [
        {
            "key": e.key,
            "family": e.family,
            "role": e.role,
            "display_name": e.display_name,
            "backend": e.backend,
            "airgap_permitted": e.airgap_permitted,
            "min_vram_gb": e.min_vram_gb,
            "spdx_license": e.spdx_license,
        }
        for e in entries
    ]

    resolved_text = model_for(
        "text_llm", "default", airgap_only=only_airgap, max_vram_gb=max_vram
    )
    resolved_vision = model_for(
        "ocr_vision", "default", airgap_only=only_airgap, max_vram_gb=max_vram
    )

    # Probe fail-closed egress enforcement
    cloud_blocked = False
    try:
        AirgappedForensicsInterpreter(
            clearance_scope=ClearanceScope.RESTRICTED,
            base_url="https://generativelanguage.googleapis.com/v1beta/openai",
            model_id="gemini-4-neon-aistudio",
        )
    except ClearanceViolationError:
        cloud_blocked = True

    local_allowed = False
    try:
        AirgappedForensicsInterpreter(
            clearance_scope=ClearanceScope.INTERNAL,
            base_url="http://localhost:8888/v1",
            model_id="gemma-4-e4b",
        )
        local_allowed = True
    except ClearanceViolationError:
        local_allowed = False

    ncsc_report = evaluate_device_security_compliance(AirGapWorkstationProfile())

    stacks_dir = repo_root / "bonneagar" / "stacks"
    stack_rows: list[dict[str, object]] = []
    if stacks_dir.is_dir():
        for st in sorted(stacks_dir.iterdir()):
            if st.is_dir() and not st.name.startswith("."):
                stack_rows.append(
                    {
                        "stack": st.name,
                        "compose_yaml": (st / "compose.yaml").is_file(),
                        "sidecar_yaml": (st / "sidecar.yaml").is_file(),
                        "pangolin_yaml": (st / "pangolin.yaml").is_file(),
                        "blueprint_yaml": (st / "blueprint.yaml").is_file(),
                        "airgap_overlay": (st / "compose.airgap.yaml").is_file(),
                    }
                )

    ocr_rows = [
        {
            "ocr_engine": k,
            "backend": v["backend"],
            "airgap_ready": v["airgap_ready"],
            "vram_gb": v["vram_gb"],
            "strengths": ", ".join(v["strengths"]),
        }
        for k, v in CLASSICAL_OCR.items()
    ]

    tab_models = mo.vstack(
        [
            mo.md(
                f"### Unified `MODEL_REGISTRY` (`active_scope={active_scope.value}`, `max_vram={max_vram:.1f} GB`)\n"
                f"- **Resolved Default Text LLM**: `{resolved_text}`\n"
                f"- **Resolved Default Vision/OCR Model**: `{resolved_vision}`\n"
                f"- **Canonical Embedder**: `{EMBEDDING_GEMMA_2_SPEC['model_id']}` (`{EMBEDDING_GEMMA_2_SPEC['dimensions']}`-d, `{EMBEDDING_GEMMA_2_SPEC['spdx_license']}`)"
            ),
            mo.ui.table(pd.DataFrame(model_rows), selection=None),
            mo.md("#### Classical & Schematic OCR Ensemble Backends"),
            mo.ui.table(pd.DataFrame(ocr_rows), selection=None),
        ]
    )

    egress_matrix = [
        {
            "clearance_scope": "INTERNAL / RESTRICTED",
            "target_endpoint": "https://generativelanguage.googleapis.com/v1beta/openai",
            "model_id": "gemini-4-neon-aistudio",
            "expected_gate": "BLOCK (ClearanceViolationError)",
            "verified": cloud_blocked,
        },
        {
            "clearance_scope": "INTERNAL / RESTRICTED",
            "target_endpoint": "http://localhost:8888/v1",
            "model_id": "gemma-4-e4b",
            "expected_gate": "ALLOW (Tier-3 Local Unsloth Gemma 4)",
            "verified": local_allowed,
        },
    ]
    tab_security = mo.vstack(
        [
            mo.md("### Zone-B Zero-Cloud-Egress & NCSC Device-Security-Guidance Verification"),
            mo.ui.table(pd.DataFrame(egress_matrix), selection=None),
            mo.md(
                f"#### NCSC / HMGCC Air-Gap Workstation Controls (`status={ncsc_report['status']}`, `score={ncsc_report['complianceScore']:.0%}`)"
            ),
            mo.ui.table(pd.DataFrame(ncsc_report["controls"]), selection=None),
        ]
    )

    tab_stacks = mo.vstack(
        [
            mo.md(
                f"### Sovereign Bonneagar Enclave Stack Fleet (`{len(stack_rows)}` Stacks Discovered)"
            ),
            mo.ui.table(pd.DataFrame(stack_rows), selection=None)
            if stack_rows
            else mo.md("_Bonneagar stacks initializing._"),
        ]
    )

    tabs = mo.ui.tabs(
        {
            "1. MODEL_REGISTRY & VRAM": tab_models,
            "2. ClearanceScope & NCSC Air-Gap": tab_security,
            "3. Bonneagar Stack Fleet": tab_stacks,
        }
    )

    mo.vstack(
        [
            tabs,
            mo.Html(
                official_banner(
                    "UK OFFICIAL — ZERO PUBLIC CLOUD EGRESS — SOVEREIGN ENCLAVE CONTROL PANEL"
                )
            ),
        ]
    )
    return


if __name__ == "__main__":
    app.run()
