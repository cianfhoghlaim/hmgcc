"""HMGCC Co-Creation Challenges, 114-Q&A Invariants, UKRI TRL 1-9 Gates & W1-W12 Milestones DLT Source."""
from __future__ import annotations

from collections.abc import Iterator
from datetime import UTC, datetime
from typing import Any

import dlt

HMGCC_PORTAL_URL = "https://www.hmgcc.gov.uk/"
RTAU_BIAS_GUIDANCE_URL = "https://rtau.blog.gov.uk/category/bias/"
MOD_WARGAMING_BLOG_URL = (
    "https://cyberandspecialistoperationscommand.blog.gov.uk/2024/03/19/"
    "8-facts-to-level-up-your-knowledge-on-wargames/"
)

HMGCC_CHALLENGE_CATALOG: tuple[dict[str, Any], ...] = (
    {
        "challenge_id": "hmgcc_78b7c162_counterfeit_phone_finder",
        "document_hash_prefix": "78b7c162_723371b5_1796036144",
        "title": "Counterfeit phone finder",
        "status": "active_jan14_2027_bid",
        "sponsors": "HMGCC Co-Creation & Dstl (contracted via Cranfield University)",
        "budget_gbp_ex_vat": 60000,
        "duration_weeks": 12,
        "minimum_trl": 5,
        "target_trl": 6,
        "stage1_opens": "2026-12-07",
        "stage1_closes": "2027-01-14",
        "stage1_page_limit": 1,
        "stage2_opens": "2027-01-22",
        "stage2_closes": "2027-02-04",
        "stage2_page_limit": 6,
        "pitch_day_date": "2027-03-02",
        "target_kickoff_date": "2027-03-19",
        "airgap_constraint": "Develop with cloud permitted; sponsors deploy on own premises with zero public cloud access.",
        "ip_terms": "Solution provider retains exclusive IP; Authority granted non-exclusive royalty-free licence including open-format training dataset.",
        "summary": (
            "12-week, £60,000 (ex VAT) HMGCC & Dstl Co-Creation challenge recognising mobile phone make/model "
            "and flagging counterfeit or modified electronic goods from 2D/3D X-ray freight scans."
        ),
        "description": (
            ">=6 phone models across >=3 manufacturers (desirable 12 models across >=4 OEMs and >80% accuracy); "
            "HIF/DICOS/JPEG/TIFF/BMP support; calibrated confidence score; visual heatmap/component overlay; "
            "retrainable without major redevelopment; royalty-free open-format training dataset handover."
        ),
        "source_url": HMGCC_PORTAL_URL,
    },
    {
        "challenge_id": "hmgcc_4b8684bb_smart_personal_assistant_security_researchers",
        "document_hash_prefix": "4b8684bb_03e2305e_1772801328",
        "title": "Smart personal assistant for security researchers",
        "status": "historical_reference_2026",
        "sponsors": "HMGCC Co-Creation & Dstl (contracted via Cranfield University)",
        "budget_gbp_ex_vat": 60000,
        "duration_weeks": 12,
        "minimum_trl": 6,
        "target_trl": 6,
        "stage1_opens": "2026-03-16",
        "stage1_closes": "2026-05-07",
        "stage1_page_limit": 6,
        "stage2_opens": "2026-03-16",
        "stage2_closes": "2026-05-07",
        "stage2_page_limit": 6,
        "pitch_day_date": "2026-06-02",
        "target_kickoff_date": "2026-07-01",
        "airgap_constraint": "Standalone laptop operation without internet connection (4-8GB VRAM laptop or on-prem OpenAI-compatible open-weights endpoint).",
        "ip_terms": "Solution provider retains exclusive IP; Authority granted non-exclusive royalty-free licence.",
        "summary": (
            "Standalone offline assistant ingesting manuals, schematics, datasheets, images, and handwritten annotations "
            "beyond off-the-shelf RAG with multi-week ACID session memory."
        ),
        "description": (
            "Validates responses before publishing, cites primary sources with confidence scores, adapts to researcher "
            "preferences, translates non-English datasheets offline, and mitigates cultural/language corpus biases."
        ),
        "source_url": RTAU_BIAS_GUIDANCE_URL,
    },
    {
        "challenge_id": "hmgcc_2df27754_smart_assistant_clarification_qa",
        "document_hash_prefix": "2df27754_aa669c80_1777361117",
        "title": "Smart personal assistant for security researchers — Clarification Q&A (114 Questions)",
        "status": "historical_house_preferences_2026",
        "sponsors": "HMGCC Co-Creation & Dstl",
        "budget_gbp_ex_vat": 60000,
        "duration_weeks": 12,
        "minimum_trl": 6,
        "target_trl": 6,
        "stage1_opens": "2026-03-16",
        "stage1_closes": "2026-04-17",
        "stage1_page_limit": 6,
        "stage2_opens": "2026-04-28",
        "stage2_closes": "2026-05-07",
        "stage2_page_limit": 6,
        "pitch_day_date": "2026-06-02",
        "target_kickoff_date": "2026-07-01",
        "airgap_constraint": "Self-contained from first use on Windows 11 / Ubuntu / vSphere; zero Bluetooth/camera/mic on portable devices; zero online frontier models.",
        "ip_terms": "No restrictions on OSS licences; auditable dependency tree prioritized.",
        "summary": (
            "114 official HMGCC Co-Creation Q&A responses defining engineering expectations across air-gapped deployment, "
            "hardware budgets, Agile 3x4-week sprint reviews, and abstention over hallucination."
        ),
        "description": (
            "Establishes rapid re-indexing over air-gapped fine-tuning, ACID crash-resilient local storage, "
            "multi-hypothesis presentation, and corpus-level cultural/language coverage alerts."
        ),
        "source_url": HMGCC_PORTAL_URL,
    },
    {
        "challenge_id": "hmgcc_a176bba9_defence_wargaming_audio_transcription",
        "document_hash_prefix": "a176bba9_de078709_1777299087",
        "title": "Automated audio capture and transcription for Defence wargaming",
        "status": "historical_reference_2026",
        "sponsors": "HMGCC Co-Creation, jHub & UK Ministry of Defence (contracted via Cranfield University)",
        "budget_gbp_ex_vat": 60000,
        "duration_weeks": 12,
        "minimum_trl": 6,
        "target_trl": 6,
        "stage1_opens": "2026-05-11",
        "stage1_closes": "2026-06-11",
        "stage1_page_limit": 6,
        "stage2_opens": "2026-05-11",
        "stage2_closes": "2026-06-11",
        "stage2_page_limit": 6,
        "pitch_day_date": "2026-07-01",
        "target_kickoff_date": "2026-08-01",
        "airgap_constraint": "Classified environment: zero internet/cloud and strictly wired microphones & compute (Bluetooth prohibited).",
        "ip_terms": "Solution provider retains exclusive IP; Authority granted non-exclusive royalty-free licence.",
        "summary": (
            "Full wired hardware + software TRL 6 prototype capturing 12-hour continuous wargame audio with real-time "
            "diarization across >=18 simultaneous speakers and 60 players."
        ),
        "description": (
            "Attributes turns to command roles (e.g. Blue Team Leader), normalizes military acronyms, scores confidence, "
            "anonymises PII, supports natural-language AAR query, and exports OpenDocument Text (.odt)."
        ),
        "source_url": MOD_WARGAMING_BLOG_URL,
    },
)

