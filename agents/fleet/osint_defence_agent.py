"""Specialist Agent 5: British-Isles Allowlisted UK Defence & Cyber Oversight OSINT Analyst."""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from ..security import ClearanceScope
from ._base import CitedEvidence, HmgccSpecialistAgent


class OsintDefenceAgent(HmgccSpecialistAgent):
    """Queries public allowlisted UK MoD, Dstl, jHub, NCSC, ISC, IPCO & IPT publications."""

    def __init__(self) -> None:
        super().__init__(
            name="osint_defence_agent",
            domain="uk_defence_cyber_osint",
            minimum_clearance=ClearanceScope.PUBLIC,
            model_role="default",
            abstention_threshold=0.55,
        )

    def synthesize_domain_answer(
        self,
        query: str,
        evidence: Sequence[CitedEvidence],
        *,
        extra_context: Mapping[str, Any] | None = None,
    ) -> tuple[str, Sequence[str], Sequence[str]]:
        answer = (
            f"British-Isles Public OSINT Briefing for '{query}': {evidence[0].snippet} "
            f"(allowlisted source: {evidence[0].source_url})."
        )
        hypotheses = [f"Official Publication [{e.source_id}]: {e.title}" for e in evidence[:3]]
        next_steps = [
            "Verify every cited URL remains in dlt_sources/common/osint_allowlist.yaml before corpus refresh.",
        ]
        return answer, hypotheses, next_steps


osint_defence_agent = OsintDefenceAgent()

__all__ = ["OsintDefenceAgent", "osint_defence_agent"]
