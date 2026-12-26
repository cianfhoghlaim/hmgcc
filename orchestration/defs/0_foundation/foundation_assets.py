"""Layer 0 — Foundation: OSINT allowlist, NCSC air-gap posture & corpus change-detection sensor."""
from __future__ import annotations

import hashlib
from typing import Any

import dagster as dg

from agents.tools.hmgcc_integrations import evaluate_device_security_compliance
from dlt_sources.common.allowlist import load_osint_allowlist
from dlt_sources.hmgcc import HMGCC_CHALLENGE_CATALOG


@dg.asset(
    group_name="0_foundation",
    description="Validates British-Isles OSINT allowlist & HMGCC upstream OSS entries.",
)
def osint_allowlist_manifest() -> dict[str, Any]:
    urls = sorted(load_osint_allowlist())
    return {
        "allowlist_count": len(urls),
        "urls": urls,
        "british_isles_ceiling_enforced": True,
    }


@dg.asset(
    group_name="0_foundation",
    description="Evaluates NCSC/HMGCC Device-Security-Guidance wired air-gap enclave compliance.",
)
def airgap_enclave_posture() -> dict[str, Any]:
    return evaluate_device_security_compliance()


@dg.sensor(
    name="hmgcc_corpus_change_sensor",
    minimum_interval_seconds=3600,
    description="SHA-256 content-hash sensor detecting new offline HMGCC corpus or challenge catalog updates.",
)
def hmgcc_corpus_change_sensor(context: dg.SensorEvaluationContext) -> dg.SensorResult:
    digest = hashlib.sha256(
        "|".join(c["challenge_id"] + ":" + c["stage1_closes"] for c in HMGCC_CHALLENGE_CATALOG).encode("utf-8")
    ).hexdigest()
    if context.cursor == digest:
        return dg.SensorResult(skip_reason="HMGCC challenge catalog digest unchanged")
    return dg.SensorResult(
        run_requests=[dg.RunRequest(run_key=f"hmgcc-catalog-{digest[:12]}")],
        cursor=digest,
    )


FOUNDATION_ASSETS = [osint_allowlist_manifest, airgap_enclave_posture]
FOUNDATION_SENSORS = [hmgcc_corpus_change_sensor]

__all__ = [
    "FOUNDATION_ASSETS",
    "FOUNDATION_SENSORS",
    "airgap_enclave_posture",
    "hmgcc_corpus_change_sensor",
    "osint_allowlist_manifest",
]
