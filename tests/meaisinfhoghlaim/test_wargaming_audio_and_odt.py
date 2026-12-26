"""Tests for wired-only Defence Wargaming Audio diarization (>=18 speakers / 60 players), PII, and .odt."""

from __future__ import annotations

from pathlib import Path

import pytest

from meaisinfhoghlaim.hmgcc_poc import ClearanceScope, ClearanceViolationError
from meaisinfhoghlaim.wargaming_audio import (
    ODT_MIMETYPE,
    MilitaryTerminologyNormalizer,
    RawStreamingAudioChunk,
    StreamingWargamingDiarizer,
    WargameTeam,
    WargamingTranscriptIndex,
    WiredInterconnectType,
    WirelessProtocolForbiddenError,
    build_sixty_player_kriegsspiel_roster,
    export_session_to_odt,
    inspect_odt_document,
    redact_wargaming_pii,
    synthesize_kriegsspiel_exercise_session,
    validate_wired_audio_topology,
)


def test_wired_only_interconnect_and_airgap_enforcement() -> None:
    """Reject Bluetooth, Wi-Fi, DECT, and cloud ASR endpoints fail-closed (Challenge a176bba9)."""
    validate_wired_audio_topology(
        [
            WiredInterconnectType.XLR_BALANCED,
            WiredInterconnectType.DANTE_ETHERNET,
            WiredInterconnectType.AES67_ETHERNET,
            WiredInterconnectType.USB_C_WIRED,
        ],
        clearance_scope=ClearanceScope.RESTRICTED,
        asr_endpoint_url="http://localhost:8888/v1",
    )

    for forbidden in (
        WiredInterconnectType.BLUETOOTH_FORBIDDEN,
        WiredInterconnectType.WIFI_FORBIDDEN,
        WiredInterconnectType.DECT_FORBIDDEN,
    ):
        with pytest.raises(WirelessProtocolForbiddenError):
            validate_wired_audio_topology([forbidden])

    with pytest.raises(ClearanceViolationError):
        validate_wired_audio_topology(
            [WiredInterconnectType.DANTE_ETHERNET],
            clearance_scope=ClearanceScope.RESTRICTED,
            asr_endpoint_url="https://api.openai.com/v1",
        )

    diarizer = StreamingWargamingDiarizer()
    with pytest.raises(WirelessProtocolForbiddenError):
        diarizer.ingest_streaming_chunk(
            RawStreamingAudioChunk(
                chunk_id="bad_bt_01",
                wired_channel_id=1,
                interconnect=WiredInterconnectType.BLUETOOTH_FORBIDDEN,
                room_name="Blue_Main_Ops_Room",
                start_sec=0.0,
                end_sec=4.0,
                raw_transcript="Bluetooth headset test",
            )
        )


def test_military_acronym_normalizer_and_pii_redactor() -> None:
    """Verify MoD acronym expansion, custom term learning, and deterministic UK/MoD PII scrubbing."""
    norm = MilitaryTerminologyNormalizer()
    norm.register_custom_term("project mercury", "PROJ-MERCURY")
    txt, matched = norm.normalize(
        "Issue frag order two: task eye star, r pas, and cas evack under project mercury."
    )
    assert "FRAGO" in txt
    assert "ISTAR" in txt
    assert "RPAS" in txt
    assert "CASEVAC" in txt
    assert "PROJ-MERCURY" in txt
    assert {"CASEVAC", "FRAGO", "ISTAR", "PROJ-MERCURY", "RPAS"} <= set(matched)

    scrubbed, pii_types = redact_wargaming_pii(
        "Blue Team Commander note: contact SVC-84729103, clerk@mod-example.uk, 07700 900456 at GU15 4PQ."
    )
    assert "Blue Team Commander" in scrubbed
    assert "84729103" not in scrubbed
    assert "clerk@mod-example.uk" not in scrubbed
    assert "900456" not in scrubbed
    assert "GU15 4PQ" not in scrubbed
    assert set(pii_types) >= {
        "MOD_SERVICE_NUMBER",
        "EMAIL_ADDRESS",
        "UK_PHONE_NUMBER",
        "UK_POSTCODE",
    }


def test_sixty_player_roster_eighteen_speaker_diarization_search_and_odt_export(
    tmp_path: Path,
) -> None:
    """Verify 60-player roster, >=18 active speakers, live admin edit, NL search, and OASIS .odt export."""
    roster = build_sixty_player_kriegsspiel_roster()
    assert len(roster) == 60
    assert len([p for p in roster if p.team == WargameTeam.BLUE]) == 20
    assert len([p for p in roster if p.team == WargameTeam.RED]) == 20
    assert len([p for p in roster if p.team == WargameTeam.WHITE_UMPIRE]) == 20

    session = synthesize_kriegsspiel_exercise_session(active_speakers=20)
    summary = session.summary()
    assert summary.roster_size == 60
    assert summary.distinct_active_speakers >= 18
    assert summary.acronyms_normalized_count >= 10
    assert summary.pii_redactions_count >= 4
    assert summary.wired_only_verified is True
    assert summary.zero_cloud_egress_verified is True

    # Apply live White-Cell Scribe correction
    edited = session.apply_live_admin_correction(
        "turn_0001",
        corrected_text="All Blue stations, confirm FRAGO seven and ISTAR tasking over Grid Echo.",
    )
    assert edited.admin_corrected is True
    assert edited.transcription_confidence >= 0.98

    # Natural-language BM25 + team-filtered transcript search
    index = WargamingTranscriptIndex(session.turns)
    blue_hits = index.query("ISTAR FRAGO Grid Echo", team=WargameTeam.BLUE, min_confidence=0.70)
    assert len(blue_hits) >= 1
    assert all(h.team == WargameTeam.BLUE for h in blue_hits)
    assert "ISTAR" in blue_hits[0].normalized_text

    # Export OASIS ODF 1.3 .odt archive and inspect structure
    odt_file = export_session_to_odt(
        session.summary(),
        session.turns,
        tmp_path / "camberley_kriegsspiel_transcript.odt",
    )
    assert odt_file.exists() and odt_file.stat().st_size > 1024

    inspected = inspect_odt_document(odt_file)
    assert inspected["valid_odf"] is True
    assert inspected["first_entry"] == "mimetype"
    assert inspected["mimetype"] == ODT_MIMETYPE
    assert inspected["paragraph_count"] >= len(session.turns) + 2
    assert "84729103" not in inspected["plain_text"]
    assert "[REDACTED_MOD_SVC_NO]" in inspected["plain_text"]
