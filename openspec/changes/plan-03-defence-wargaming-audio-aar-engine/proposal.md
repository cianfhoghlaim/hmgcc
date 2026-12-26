# Proposal: PLAN-03 — Sovereign Wired-Only 18-Speaker Defence Wargaming Audio & Live `.ODT` After-Action Engine

- **Change ID:** `plan-03-defence-wargaming-audio-aar-engine`
- **Flow:** `wargaming-audio` + `bonneagar-enclave`
- **Created:** `2026-12-26`
- **Master Plan:** [`../../../docs/plans/PLAN-03-AIRGAPPED-DEFENCE-WARGAMING-AUDIO-AND-AAR-ENGINE.md`](../../../docs/plans/PLAN-03-AIRGAPPED-DEFENCE-WARGAMING-AUDIO-AND-AAR-ENGINE.md)
- **TRL Posture (UKRI / STFC):** `current_trl = 4` (Day-0 `meaisinfhoghlaim/wargaming_audio/` PoC) → `TRL 6` (12-Week `a176bba9` Minimum Floor) → `target_trl = 7` (Multi-Room Classified Defence Exercise Deployment)

## Why

HMGCC Co-Creation and **jHub** (`a176bba9_de078709_1777299087.pdf`, 12 weeks, `£60,000 ex-VAT`, `TRL 6` floor) require an offline, **100% wired-only** (`0` Bluetooth/Wi-Fi, `0` cloud, COTS GPUs) audio capture and real-time transcription prototype supporting **12-hour continuous recording**, **`>= 18` simultaneous speakers across `60` wargame players**, speaker role attribution, MoD acronym recognition, dual confidence scoring, UK GDPR PII anonymisation, custom team/context tagging, natural-language transcript query, and **OpenDocument Text (`.odt`)** output with raw audio retention.

## What Changes

1. **24–32 Channel Wired Dante/PoE Streaming Harness**: Scales `meaisinfhoghlaim/wargaming_audio/` to continuous 12-hour ring-buffered multi-track `.wav` capture with `< 1.5 s` streaming COTS-GPU ASR & role diarization across `60` enrolled exercise roles (`>= 18` simultaneous active speakers).
2. **5,000+ Term MoD JSP/JDP Acronym Ontology & Real-Time `.ODT` Streaming**: Hydrates UK Defence doctrine glossaries (`dlt_sources/defence/`) into the live normalizer while writing valid OASIS v1.3 `.odt` packages and Stroom `OFFICIAL` audit records.
3. **Multi-Room UKIC After-Action Review (`WargamingAudioView.tsx`)**: Adds cell/phase timeline filtering and grounded local Gemma 4 (`:8888`) natural-language decision querying across Red/Blue/White/Green cells.

## Capabilities

### New Capabilities

### Modified Capabilities
- `wargaming-audio-capture`: Adds 12-hour continuous wired multi-channel soak guarantees, `< 1.5 s` real-time streaming latency gates, and wired-only NCSC radio-disable verification.

## Impact

- Extends `meaisinfhoghlaim/wargaming_audio/`, `baml_src/wargaming_audio.baml`, `dlt_sources/defence/`, `agents/fleet/wargaming_audio_agent.py`, and `web/apps/hmgcc-console/src/views/WargamingAudioView.tsx`.

## Dependencies

`Blocked by: none`
`Affected repos: hmgcc`