HMGCC_CLARIFICATION_INVARIANTS: tuple[dict[str, Any], ...] = (
    {
        "invariant_id": "qa_02_23_48_hardware_4_8gb_vram_or_onprem_70b",
        "qa_numbers": "Q2, Q8, Q23, Q45, Q48, Q58",
        "title": "4-8 GB VRAM Laptop Self-Contained Floor + On-Prem OpenAI-Compatible Scale-Up",
        "policy_rule": "Must run offline away from closed-source cloud models on a 4-8 GB VRAM Windows 11 / Ubuntu laptop or scale to on-prem OpenAI-compatible open-weights endpoints.",
        "source_url": HMGCC_PORTAL_URL,
    },
    {
        "invariant_id": "qa_04_06_29_fixed_60k_3x4w_agile_sprints",
        "qa_numbers": "Q4, Q6, Q29, Q46",
        "title": "£60,000 Inclusive Cap, Strict 1p/6p Page Limits & 3 x 4-Week Agile Sprints",
        "policy_rule": "All time, materials, overheads, and licences fit inside £60,000 ex-VAT; diagrams/tables/risk logs count inside the 6-page limit; delivery runs in 3 x 4-week sprints with HMGCC SMEs.",
        "source_url": HMGCC_PORTAL_URL,
    },
    {
        "invariant_id": "qa_13_57_62_signed_airgap_updates_and_fast_reindexing",
        "qa_numbers": "Q13, Q57, Q59, Q62, Q72",
        "title": "Self-Contained First Boot, vSphere/USB Signed Updates & Cheap Re-Indexing",
        "policy_rule": "Zero online setup on first boot; updates sideloaded via cryptographically verified USB/vSphere packages; rapid re-indexing preferred over expensive air-gapped model retraining.",
        "source_url": HMGCC_PORTAL_URL,
    },
    {
        "invariant_id": "qa_15_34_cultural_bias_and_structured_graphs_beyond_rag",
        "qa_numbers": "Q15, Q34, Q35",
        "title": "Structured Component Graphs & Cultural/Language Coverage Banners Beyond Naive RAG",
        "policy_rule": "Represent hierarchies (PCB/SBOM graphs) alongside vector search and alert analysts when non-English OEM hardware has English-only documentation.",
        "source_url": RTAU_BIAS_GUIDANCE_URL,
    },
    {
        "invariant_id": "qa_53_54_56_multi_hypothesis_and_explicit_abstention",
        "qa_numbers": "Q12, Q28, Q53, Q54, Q56",
        "title": "Multiple Plausible Hypotheses & Explicit Deferral Over Hallucination",
        "policy_rule": "Surface multiple plausible evidence-backed hypotheses when ambiguous, and explicitly state 'Not enough information' when evidence is insufficient.",
        "source_url": HMGCC_PORTAL_URL,
    },
    {
        "invariant_id": "qa_43_63_67_zero_cloud_frontier_wired_only_acid_storage",
        "qa_numbers": "Q43, Q60, Q63, Q67",
        "title": "Zero Online Frontier Models, Wired-Only Peripherals & Crash-Resilient ACID Storage",
        "policy_rule": "Online commercial frontier LLMs are prohibited at runtime; mobile/field hardware forbids Bluetooth/cameras/mics; local databases must be ACID crash-resilient.",
        "source_url": HMGCC_PORTAL_URL,
    },
)

