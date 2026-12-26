"""Domain models for the Wired-Only Air-Gapped Defence Wargaming Audio Engine (`a176bba9`).

Designed for HMGCC / jHub / MoD *Camberley Kriegsspiel* tabletop wargame transcription:
  - 60-player exercise roster (`20 Blue`, `20 Red`, `20 White Cell / Umpires`)
  - `>=18` simultaneous wired microphone channels (XLR / Dante / AES67 / USB-C;
    Bluetooth / Wi-Fi / DECT strictly rejected fail-closed!)
  - Real-time streaming speaker diarization & role attribution (`Blue Team Leader`, etc.)
  - MoD acronym normalization (`ISTAR`, `CASEVAC`, `FRAGO`, `SITREP`, `C2`, `SHORAD`, etc.)
  - Deterministic GDPR / MoD PII redaction
  - OASIS OpenDocument Text (`.odt`) export + BM25 natural-language transcript search.
"""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field


class WargameTeam(StrEnum):
    """Kriegsspiel exercise cells."""

    BLUE = "BLUE"
    RED = "RED"
    WHITE_UMPIRE = "WHITE_UMPIRE"


class WiredInterconnectType(StrEnum):
    """Permitted & forbidden physical audio interconnects (`a176bba9` wired-only mandate)."""

    XLR_BALANCED = "xlr_balanced"
    DANTE_ETHERNET = "dante_wired_ethernet"
    AES67_ETHERNET = "aes67_wired_ethernet"
    USB_C_WIRED = "usb_c_wired"
    BLUETOOTH_FORBIDDEN = "bluetooth"
    WIFI_FORBIDDEN = "wifi"
    DECT_FORBIDDEN = "dect_wireless"


class WirelessProtocolForbiddenError(PermissionError):
    """Raised fail-closed if any Bluetooth, Wi-Fi, or wireless microphone channel is configured."""


class WargamingPlayerProfile(BaseModel):
    """Single participant in a 60-player tabletop wargaming exercise roster."""

    model_config = ConfigDict(frozen=True)

    player_id: str
    callsign: str
    role_title: str
    team: WargameTeam
    assigned_room: str
    wired_channel_id: int = Field(ge=1, le=64)
    interconnect: WiredInterconnectType = WiredInterconnectType.DANTE_ETHERNET


class RawStreamingAudioChunk(BaseModel):
    """Incoming real-time streaming audio/ASR frame from a wired room microphone."""

    model_config = ConfigDict(frozen=True)

    chunk_id: str
    wired_channel_id: int = Field(ge=1, le=64)
    interconnect: WiredInterconnectType = WiredInterconnectType.DANTE_ETHERNET
    room_name: str
    start_sec: float = Field(ge=0.0)
    end_sec: float = Field(gt=0.0)
    speaker_hint_id: str | None = None
    raw_transcript: str
    acoustic_snr_db: float = 22.0
    overlapping_speech: bool = False


class DiarizedTranscriptTurn(BaseModel):
    """Real-time processed, acronym-normalized, PII-redacted wargaming speaker turn."""

    model_config = ConfigDict(frozen=True)

    turn_id: str
    chunk_id: str
    player_id: str
    callsign: str
    role_title: str
    team: WargameTeam
    room_name: str
    wired_channel_id: int
    start_sec: float = Field(ge=0.0)
    end_sec: float = Field(gt=0.0)
    raw_redacted_text: str
    normalized_text: str
    normalized_acronyms: tuple[str, ...] = ()
    redacted_pii_types: tuple[str, ...] = ()
    transcription_confidence: float = Field(ge=0.0, le=1.0)
    speaker_confidence: float = Field(ge=0.0, le=1.0)
    overlapping_speech: bool = False
    admin_corrected: bool = False
    admin_note: str | None = None


class WargamingSessionSummary(BaseModel):
    """Session-level telemetry across a 12-hour / multi-room Kriegsspiel exercise."""

    model_config = ConfigDict(frozen=True)

    session_id: str
    exercise_name: str
    classification: str = "OFFICIAL"
    roster_size: int
    distinct_active_speakers: int
    total_turns: int
    duration_seconds: float
    mean_transcription_confidence: float = Field(ge=0.0, le=1.0)
    mean_speaker_confidence: float = Field(ge=0.0, le=1.0)
    acronyms_normalized_count: int
    pii_redactions_count: int
    wired_only_verified: bool = True
    zero_cloud_egress_verified: bool = True


class TranscriptSearchHit(BaseModel):
    """Ranked natural-language query hit across a wargaming session transcript."""

    model_config = ConfigDict(frozen=True)

    turn_id: str
    score: float
    start_sec: float
    end_sec: float
    role_title: str
    team: WargameTeam
    room_name: str
    normalized_text: str
    transcription_confidence: float
