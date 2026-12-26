"""Wired-Only Air-Gapped Defence Wargaming Audio & Diarization Module (`a176bba9`)."""

from __future__ import annotations

from .diarizer import (
    StreamingWargamingDiarizer,
    build_sixty_player_kriegsspiel_roster,
    synthesize_kriegsspiel_exercise_session,
    validate_wired_audio_topology,
)
from .models import (
    DiarizedTranscriptTurn,
    RawStreamingAudioChunk,
    TranscriptSearchHit,
    WargameTeam,
    WargamingPlayerProfile,
    WargamingSessionSummary,
    WiredInterconnectType,
    WirelessProtocolForbiddenError,
)
from .odt_exporter import (
    ODT_MIMETYPE,
    export_session_to_odt,
    inspect_odt_document,
)
from .search import WargamingTranscriptIndex
from .terminology_and_pii import (
    MilitaryTerminologyNormalizer,
    redact_wargaming_pii,
)

__all__ = [
    "ODT_MIMETYPE",
    "DiarizedTranscriptTurn",
    "MilitaryTerminologyNormalizer",
    "RawStreamingAudioChunk",
    "StreamingWargamingDiarizer",
    "TranscriptSearchHit",
    "WargameTeam",
    "WargamingPlayerProfile",
    "WargamingSessionSummary",
    "WargamingTranscriptIndex",
    "WiredInterconnectType",
    "WirelessProtocolForbiddenError",
    "build_sixty_player_kriegsspiel_roster",
    "export_session_to_odt",
    "inspect_odt_document",
    "redact_wargaming_pii",
    "synthesize_kriegsspiel_exercise_session",
    "validate_wired_audio_topology",
]
