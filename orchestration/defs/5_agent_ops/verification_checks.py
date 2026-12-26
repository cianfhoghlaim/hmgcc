"""Stage 5 — Agent Ops & Governance Checks: 12-Week Readiness Report + TRL / IP / Air-Gap `@asset_check`s."""
from __future__ import annotations

from typing import Any

import dagster as dg

from agents.fleet import CitedEvidence, root_agent
from agents.security import ClearanceScope, get_clearance_policy


@dg.asset(
    group_name="5_agent_ops",
    deps=[
        "cocoindex_hmgcc_challenge_chunks",
        "cocoindex_hardware_forensics_chunks",
        "cocoindex_defence_osint_chunks",
    ],
    description="Synthesizes 12-Week TRL 4 -> TRL 6 Readiness Report and dispatches HMGCC root orchestrator.",
)
def twelve_week_trl_readiness_report(
    dlt_hmgcc_cocreation_catalog: dict[str, Any],
    bailo_v2_compliance_cards: dict[str, Any],
    airgap_enclave_posture: dict[str, Any],
    motherduck_federated_dive_snapshots: dict[str, Any],
) -> dict[str, Any]:
    policy = get_clearance_policy(ClearanceScope.INTERNAL)
    agent_resp, stroom_evt = root_agent.dispatch(
        "Assess Counterfeit Phone Finder X-ray prototype readiness for 14 Jan 2027 bid",
        evidence=[
            CitedEvidence(
                source_id="78b7c162_brief",
                title="Counterfeit Phone Finder Official Brief",
                snippet="12-week £60,000 prototype reaching >=TRL 5 across >=12 phone models and 5 OEMs.",
                confidence=0.98,
            )
        ],
        clearance_scope=ClearanceScope.INTERNAL,
    )
    trl_meta = bailo_v2_compliance_cards["modelCard"]["trlLevel"]
    return {
        "current_trl": int(trl_meta["currentTrl"]),
        "minimum_required_trl": int(trl_meta["minimumRequiredTrl"]),
        "target_12_week_trl": int(trl_meta["target12WeekTrl"]),
        "exceeds_minimum_trl": bool(trl_meta["exceedsMinimumTrl"]),
        "all_deliverable_royalty_free": bool(bailo_v2_compliance_cards["allDeliverableRoyaltyFree"]),
        "airgap_status": airgap_enclave_posture["status"],
        "allow_cloud_egress": policy.allow_cloud_egress,
        "total_sprint_budget_gbp": motherduck_federated_dive_snapshots["cocreation_portfolio"]["total_budget_gbp_ex_vat"],
        "work_package_count": len(dlt_hmgcc_cocreation_catalog["work_packages"]),
        "agent_dispatch_model": agent_resp.model_id,
        "stroom_dispatch_event_id": stroom_evt["EventId"],
    }


@dg.asset_check(
    asset=dg.AssetKey("bailo_v2_compliance_cards"),
    description="Verifies 100% royalty-free IP separation (zero benchmark_only contamination in handover cards).",
)
def check_royalty_free_ip_firewall(bailo_v2_compliance_cards: dict[str, Any]) -> dg.AssetCheckResult:
    passed = bool(bailo_v2_compliance_cards.get("allDeliverableRoyaltyFree"))
    return dg.AssetCheckResult(
        passed=passed,
        metadata={"sha256Digest": bailo_v2_compliance_cards.get("sha256Digest", "")},
    )


@dg.asset_check(
    asset=dg.AssetKey("twelve_week_trl_readiness_report"),
    description="Verifies 12-week target TRL meets or exceeds HMGCC Co-Creation TRL 5 floor within £60,000 cap.",
)
def check_trl5_minimum_gate(twelve_week_trl_readiness_report: dict[str, Any]) -> dg.AssetCheckResult:
    tgt = int(twelve_week_trl_readiness_report["target_12_week_trl"])
    budget = int(twelve_week_trl_readiness_report["total_sprint_budget_gbp"])
    passed = tgt >= 5 and budget <= 60000
    return dg.AssetCheckResult(
        passed=passed,
        metadata={"target_12_week_trl": tgt, "total_sprint_budget_gbp": budget},
    )


@dg.asset_check(
    asset=dg.AssetKey("airgap_enclave_posture"),
    description="Verifies NCSC/HMGCC wired air-gap workstation compliance (no Wi-Fi/BLE, zero cloud egress).",
)
def check_zero_cloud_egress_airgap(airgap_enclave_posture: dict[str, Any]) -> dg.AssetCheckResult:
    passed = (
        airgap_enclave_posture.get("status") == "compliant"
        and float(airgap_enclave_posture.get("complianceScore", 0.0)) == 1.0
    )
    return dg.AssetCheckResult(
        passed=passed,
        metadata={"complianceScore": float(airgap_enclave_posture.get("complianceScore", 0.0))},
    )


AGENT_OPS_ASSETS = [twelve_week_trl_readiness_report]
AGENT_OPS_CHECKS = [
    check_royalty_free_ip_firewall,
    check_trl5_minimum_gate,
    check_zero_cloud_egress_airgap,
]

__all__ = [
    "AGENT_OPS_ASSETS",
    "AGENT_OPS_CHECKS",
    "check_royalty_free_ip_firewall",
    "check_trl5_minimum_gate",
    "check_zero_cloud_egress_airgap",
    "twelve_week_trl_readiness_report",
]
