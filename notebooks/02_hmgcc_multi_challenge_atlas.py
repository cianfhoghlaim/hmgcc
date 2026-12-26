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

"""02_hmgcc_multi_challenge_atlas.py — Cross-Challenge Interactive HMGCC Co-Creation Atlas.

Standalone UKIC `ic-ui-kit`-styled Marimo multi-challenge simulator spanning:
  1. Challenge `78b7c162` — Counterfeit Phone Finder (12 models / 5 OEMs, NEMA `DICOS .dcs` + 5 formats)
  2. Challenge `a176bba9` — Wired-Only Defence Wargaming Audio (`>=18` active speakers / 60-player roster,
     MoD acronym normalizer, deterministic PII redaction, BM25 search & OASIS `.odt` ODF 1.3 structure)
  3. Challenges `4b8684bb` & `2df27754` — 4-8 GB VRAM Grounded Smart Researcher Assistant
     (calibrated abstention over hallucination + Q15 non-Anglophone OEM cultural-coverage alert)
  4. Five Future Best Plans (`PLAN-01` through `PLAN-05`) Strategic Portfolio & Reuse Matrix

Run interactively:
    uv run --no-sync marimo edit notebooks/02_hmgcc_multi_challenge_atlas.py --port 2719
Validate cell DAG:
    uv run --no-sync marimo check notebooks/02_hmgcc_multi_challenge_atlas.py
"""

import marimo

