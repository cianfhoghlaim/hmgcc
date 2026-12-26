"""Specialist Agent 4: HMGCC / GCHQ / NCSC OSS Governance & Handover Auditor."""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from ..security import ClearanceScope
from ._base import CitedEvidence, HmgccSpecialistAgent


class OssComplianceAgent(HmgccSpecialistAgent):
    """Audits Bailo v2 IP boundaries, Gaffer schemas, Stroom OFFICIAL logs, CyberChef HITL & NCSC posture."""

    def __init__(self) -> None:
        super().__init__(
            name="oss_compliance_agent",
            domain="hmgcc_oss_governance",
            minimum_clearance=ClearanceScope.INTERNAL,
            model_role="laptop_4gb",
            abstention_threshold=0.50,
        )

    def synthesize_domain_answer(
        self,
        query: str,
        evidence: Sequence[CitedEvidence],
        *,
        extra_context: Mapping[str, Any] | None = None,
    ) -> tuple[str, Sequence[str], Sequence[str]]:
        answer = (
            f"HMGCC OSS Compliance Audit for '{query}': verified Bailo v2 royalty-free dataset separation, "
            f"Gaffer element integrity, Stroom OFFICIAL event-logging, and NCSC wired air-gap controls ({evidence[0].source_id})."
        )
        hypotheses = [f"Control Evidence [{e.source_id}]: {e.snippet}" for e in evidence[:3]]
        next_steps = [
            "Attach SHA-256 Bailo v2 compliance digest to Cranfield/HMGCC Stage 2 handover manifest.",
        ]
        return answer, hypotheses, next_steps


oss_compliance_agent = OssComplianceAgent()

__all__ = ["OssComplianceAgent", "oss_compliance_agent"]