HMGCC_UKRI_TRL_GATES: tuple[dict[str, Any], ...] = (
    {"trl_level": 1, "ukri_title": "Basic principles observed and reported", "hmgcc_gate_role": "foundational_physics", "poc_evidence": "Beer-Lambert polychromatic X-ray attenuation & Alvarez-Macovski dual-energy Z_eff equations."},
    {"trl_level": 2, "ukri_title": "Technology concept or application formulated", "hmgcc_gate_role": "concept_formulation", "poc_evidence": "Macro-topological PCB graph verification & royalty-free ECAD procedural threat-mutation design."},
    {"trl_level": 3, "ukri_title": "Analytical and experimental critical function or characteristic proof-of-concept", "hmgcc_gate_role": "critical_function_poc", "poc_evidence": "Working Beer-Lambert radiograph synthesizer + 4-class covert implant mutator validated in pytest."},
    {"trl_level": 4, "ukri_title": "Technology basic validation in a laboratory environment", "hmgcc_gate_role": "day0_condensed_poc_baseline", "poc_evidence": "60-scan Day-0 benchmark (100% make/model accuracy, F1=1.0, ~31 ms/scan) + Bailo/Gaffer/Stroom/CyberChef/NCSC bundle."},
    {"trl_level": 5, "ukri_title": "Technology basic validation in a relevant environment", "hmgcc_gate_role": "counterfeit_phone_finder_minimum_12_week_floor", "poc_evidence": "Sprint 2 (Week 8) validation across >=12 smartphone models (5 OEMs) in HIF/DICOS/JPEG/TIFF/BMP conveyor scans."},
    {"trl_level": 6, "ukri_title": "Technology model or prototype demonstration in a relevant environment", "hmgcc_gate_role": "week12_target_handover_deliverable", "poc_evidence": "Sprint 3 (Week 12) air-gapped Ubuntu/Win11/vSphere demonstrator + royalty-free dataset handover exceeding TRL 5 floor."},
    {"trl_level": 7, "ukri_title": "Technology prototype demonstration in an operational environment", "hmgcc_gate_role": "phase2_follow_on_border_pilot", "poc_evidence": "Plan 1 Phase 2 UK Border Force / mail-hub live freight-scanner trial."},
    {"trl_level": 8, "ukri_title": "Actual technology completed and qualified through test and demonstration", "hmgcc_gate_role": "dual_use_commercial_qualification", "poc_evidence": "Dual-use electronics supply-chain QA & scanner OEM integration qualification."},
    {"trl_level": 9, "ukri_title": "Actual technology qualified through successful mission operations", "hmgcc_gate_role": "operational_mission_deployment", "poc_evidence": "Sustained sovereign border/customs & CNI supply-chain screening operations."},
)

