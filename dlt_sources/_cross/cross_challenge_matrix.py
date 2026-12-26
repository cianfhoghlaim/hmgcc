"""Cross-challenge HMGCC architecture & capability join matrix (`dlt_sources._cross`)."""
from __future__ import annotations

from collections.abc import Iterator
from datetime import UTC, datetime
from typing import Any

import dlt

CROSS_CHALLENGE_CAPABILITY_MATRIX: tuple[dict[str, Any], ...] = (
    {
        "capability_id": "zero_egress_airgap_enclave",
        "challenges_served": ["78b7c162", "4b8684bb", "2df27754", "a176bba9"],
        "platform_modules": ["agents.security", "bonneagar/stacks/hmgcc-poc/compose.airgap.yaml"],
        "oss_integration": "NCSC Device-Security-Guidance + Unsloth Gemma 4 (:8888)",
        "trl_readiness": 6,
        "source_url": "https://www.hmgcc.gov.uk/",
    },
    {
        "capability_id": "royalty_free_ip_and_bailo_governance",
        "challenges_served": ["78b7c162", "4b8684bb", "a176bba9"],
        "platform_modules": ["agents.tools.hmgcc_integrations", "dlt_sources.hardware_forensics"],
        "oss_integration": "GCHQ Bailo v2 Model Card & Data Card",
        "trl_readiness": 6,
        "source_url": "https://www.hmgcc.gov.uk/",
    },
    {
        "capability_id": "macro_topological_graph_verification",
        "challenges_served": ["78b7c162", "4b8684bb"],
        "platform_modules": ["meaisinfhoghlaim.hmgcc_poc", "agents.tools.hmgcc_integrations"],
        "oss_integration": "GCHQ Gaffer v2.3.2 Entity & Edge Graph + gVirtualXRay BSD-3",
        "trl_readiness": 5,
        "source_url": "https://www.hmgcc.gov.uk/",
    },
    {
        "capability_id": "structured_official_audit_and_hitl",
        "challenges_served": ["78b7c162", "4b8684bb", "2df27754", "a176bba9"],
        "platform_modules": ["agents.tools.hmgcc_integrations", "agents.fleet.root_agent"],
        "oss_integration": "GCHQ Stroom event-logging:v4.2 + GCHQ CyberChef HITL + UKIC ic-ui-kit",
        "trl_readiness": 6,
        "source_url": "https://www.hmgcc.gov.uk/",
    },
)


@dlt.source(name="hmgcc_cross_challenge_matrix")
def hmgcc_cross_challenge_matrix_source():
    now = datetime.now(UTC).isoformat()

    @dlt.resource(
        name="cross_challenge_capabilities",
        write_disposition="merge",
        primary_key=["capability_id"],
    )
    def cross_challenge_capabilities() -> Iterator[dict[str, Any]]:
        for row in CROSS_CHALLENGE_CAPABILITY_MATRIX:
            yield {**row, "ingested_at": now}

    return (cross_challenge_capabilities,)


__all__ = ["CROSS_CHALLENGE_CAPABILITY_MATRIX", "hmgcc_cross_challenge_matrix_source"]
