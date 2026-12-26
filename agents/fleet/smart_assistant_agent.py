"""Specialist Agent 3: Offline 4-8GB VRAM Smart Security Researcher Assistant (`4b8684bb` / `2df27754`)."""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from ..security import ClearanceScope
from ._base import CitedEvidence, HmgccSpecialistAgent


class SmartAssistantAgent(HmgccSpecialistAgent):
    """Hardware teardown & ICS schematic researcher assistant with cultural-bias & deferral guards."""

    def __init__(self) -> None:
        super().__init__(
            name="smart_assistant_agent",
            domain="hardware_teardown_research",
            minimum_clearance=ClearanceScope.INTERNAL,
            model_role="laptop_4gb",
            abstention_threshold=0.58,
        )

    def synthesize_domain_answer(
        self,
        query: str,
        evidence: Sequence[CitedEvidence],
        *,
        extra_context: Mapping[str, Any] | None = None,
    ) -> tuple[str, Sequence[str], Sequence[str]]:
        citations_str = ", ".join(e.source_id for e in evidence)
        answer = (
            f"Teardown architecture synthesis for '{query}' grounded across [{citations_str}]: "
            f"{evidence[0].snippet}"
        )
        hypotheses = [
            f"Plausible Architectural Theory {idx + 1} ({e.source_id}, conf={e.confidence:.2f}): {e.snippet}"
            for idx, e in enumerate(evidence[:3])
        ]
        next_steps = [
            "Cross-check UART/SPI/I2C/JTAG pinouts against primary manufacturer schematic.",
            "Persist finding in local ACID DuckLake session memory for multi-week continuity.",
        ]
        return answer, hypotheses, next_steps


smart_assistant_agent = SmartAssistantAgent()

__all__ = ["SmartAssistantAgent", "smart_assistant_agent"]