HMGCC_TWELVE_WEEK_WORK_PACKAGES: tuple[dict[str, Any], ...] = (
    {
        "work_package_id": "WP1_W1_W2_REQUIREMENTS_AND_OPEN_ECAD_LIBRARY",
        "sprint": "Sprint 1 (Weeks 1-4)",
        "weeks": "W1-W2",
        "trl_progression": "TRL 4 -> TRL 4+",
        "budget_allocation_gbp": 9500,
        "poc_module": "meaisinfhoghlaim.hmgcc_poc.physics_xray_synth + dlt_sources.hardware_forensics",
        "deliverable": "HMGCC SME onboarding, >=12-phone / 5-OEM open ECAD macro-geometry baseline, and Bailo v2 Data Card IP firewall.",
    },
    {
        "work_package_id": "WP2_W3_W4_PHYSICS_SYNTHESIS_AND_MULTI_FORMAT_CORPUS",
        "sprint": "Sprint 1 (Weeks 1-4)",
        "weeks": "W3-W4",
        "trl_progression": "TRL 4+ -> TRL 5 (entry)",
        "budget_allocation_gbp": 10500,
        "poc_module": "meaisinfhoghlaim.hmgcc_poc.threat_mutator + DICOS/HIF codecs",
        "deliverable": "gVirtualXRay / Beer-Lambert multi-angle & partial-occlusion X-ray dataset in HIF, DICOS (.dcs), JPEG, TIFF, BMP, and PNG.",
    },
    {
        "work_package_id": "WP3_W5_W6_MACRO_TOPOLOGICAL_VERIFIER_AND_CONFIDENCE",
        "sprint": "Sprint 2 (Weeks 5-8)",
        "weeks": "W5-W6",
        "trl_progression": "TRL 5",
        "budget_allocation_gbp": 11000,
        "poc_module": "meaisinfhoghlaim.hmgcc_poc.topological_verifier + Gaffer PCB graph",
        "deliverable": ">=12-model classifier & 4-class implant verifier (>85% validation accuracy) with calibrated confidence and Gaffer elements.",
    },
    {
        "work_package_id": "WP4_W7_W8_UKIC_EXPLAINABILITY_AND_RAPID_ONBOARDING",
        "sprint": "Sprint 2 (Weeks 5-8)",
        "weeks": "W7-W8",
        "trl_progression": "TRL 5 (verified)",
        "budget_allocation_gbp": 10000,
        "poc_module": "web/apps/hmgcc-console + notebooks/01_counterfeit_phone_xray_workbench.py",
        "deliverable": "UKIC ic-ui-kit operator console with residual heatmaps, component overlays, Gemma 4 textual rationale, and zero-redevelopment model onboarding.",
    },
    {
        "work_package_id": "WP5_W9_W10_AIRGAP_ENCLAVE_AND_HMGCC_OSS_HARDENING",
        "sprint": "Sprint 3 (Weeks 9-12)",
        "weeks": "W9-W10",
        "trl_progression": "TRL 5 -> TRL 6",
        "budget_allocation_gbp": 10000,
        "poc_module": "agents.tools.hmgcc_integrations + bonneagar/stacks/hmgcc-poc/compose.airgap.yaml",
        "deliverable": "Self-contained offline Ubuntu/Win11/vSphere appliance passing 8/8 NCSC Device-Security controls with Stroom OFFICIAL JSONL audit logs.",
    },
    {
        "work_package_id": "WP6_W11_W12_ROYALTY_FREE_HANDOVER_AND_FINAL_REPORT",
        "sprint": "Sprint 3 (Weeks 9-12)",
        "weeks": "W11-W12",
        "trl_progression": "TRL 6 (qualified prototype)",
        "budget_allocation_gbp": 9000,
        "poc_module": "scripts/cli/run_hmgcc_poc_demo.py + Bailo v2 compliance bundle",
        "deliverable": "Sponsor handover of TRL 6 software prototype, open-format royalty-free training dataset, Bailo v2 cards, and technical report (£60,000 total).",
    },
)