__generated_with = "0.26.1"
app = marimo.App(
    width="full",
    app_title="UK OFFICIAL — HMGCC Multi-Challenge Co-Creation Interactive Atlas",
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

    from agents.fleet import CitedEvidence, smart_assistant_agent
    from agents.security import ClearanceScope
    from meaisinfhoghlaim.hmgcc_poc import (
        MacroTopologicalVerifier,
        SupportedImageFormat,
        evaluate_cohort_benchmark,
        generate_poc_cohort,
    )
    from meaisinfhoghlaim.wargaming_audio import (
        WargamingTranscriptIndex,
        WirelessProtocolForbiddenError,
        synthesize_kriegsspiel_exercise_session,
        validate_wired_audio_topology,
    )

    return (
        CitedEvidence,
        ClearanceScope,
        MacroTopologicalVerifier,
        SupportedImageFormat,
        WargamingTranscriptIndex,
        WirelessProtocolForbiddenError,
        evaluate_cohort_benchmark,
        generate_poc_cohort,
        html,
        mo,
        pd,
        smart_assistant_agent,
        synthesize_kriegsspiel_exercise_session,
        validate_wired_audio_topology,
    )


@app.cell
def header_and_interactive_inputs(html, mo):
    """UKIC OFFICIAL header and cross-challenge interactive controls."""
    css = """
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
      .ic-atlas-hero {
        background: linear-gradient(90deg, #0c213a 0%, #192b50 100%);
        color: #ffffff;
        padding: 1.15rem 1.4rem;
        border-bottom: 4px solid #2b71c7;
        border-radius: 4px;
        margin-top: 0.4rem;
        font-family: "Open Sans", Arial, sans-serif;
      }
      .ic-atlas-hero h1 {
        font-family: "Nunito Sans", Arial, sans-serif;
        font-size: 1.55rem;
        font-weight: 800;
        margin: 0 0 0.25rem 0;
        color: #ffffff;
      }
      .ic-card-note {
        background: #f9fafa;
        border: 1px solid #c4c8cd;
        border-left: 4px solid #1759bc;
        border-radius: 4px;
        padding: 0.85rem 1rem;
        font-family: "Open Sans", Arial, sans-serif;
      }
    </style>
    """

    def official_banner(text: str) -> str:
        return (
            '<div role="banner" aria-label="Protective marking" class="ic-banner-official">'
            '<span class="ic-offscreen">The protective marking of this page is: </span>'
            f"<span>{html.escape(text)}</span></div>"
        )

    wargame_query = mo.ui.text(
        value="SHORAD radar",
        label="Wargaming AAR Natural-Language Search (BM25)",
    )
    wargame_team = mo.ui.dropdown(
        options={
            "All Exercise Cells (Blue + Red + White Umpire)": "ALL",
            "Blue Force Operations & Splinter Rooms": "BLUE",
            "Red Force (OPFOR)": "RED",
            "White Cell / Adjudication Umpires": "WHITE_UMPIRE",
        },
        value="All Exercise Cells (Blue + Red + White Umpire)",
        label="Wargaming Team Filter",
    )
    assistant_mode = mo.ui.dropdown(
        options={
            "1. Grounded Datasheet Analysis (Non-Anglophone OEM Cultural-Gap Banner Q15)": "grounded_non_en",
            "2. Low-Confidence / Insufficient Evidence (Calibrated Abstention Q54)": "abstain_low_conf",
        },
        value="1. Grounded Datasheet Analysis (Non-Anglophone OEM Cultural-Gap Banner Q15)",
        label="4GB-VRAM Smart Assistant Scenario",
    )

    hero_html = f"""
    {css}
    {official_banner("UK OFFICIAL — HMGCC MULTI-CHALLENGE CO-CREATION INTERACTIVE ATLAS")}
    <div class="ic-atlas-hero">
      <h1>HMGCC Multi-Challenge Atlas &amp; Five Future Best Plans Simulator</h1>
      <div style="font-size:0.88rem; color:#cdd5e3;">
        Unified Sovereign Architecture powering Counterfeit Phone X-Ray (<code>78b7c162</code>),
        Wired 18-Speaker Wargaming Audio (<code>a176bba9</code>), and 4GB-VRAM Researcher Assistant (<code>4b8684bb</code> / <code>2df27754</code>)
      </div>
    </div>
    """

    mo.output.replace(
        mo.vstack(
            [
                mo.Html(hero_html),
                mo.hstack([wargame_query, wargame_team, assistant_mode], widths="equal"),
            ]
        )
    )
    return assistant_mode, official_banner, wargame_query, wargame_team


@app.cell
def multi_challenge_simulation(
    CitedEvidence,
    ClearanceScope,
    MacroTopologicalVerifier,
    SupportedImageFormat,
    WargamingTranscriptIndex,
    WirelessProtocolForbiddenError,
    assistant_mode,
    evaluate_cohort_benchmark,
    generate_poc_cohort,
    html,
    mo,
    official_banner,
    pd,
    smart_assistant_agent,
    synthesize_kriegsspiel_exercise_session,
    validate_wired_audio_topology,
    wargame_query,
    wargame_team,
):
    """Execute live simulations across all 4 HMGCC challenges and the 5 Future Best Plans."""
    # 1. Counterfeit Phone X-Ray summary (12 scans quick cohort)
    golden_s, mutated_s = generate_poc_cohort(samples_per_model=2, seed=42)
    xray_bench = evaluate_cohort_benchmark(
        golden_s, mutated_s, verifier=MacroTopologicalVerifier()
    )

    # 2. Wired Wargaming Audio (20 active speakers across 60-player roster)
    diarizer = synthesize_kriegsspiel_exercise_session(active_speakers=20)
    wg_summary = diarizer.summary()
    wg_index = WargamingTranscriptIndex(diarizer.turns)
    team_arg = None if wargame_team.value == "ALL" else wargame_team.value
    search_hits = wg_index.query(wargame_query.value or "command", team=team_arg, limit=8)

    bluetooth_blocked = False
    try:
        validate_wired_audio_topology(["bluetooth_ble"])
    except (WirelessProtocolForbiddenError, ValueError):
        bluetooth_blocked = True

    # 3. 4GB-VRAM Grounded Smart Assistant (`4b8684bb` / `2df27754`)
    if assistant_mode.value == "grounded_non_en":
        ev_items = [
            CitedEvidence(
                source_id="NXP-PMIC-REV4-P14",
                title="PMIC & BMS I2C Bus Architecture Manual",
                snippet="Primary BMS telemetry exposes authentication challenge-response over I2C bus 2 at 0x55.",
                confidence=0.91,
                language="en",
                manufacturer_origin_country="NL",
            ),
            CitedEvidence(
                source_id="TEARDOWN-NOTE-09",
                title="Lab Logic-Analyzer Capture Annotation",
                snippet="Secondary unpopulated debug pads adjacent to shield can route UART0 TX/RX at 1.8V.",
                confidence=0.87,
                language="en",
                manufacturer_origin_country="NL",
            ),
        ]
    else:
        ev_items = [
            CitedEvidence(
                source_id="UNVERIFIED-FRAGMENT-01",
                title="Partial Silkscreen Crop",
                snippet="Illegible laser-etched package marking without pinout schematic.",
                confidence=0.31,
                language="en",
                manufacturer_origin_country="GB",
            )
        ]

    assistant_resp = smart_assistant_agent.run(
        "Identify BMS authentication bus and covert UART tap exposure",
        evidence=ev_items,
        clearance_scope=ClearanceScope.INTERNAL,
    )

    # 4. Five Future Best Plans portfolio matrix
    plans_rows = [
        {
            "plan_code": "PLAN-01",
            "title": "Counterfeit Phone Finder Phase 1 (12w) -> Phase 2 TRL 7/8 Border Force & Mail Freight Pilot",
            "trl_path": "TRL 4 -> TRL 6 -> TRL 7/8",
            "phase1_gbp": 60000,
            "platform_reuse_pct": 92,
            "lead_modules": "meaisinfhoghlaim/hmgcc_poc, dlt_sources/hardware_forensics",
        },
        {
            "plan_code": "PLAN-02",
            "title": "Multi-Modal Hardware Supply-Chain, Cable/Interposer & CNI Electronics Assurance Lab",
            "trl_path": "TRL 4 -> TRL 6/7",
            "phase1_gbp": 75000,
            "platform_reuse_pct": 88,
            "lead_modules": "agents/tools/hmgcc_integrations.py, bonneagar/stacks/{gaffer,cyberchef}",
        },
        {
            "plan_code": "PLAN-03",
            "title": "Sovereign Wired-Only Defence Wargaming Multi-Speaker Audio & AAR Engine",
            "trl_path": "TRL 4 -> TRL 6",
            "phase1_gbp": 60000,
            "platform_reuse_pct": 84,
            "lead_modules": "meaisinfhoghlaim/wargaming_audio, agents/fleet/wargaming_audio_agent.py",
        },
        {
            "plan_code": "PLAN-04",
            "title": "Zero-Egress 4-8 GB VRAM Smart Personal & Intelligence Analyst Workstation",
            "trl_path": "TRL 5 -> TRL 7",
            "phase1_gbp": 60000,
            "platform_reuse_pct": 95,
            "lead_modules": "cocoindex_flows/hmgcc, agents/fleet/smart_assistant_agent.py",
        },
        {
            "plan_code": "PLAN-05",
            "title": "Commercial Dual-Use Spin-Out & Turnkey Sovereign Enclave Appliance",
            "trl_path": "TRL 5 -> TRL 8",
            "phase1_gbp": 120000,
            "platform_reuse_pct": 97,
            "lead_modules": "bonneagar/stacks (18 GOLD_STANDARD stacks), scripts/devops/package-airgap-bundle.sh",
        },
    ]

    tab_xray = mo.vstack(
        [
            mo.md(
                f"### Challenge `78b7c162` — Counterfeit Phone Finder (`total_scans={xray_bench.total_scans}`)\n"
                f"- **Make/Model Accuracy**: `{xray_bench.make_model_accuracy:.2%}` across `{len(xray_bench.supported_models)}` models / `{len(xray_bench.supported_manufacturers)}` OEMs\n"
                f"- **Implant Detection F1**: `{xray_bench.f1_score:.4f}` (`FPR={xray_bench.false_positive_rate:.4f}`, `IoU={xray_bench.mean_bbox_iou:.4f}`)\n"
                f"- **Supported Formats**: `{[f.value for f in SupportedImageFormat]}` (including NEMA `DICOS .dcs`)"
            ),
            mo.ui.table(
                pd.DataFrame(
                    [
                        {"category": k, "recall": v}
                        for k, v in sorted(xray_bench.per_category_recall.items())
                    ]
                ),
                selection=None,
            ),
        ]
    )

    hit_rows = [
        {
            "turn_id": h.turn_id,
            "bm25_score": h.score,
            "team": h.team.value,
            "room": h.room_name,
            "role": h.role_title,
            "asr_conf": h.transcription_confidence,
            "normalized_text": h.normalized_text,
        }
        for h in search_hits
    ]
    tab_wargaming = mo.vstack(
        [
            mo.Html(
                f'<div class="ic-card-note">'
                f'<strong>Challenge a176bba9 — Wired Kriegsspiel Session</strong>: '
                f'Roster=<code>{wg_summary.roster_size}</code> | '
                f'Active Speakers=<code>{wg_summary.distinct_active_speakers}</code> (&ge;18 required) | '
                f'Turns=<code>{wg_summary.total_turns}</code> | '
                f'Acronyms Normalized=<code>{wg_summary.acronyms_normalized_count}</code> | '
                f'PII Redactions=<code>{wg_summary.pii_redactions_count}</code> | '
                f'Bluetooth Blocked Fail-Closed=<code>{bluetooth_blocked}</code>'
                f"</div>"
            ),
            mo.ui.table(pd.DataFrame(hit_rows), selection=None)
            if hit_rows
            else mo.md("_No transcript turns matched the current filter._"),
        ]
    )

    banner_note = assistant_resp.cultural_coverage_banner or "None (corpus language matches hardware origin)"
    tab_assistant = mo.vstack(
        [
            mo.Html(
                f'<div class="ic-card-note">'
                f'<strong>Model</strong>: <code>{html.escape(assistant_resp.model_id)}</code> | '
                f'<strong>Clearance</strong>: <code>{html.escape(assistant_resp.clearance_scope)}</code> | '
                f'<strong>Cloud Egress Allowed</strong>: <code>{assistant_resp.allow_cloud_egress}</code> | '
                f'<strong>Abstained</strong>: <code>{assistant_resp.abstained}</code> | '
                f'<strong>Confidence</strong>: <code>{assistant_resp.confidence:.2f}</code><br/>'
                f'<strong>Q15 Cultural-Coverage Banner</strong>: {html.escape(banner_note)}<br/><br/>'
                f'<strong>Synthesized Response</strong>: {html.escape(assistant_resp.answer)}'
                f"</div>"
            ),
            mo.ui.table(
                pd.DataFrame([{"plausible_hypothesis": h} for h in assistant_resp.plausible_hypotheses]),
                selection=None,
            )
            if assistant_resp.plausible_hypotheses
            else mo.md("_Abstained due to insufficient grounded confidence (hallucination prevented per Q54)._"),
        ]
    )

    tab_plans = mo.vstack(
        [
            mo.md("### Five Future Best Plans (`PLAN-01` through `PLAN-05`) Strategic Execution Matrix"),
            mo.ui.table(pd.DataFrame(plans_rows), selection=None),
        ]
    )

    tabs = mo.ui.tabs(
        {
            "1. Counterfeit Phone X-Ray": tab_xray,
            "2. Wargaming 18-Speaker Audio": tab_wargaming,
            "3. 4GB-VRAM Smart Assistant": tab_assistant,
            "4. Five Future Best Plans": tab_plans,
        }
    )

    mo.vstack(
        [
            tabs,
            mo.Html(
                official_banner(
                    "UK OFFICIAL — MULTI-CHALLENGE SOVEREIGN CO-CREATION ATLAS"
                )
            ),
        ]
    )
    return


if __name__ == "__main__":
    app.run()
