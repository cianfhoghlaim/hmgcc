"""Wired-Only Multi-Channel Streaming Wargaming Diarizer (`>=18` speakers / 60-player roster)."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np

from ..hmgcc_poc.airgap_inference import (
    ClearanceScope,
    ClearanceViolationError,
    is_local_unsloth_endpoint,
    normalize_clearance_scope,
)
from .models import (
    DiarizedTranscriptTurn,
    RawStreamingAudioChunk,
    WargameTeam,
    WargamingPlayerProfile,
    WargamingSessionSummary,
    WiredInterconnectType,
    WirelessProtocolForbiddenError,
)
from .terminology_and_pii import MilitaryTerminologyNormalizer, redact_wargaming_pii

_PERMITTED_WIRED_INTERCONNECTS: frozenset[WiredInterconnectType] = frozenset(
    {
        WiredInterconnectType.XLR_BALANCED,
        WiredInterconnectType.DANTE_ETHERNET,
        WiredInterconnectType.AES67_ETHERNET,
        WiredInterconnectType.USB_C_WIRED,
    }
)


def validate_wired_audio_topology(
    interconnects: Sequence[WiredInterconnectType | str],
    *,
    clearance_scope: ClearanceScope | str = ClearanceScope.RESTRICTED,
    asr_endpoint_url: str = "http://localhost:8888/v1",
) -> None:
    """Enforce `a176bba9` 100% wired hardware mandate & zero-cloud-egress fail-closed."""
    scope = normalize_clearance_scope(clearance_scope)
    if scope.value in ("internal", "restricted") and not is_local_unsloth_endpoint(
        asr_endpoint_url
    ):
        msg = (
            f"ClearanceScope.{scope.name} forbids cloud ASR/diarization endpoint {asr_endpoint_url!r}."
        )
        raise ClearanceViolationError(msg)

    for item in interconnects:
        conn = (
            item
            if isinstance(item, WiredInterconnectType)
            else WiredInterconnectType(str(item).strip().lower())
        )
        if conn not in _PERMITTED_WIRED_INTERCONNECTS:
            msg = (
                f"Wireless audio protocol {conn.value!r} is strictly prohibited by HMGCC/jHub "
                "Challenge a176bba9 ('Use of wireless protocols such as Bluetooth will not be accepted')."
            )
            raise WirelessProtocolForbiddenError(msg)


def build_sixty_player_kriegsspiel_roster() -> tuple[WargamingPlayerProfile, ...]:
    """Generate a deterministic 60-player tabletop wargame roster (20 Blue, 20 Red, 20 White/Umpire)."""
    blue_roles = (
        "Blue Team Commander",
        "Blue Chief of Staff",
        "Blue ISTAR Lead",
        "Blue J2 Intelligence Officer",
        "Blue J3 Operations Lead",
        "Blue Fires & Artillery Coordinator",
        "Blue SHORAD Air Defence Lead",
        "Blue EW & Cyber Spectrum Lead",
        "Blue RPAS Reconnaissance Controller",
        "Blue Logistics & CASEVAC Officer",
    )
    red_roles = (
        "Red Force Commander",
        "Red Deputy Operations Chief",
        "Red OPFOR Recon & ISTAR Lead",
        "Red Fires & Strike Planner",
        "Red Integrated Air Defence Lead",
        "Red Electronic Attack Lead",
        "Red Manoeuvre Brigade 1 Lead",
        "Red Manoeuvre Brigade 2 Lead",
        "Red Unmanned Systems Lead",
        "Red Sustainment & Reserve Officer",
    )
    white_roles = (
        "Lead Exercise Umpire",
        "Senior Adjudication Officer",
        "White Cell Master Scribe",
        "jHub Technical Observer",
        "Dstl Operations Analyst",
        "C2 Communications Assessor",
        "Splinter Room A Umpire",
        "Splinter Room B Umpire",
        "Medical & CBRN Adjudicator",
        "After-Action Review Historian",
    )

    players: list[WargamingPlayerProfile] = []
    # 20 Blue players across Blue Main Ops & Blue Splinter Huddle (wired channels 1..8)
    for idx in range(20):
        role = blue_roles[idx] if idx < 10 else f"{blue_roles[idx - 10]} (Deputy)"
        room = "Blue_Main_Ops_Room" if idx < 14 else "Blue_Splinter_Huddle_A"
        ch = (idx % 8) + 1
        players.append(
            WargamingPlayerProfile(
                player_id=f"P_BLUE_{idx + 1:02d}",
                callsign=f"BLUE-{idx + 1:02d}",
                role_title=role,
                team=WargameTeam.BLUE,
                assigned_room=room,
                wired_channel_id=ch,
                interconnect=WiredInterconnectType.DANTE_ETHERNET,
            )
        )

    # 20 Red players across Red Cell Ops & Red Splinter Huddle (wired channels 9..16)
    for idx in range(20):
        role = red_roles[idx] if idx < 10 else f"{red_roles[idx - 10]} (Deputy)"
        room = "Red_Command_Room" if idx < 14 else "Red_Splinter_Huddle_B"
        ch = 9 + (idx % 8)
        players.append(
            WargamingPlayerProfile(
                player_id=f"P_RED_{idx + 1:02d}",
                callsign=f"RED-{idx + 1:02d}",
                role_title=role,
                team=WargameTeam.RED,
                assigned_room=room,
                wired_channel_id=ch,
                interconnect=WiredInterconnectType.DANTE_ETHERNET,
            )
        )

    # 20 White Cell / Umpires across White Adjudication Hub (wired channels 17..24)
    for idx in range(20):
        role = white_roles[idx] if idx < 10 else f"{white_roles[idx - 10]} (Observer)"
        ch = 17 + (idx % 8)
        players.append(
            WargamingPlayerProfile(
                player_id=f"P_WHITE_{idx + 1:02d}",
                callsign=f"UMPIRE-{idx + 1:02d}",
                role_title=role,
                team=WargameTeam.WHITE_UMPIRE,
                assigned_room="White_Adjudication_Hub",
                wired_channel_id=ch,
                interconnect=WiredInterconnectType.XLR_BALANCED,
            )
        )

    return tuple(players)


class StreamingWargamingDiarizer:
    """Real-time wired-only streaming wargaming transcription, diarization & admin editor."""

    def __init__(
        self,
        *,
        session_id: str = "kriegsspiel_camberley_01",
        exercise_name: str = "Exercise Camberley Kriegsspiel (HMGCC/jHub PoC)",
        roster: Sequence[WargamingPlayerProfile] | None = None,
        normalizer: MilitaryTerminologyNormalizer | None = None,
        clearance_scope: ClearanceScope | str = ClearanceScope.RESTRICTED,
        asr_endpoint_url: str = "http://localhost:8888/v1",
    ) -> None:
        self.session_id = session_id
        self.exercise_name = exercise_name
        self.roster: tuple[WargamingPlayerProfile, ...] = tuple(
            roster if roster is not None else build_sixty_player_kriegsspiel_roster()
        )
        self.normalizer = normalizer or MilitaryTerminologyNormalizer()
        self.clearance_scope = normalize_clearance_scope(clearance_scope)
        self.asr_endpoint_url = asr_endpoint_url

        validate_wired_audio_topology(
            [p.interconnect for p in self.roster],
            clearance_scope=self.clearance_scope,
            asr_endpoint_url=self.asr_endpoint_url,
        )

        self._players_by_id: dict[str, WargamingPlayerProfile] = {
            p.player_id: p for p in self.roster
        }
        self._players_by_channel: dict[int, list[WargamingPlayerProfile]] = {}
        for p in self.roster:
            self._players_by_channel.setdefault(p.wired_channel_id, []).append(p)

        self._turns: list[DiarizedTranscriptTurn] = []
        self._acronyms_total = 0
        self._pii_total = 0

    @property
    def turns(self) -> tuple[DiarizedTranscriptTurn, ...]:
        return tuple(self._turns)

    def _resolve_speaker(self, chunk: RawStreamingAudioChunk) -> tuple[WargamingPlayerProfile, float]:
        if chunk.speaker_hint_id and chunk.speaker_hint_id in self._players_by_id:
            player = self._players_by_id[chunk.speaker_hint_id]
            base_conf = 0.94
        else:
            candidates = self._players_by_channel.get(chunk.wired_channel_id) or list(self.roster)
            player = candidates[0]
            base_conf = 0.81

        snr_factor = float(np.clip((chunk.acoustic_snr_db - 6.0) / 22.0, 0.45, 1.0))
        overlap_penalty = 0.11 if chunk.overlapping_speech else 0.0
        spk_conf = round(float(np.clip(base_conf * snr_factor - overlap_penalty, 0.50, 0.99)), 4)
        return (player, spk_conf)

    def ingest_streaming_chunk(self, chunk: RawStreamingAudioChunk) -> DiarizedTranscriptTurn:
        """Process one wired audio frame immediately as speech occurs (zero batch delay)."""
        validate_wired_audio_topology(
            [chunk.interconnect],
            clearance_scope=self.clearance_scope,
            asr_endpoint_url=self.asr_endpoint_url,
        )
        player, spk_conf = self._resolve_speaker(chunk)
        redacted_raw, pii_labels = redact_wargaming_pii(chunk.raw_transcript)
        normalized_txt, acronyms = self.normalizer.normalize(redacted_raw)

        snr_norm = float(np.clip((chunk.acoustic_snr_db - 4.0) / 24.0, 0.45, 1.0))
        overlap_pen = 0.09 if chunk.overlapping_speech else 0.0
        asr_conf = round(float(np.clip(0.96 * snr_norm - overlap_pen, 0.52, 0.99)), 4)

        self._acronyms_total += len(acronyms)
        self._pii_total += len(pii_labels)

        turn = DiarizedTranscriptTurn(
            turn_id=f"turn_{len(self._turns) + 1:04d}",
            chunk_id=chunk.chunk_id,
            player_id=player.player_id,
            callsign=player.callsign,
            role_title=player.role_title,
            team=player.team,
            room_name=chunk.room_name,
            wired_channel_id=chunk.wired_channel_id,
            start_sec=chunk.start_sec,
            end_sec=chunk.end_sec,
            raw_redacted_text=redacted_raw,
            normalized_text=normalized_txt,
            normalized_acronyms=acronyms,
            redacted_pii_types=pii_labels,
            transcription_confidence=asr_conf,
            speaker_confidence=spk_conf,
            overlapping_speech=chunk.overlapping_speech,
        )
        self._turns.append(turn)
        return turn

    def apply_live_admin_correction(
        self,
        turn_id: str,
        *,
        corrected_player_id: str | None = None,
        corrected_text: str | None = None,
        admin_note: str = "Live White-Cell Scribe verification",
    ) -> DiarizedTranscriptTurn:
        """Apply immediate in-exercise admin correction to speaker attribution or transcript text."""
        for idx, turn in enumerate(self._turns):
            if turn.turn_id != turn_id:
                continue
            updates: dict[str, object] = {
                "admin_corrected": True,
                "admin_note": admin_note,
                "transcription_confidence": max(turn.transcription_confidence, 0.98),
                "speaker_confidence": max(turn.speaker_confidence, 0.98),
            }
            if corrected_player_id is not None:
                new_player = self._players_by_id[corrected_player_id]
                updates["player_id"] = new_player.player_id
                updates["callsign"] = new_player.callsign
                updates["role_title"] = new_player.role_title
                updates["team"] = new_player.team
            if corrected_text is not None:
                red_txt, pii_types = redact_wargaming_pii(corrected_text)
                norm_txt, acrs = self.normalizer.normalize(red_txt)
                updates["raw_redacted_text"] = red_txt
                updates["normalized_text"] = norm_txt
                updates["normalized_acronyms"] = acrs
                updates["redacted_pii_types"] = pii_types
            updated = turn.model_copy(update=updates)
            self._turns[idx] = updated
            return updated
        msg = f"Unknown turn_id {turn_id!r}"
        raise KeyError(msg)

    def summary(self) -> WargamingSessionSummary:
        """Compute exercise-wide diarization, confidence, acronym, and PII summary."""
        active_speakers = len({t.player_id for t in self._turns})
        duration = max((t.end_sec for t in self._turns), default=0.0)
        mean_asr = (
            float(np.mean([t.transcription_confidence for t in self._turns]))
            if self._turns
            else 0.0
        )
        mean_spk = (
            float(np.mean([t.speaker_confidence for t in self._turns]))
            if self._turns
            else 0.0
        )
        return WargamingSessionSummary(
            session_id=self.session_id,
            exercise_name=self.exercise_name,
            roster_size=len(self.roster),
            distinct_active_speakers=active_speakers,
            total_turns=len(self._turns),
            duration_seconds=round(duration, 2),
            mean_transcription_confidence=round(mean_asr, 4),
            mean_speaker_confidence=round(mean_spk, 4),
            acronyms_normalized_count=self._acronyms_total,
            pii_redactions_count=self._pii_total,
            wired_only_verified=True,
            zero_cloud_egress_verified=self.clearance_scope.value in ("internal", "restricted"),
        )


def synthesize_kriegsspiel_exercise_session(
    *,
    active_speakers: int = 20,
) -> StreamingWargamingDiarizer:
    """Build a deterministic 24-turn multi-room wargaming session spanning `>=18` distinct wired speakers."""
    diarizer = StreamingWargamingDiarizer()
    roster = diarizer.roster
    # Pick evenly across Blue (8), Red (7), and White/Umpires (5+) so >=18 distinct speakers participate
    selected_players = [
        *roster[0:8],
        *roster[20:27],
        *roster[40 : 40 + max(5, active_speakers - 15)],
    ]

    scripted_utterances = (
        "All Blue stations, issue frag order seven: task eye star and r pas over Grid Echo before H-hour.",
        "Blue jay two copies sit rep; op for sho rad battery spotted moving north of River Blackwater.",
        "Red Force executing electronic warfare jam on c two relay; op for reserve brigade advancing.",
        "Umpire adjudication log: operator contact SVC-84729103 or ops.clerk@mod-demo.uk must be scrubbed before archive.",
        "Blue splinter huddle requesting cas evack and q.r.f. to landing zone Bravo; personal mobile 07700 900456 off net.",
        "Red Fires cell queuing b.d.a. sweep on high value target bridgehead under con ops phase two.",
        "White Cell Master Scribe logging turn boundary: c.b.r.n. reconnaissance plume cleared at postcode GU15 4PQ.",
        "Blue sho rad lead confirming radar lock on hostile r pas; switching c two backup wired loop.",
    )

    t_cursor = 0.0
    for idx in range(max(len(selected_players), 22)):
        player = selected_players[idx % len(selected_players)]
        utterance = scripted_utterances[idx % len(scripted_utterances)]
        overlap = (idx % 5) == 3
        snr = 23.5 - (4.5 if overlap else 0.0)
        chunk = RawStreamingAudioChunk(
            chunk_id=f"wired_chunk_{idx + 1:04d}",
            wired_channel_id=player.wired_channel_id,
            interconnect=player.interconnect,
            room_name=player.assigned_room,
            start_sec=round(t_cursor, 2),
            end_sec=round(t_cursor + 6.5, 2),
            speaker_hint_id=player.player_id,
            raw_transcript=utterance,
            acoustic_snr_db=snr,
            overlapping_speech=overlap,
        )
        diarizer.ingest_streaming_chunk(chunk)
        t_cursor += 5.8 if overlap else 7.0

    return diarizer
