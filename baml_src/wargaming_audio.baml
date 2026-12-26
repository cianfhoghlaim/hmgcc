// Wired-Only Air-Gapped Defence Wargaming Audio & AAR BAML Schema (HMGCC/jHub Challenge a176bba9)

enum WargamingCellTeam {
  BLUE @description("Friendly force exercise cell")
  RED @description("Opposing force (OPFOR) exercise cell")
  WHITE_UMPIRE @description("Exercise control, umpires, scribes, and Dstl/jHub observers")
}

class MilitaryAcronymNormalization {
  spoken_span string @description("Raw phonetic or clipped ASR phrase, e.g. eye star or frag order")
  canonical_acronym string @description("Normalized UK MoD / NATO acronym, e.g. ISTAR or FRAGO")
  expansion string @description("Full doctrinal expansion for observer clarity")
}

class WargamingSpeakerTurn {
  turn_id string @description("Chronological turn identifier")
  callsign string @description("Synthetic exercise callsign, e.g. BLUE-01")
  role_title string @description("Attributed tabletop role, e.g. Blue Team Commander or Lead Exercise Umpire")
  team WargamingCellTeam @description("Exercise cell affiliation")
  room_name string @description("Physical classified room or splinter huddle identifier")
  wired_channel_id int @description("1-based wired Dante/XLR microphone channel index")
  start_sec float @description("Turn start offset in seconds")
  end_sec float @description("Turn end offset in seconds")
  normalized_text string @description("Acronym-normalized and GDPR/MoD PII-redacted transcript text")
  acronyms MilitaryAcronymNormalization[] @description("Normalized military acronyms detected in this turn")
  redacted_pii_types string[] @description("Redacted personal identifier categories, e.g. MOD_SERVICE_NUMBER")
  transcription_confidence float @description("Calibrated ASR confidence in [0.0, 1.0]")
  speaker_confidence float @description("Calibrated diarization speaker confidence in [0.0, 1.0]")
}

class WargamingAARSummary {
  session_id string @description("Unique Kriegsspiel exercise session identifier")
  exercise_name string @description("Official tabletop wargame title")
  distinct_active_speakers int @description("Count of distinct diarized speakers (>= 18 target across 60-player roster)")
  wired_interconnects_verified bool @description("True when zero Bluetooth/Wi-Fi/DECT channels exist")
  key_tactical_decisions string[] @description("Chronological tactical decisions with turn_id citations")
  friction_and_c2_bottlenecks string[] @description("Observed C2, EW, or logistics friction points across rooms")
  pii_scrub_verified bool @description("True when all service numbers, phones, emails, and postcodes are redacted")
  odt_export_ready bool @description("True when transcript is ready for OASIS ODF 1.3 .odt archive generation")
}

function NormalizeWargamingTranscriptTurn(
  raw_asr_chunk_text: string,
  role_hint: string
) -> WargamingSpeakerTurn {
  client Primary
  prompt #"
    {{ _.role("user") }}
    Normalize the following wired wargaming microphone ASR turn (`role_hint={{ role_hint }}`), expanding phonetic British Defence acronyms (ISTAR, FRAGO, SITREP, CASEVAC, C2, EW, RPAS, SHORAD, CBRN, BDA) and redacting any personal service numbers, phone numbers, emails, or postcodes.

    {{ ctx.output_format }}

    RAW ASR TURN:
    {{ raw_asr_chunk_text }}
  "#
}

function ExtractWargamingAARSummary(
  diarized_transcript_log: string
) -> WargamingAARSummary {
  client Primary
  prompt #"
    {{ _.role("user") }}
    Synthesize an OFFICIAL After-Action Review (`WargamingAARSummary`) from the multi-room wired Kriegsspiel transcript log, citing exact `turn_id` references for every tactical decision and C2 bottleneck without inventing events outside the log.

    {{ ctx.output_format }}

    DIARIZED TRANSCRIPT LOG:
    {{ diarized_transcript_log }}
  "#
}
