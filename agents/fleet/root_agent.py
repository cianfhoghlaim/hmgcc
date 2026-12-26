"""Root HMGCC Multi-Agent Orchestrator dispatching across the 5 specialist agents."""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from ..security import ClearanceScope
from ..tools.hmgcc_integrations import build_stroom_audit_event
from ._base import CitedEvidence, GroundedAgentResponse, HmgccSpecialistAgent
from .osint_defence_agent import osint_defence_agent
from .oss_compliance_agent import oss_compliance_agent
from .smart_assistant_agent import smart_assistant_agent
from .wargaming_audio_agent import wargaming_audio_agent
from .xray_forensics_agent import xray_forensics_agent

ROUTING_KEYWORDS: tuple[tuple[tuple[str, ...], HmgccSpecialistAgent], ...] = (
    (
        ("wargam", "audio", "speaker", "diariz", "odt", "kriegsspiel", "microphone", "a176bba9"),
        wargaming_audio_agent,
    ),
    (
        ("bailo", "gaffer", "stroom", "cyberchef", "ncsc", "tlv", "edid", "trl", "royalty-free", "compliance"),
        oss_compliance_agent,
    ),
    (
        ("xray", "x-ray", "phone", "counterfeit", "implant", "pcb", "bga", "beer-lambert", "dicos", "hif", "78b7c162"),
        xray_forensics_agent,
    ),
    (
        ("osint", "dstl", "jhub", "jsp", "jdp", "ipco", "isc", "ipt", "doctrine"),
        osint_defence_agent,
    ),
    (
        ("schematic", "datasheet", "teardown", "ics", "plc", "bias", "uart", "spi", "4b8684bb", "2df27754"),
        smart_assistant_agent,
    ),
)


class HmgccRootOrchestrator:
    """Deterministic keyword & modality router across the 5 HMGCC specialist agents."""

    def __init__(self) -> None:
        self.name = "hmgcc_root_agent"
        self.specialists: dict[str, HmgccSpecialistAgent] = {
            xray_forensics_agent.name: xray_forensics_agent,
            wargaming_audio_agent.name: wargaming_audio_agent,
            smart_assistant_agent.name: smart_assistant_agent,
            oss_compliance_agent.name: oss_compliance_agent,
            osint_defence_agent.name: osint_defence_agent,
        }

    def select_specialist(self, query: str, *, preferred_agent: str | None = None) -> HmgccSpecialistAgent:
        if preferred_agent and preferred_agent in self.specialists:
            return self.specialists[preferred_agent]
        lower_q = query.lower()
        for keywords, agent in ROUTING_KEYWORDS:
            if any(kw in lower_q for kw in keywords):
                return agent
        return smart_assistant_agent

    def dispatch(
        self,
        query: str,
        *,
        evidence: Sequence[CitedEvidence | Mapping[str, Any]] | None = None,
        preferred_agent: str | None = None,
        clearance_scope: ClearanceScope | str | None = None,
        unsloth_base_url: str | None = None,
        operator_id: str = "analyst@hmgcc.local",
        extra_context: Mapping[str, Any] | None = None,
    ) -> tuple[GroundedAgentResponse, dict[str, Any]]:
        specialist = self.select_specialist(query, preferred_agent=preferred_agent)
        response = specialist.run(
            query,
            evidence=evidence,
            clearance_scope=clearance_scope,
            unsloth_base_url=unsloth_base_url,
            extra_context=extra_context,
        )
        audit_event = build_stroom_audit_event(
            event_type_id="AGENT_FLEET_DISPATCH",
            description=f"Dispatched query to {specialist.name} (abstained={response.abstained})",
            user_id=operator_id,
            classification="OFFICIAL",
            hitl_confirmed=True,
            object_type="HmgccSpecialistAgent",
            object_id=specialist.name,
            object_name=specialist.domain,
            data_fields={
                "clearanceScope": response.clearance_scope,
                "modelId": response.model_id,
                "confidence": response.confidence,
                "abstained": response.abstained,
                "citationCount": len(response.citations),
            },
        )
        return response, audit_event


root_agent = HmgccRootOrchestrator()

__all__ = ["ROUTING_KEYWORDS", "HmgccRootOrchestrator", "root_agent"]
