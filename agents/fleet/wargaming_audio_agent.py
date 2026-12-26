"""Specialist Agent 2: Wired-Only Defence Wargaming Multi-Speaker Audio & AAR Analyst (`a176bba9`)."""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from ..security import ClearanceScope
from ._base import CitedEvidence, HmgccSpecialistAgent


class WargamingAudioAgent(HmgccSpecialistAgent):
    """Classified air-gapped wargaming transcript & speaker-role decision analyst."""

    def __init__(self) -> None:
        super().__init__(
            name="wargaming_audio_agent",
            domain="wargaming_audio_transcription",
            minimum_clearance=ClearanceScope.RESTRICTED,
            model_role="default",
            abstention_threshold=0.60,
        )

    def synthesize_domain_answer(
        self,
        query: str,
        evidence: Sequence[CitedEvidence],
        *,
        extra_context: Mapping[str, Any] | None = None,
    ) -> tuple[str, Sequence[str], Sequence[str]]:
        ctx = dict(extra_context or {})
        speaker_count = int(ctx.get("active_speakers", 18))
        answer = (
            f"Wired-only wargaming AAR analysis ({speaker_count} simultaneous speaker channels, "
            f"zero Bluetooth/cloud, PII-anonymised): '{evidence[0].snippet}'."
        )
        hypotheses = [
            f"Turn Evidence [{e.source_id}]: {e.title} — {e.snippet}"
            for e in evidence[:3]
        ]
        next_steps = [
            "Export verified turn log to OpenDocument Text (.odt) alongside raw wired PCM archive.",
            "Record umpire sign-off in local Stroom OFFICIAL event log.",
        ]
        return answer, hypotheses, next_steps


wargaming_audio_agent = WargamingAudioAgent()

__all__ = ["WargamingAudioAgent", "wargaming_audio_agent"]
