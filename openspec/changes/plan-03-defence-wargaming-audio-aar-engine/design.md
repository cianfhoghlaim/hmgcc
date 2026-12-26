# Design: PLAN-03 Wired-Only Defence Wargaming Audio & AAR Engine

## Context

Scales the standalone `meaisinfhoghlaim/wargaming_audio/` module (`docs/plans/PLAN-03-AIRGAPPED-DEFENCE-WARGAMING-AUDIO-AND-AAR-ENGINE.md`) to satisfy every mandatory and constraint clause of HMGCC + jHub brief `a176bba9`.

## Goals / Non-Goals

**Goals:**
- Sustain 12+ hours of zero-drop 24–32 channel wired PoE Dante / XLR audio capture and `< 1.5 s` live caption latency across `>= 18` simultaneous speakers (`60` players) on two COTS 16 GB GPUs.
- Enforce zero Bluetooth/Wi-Fi hardware/kernel presence, deterministic UK GDPR PII redaction (mapping voices to tactical Role IDs such as `BLUE-CDR` rather than personal names), and OASIS `.odt` export with raw `.wav` linkage.

**Non-Goals:**
- Any wireless microphone, DECT, or Bluetooth headset protocol (explicitly forbidden by `a176bba9` Page 4).

## Decisions

- **Per-Table Wired Channel Isolation + Neural Role Enrolment**: Eliminates cocktail-party source-separation collapse when 18+ officers speak concurrently across separated syndicate tables.
- **Role-Ephemeral Voice Embeddings**: Voice enrolment vectors are keyed strictly to tactical role tokens and purged automatically at exercise closeout to satisfy MoD & UK GDPR data-minimisation policy.

## Risks / Trade-offs

- **High Ambient Hall Reverberation**: Mitigated via low-profile directional cardioid boundary pods on neoprene table mats + per-channel RNNoise/WebRTC VAD gating prior to Whisper-Turbo decoding.