def fetch_hmgcc_cocreation_records() -> list[dict[str, Any]]:
    now = datetime.now(UTC).isoformat()
    rows: list[dict[str, Any]] = []
    for item in HMGCC_CHALLENGE_CATALOG:
        md = (
            f"# {item['title']}\n\n"
            f"- **Stage 1 Close**: {item['stage1_closes']} | **Stage 2 Close**: {item['stage2_closes']}\n"
            f"- **Budget**: GBP {item['budget_gbp_ex_vat']:,} (ex VAT) | **Duration**: {item['duration_weeks']} weeks\n"
            f"- **TRL Gate**: Minimum TRL {item['minimum_trl']} -> Target TRL {item['target_trl']}\n\n"
            f"## Summary\n{item['summary']}\n\n## Details\n{item['description']}"
        )
        rows.append(
            {
                **item,
                "markdown_text": md,
                "content_text": f"{item['summary']} {item['description']}",
                "ingested_at": now,
            }
        )
    return rows


@dlt.source(name="hmgcc_cocreation_catalog")
def hmgcc_cocreation_catalog_source():
    now = datetime.now(UTC).isoformat()

    @dlt.resource(
        name="hmgcc_cocreation_challenges",
        write_disposition="merge",
        primary_key=["challenge_id"],
    )
    def hmgcc_cocreation_challenges() -> Iterator[dict[str, Any]]:
        yield from fetch_hmgcc_cocreation_records()

    @dlt.resource(
        name="hmgcc_clarification_invariants",
        write_disposition="merge",
        primary_key=["invariant_id"],
    )
    def hmgcc_clarification_invariants() -> Iterator[dict[str, Any]]:
        for row in HMGCC_CLARIFICATION_INVARIANTS:
            yield {
                **row,
                "markdown_text": f"# {row['title']} ({row['qa_numbers']})\n\n{row['policy_rule']}",
                "content_text": row["policy_rule"],
                "ingested_at": now,
            }

    @dlt.resource(
        name="hmgcc_ukri_trl_gates",
        write_disposition="merge",
        primary_key=["trl_level"],
    )
    def hmgcc_ukri_trl_gates() -> Iterator[dict[str, Any]]:
        for row in HMGCC_UKRI_TRL_GATES:
            yield {**row, "source_url": HMGCC_PORTAL_URL, "ingested_at": now}

    @dlt.resource(
        name="hmgcc_twelve_week_work_packages",
        write_disposition="merge",
        primary_key=["work_package_id"],
    )
    def hmgcc_twelve_week_work_packages() -> Iterator[dict[str, Any]]:
        for row in HMGCC_TWELVE_WEEK_WORK_PACKAGES:
            yield {**row, "source_url": HMGCC_PORTAL_URL, "ingested_at": now}

    return (
        hmgcc_cocreation_challenges,
        hmgcc_clarification_invariants,
        hmgcc_ukri_trl_gates,
        hmgcc_twelve_week_work_packages,
    )


__all__ = [
    "HMGCC_CHALLENGE_CATALOG",
    "HMGCC_CLARIFICATION_INVARIANTS",
    "HMGCC_PORTAL_URL",
    "HMGCC_TWELVE_WEEK_WORK_PACKAGES",
    "HMGCC_UKRI_TRL_GATES",
    "MOD_WARGAMING_BLOG_URL",
    "RTAU_BIAS_GUIDANCE_URL",
    "fetch_hmgcc_cocreation_records",
    "hmgcc_cocreation_catalog_source",
]
