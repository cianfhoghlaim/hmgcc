# Spec Delta

## ADDED Requirements

### Requirement: Twelve-Hour Continuous Wired-Only Multi-Channel Capture and Sub-1.5s Live Captioning

The system SHALL verify via NCSC device-security preflight that all wireless interfaces (Bluetooth and Wi-Fi) are disabled, sustain at least `12 hours` of zero-drop multi-channel wired audio recording while retaining raw audio files, and emit role-attributed, PII-redacted live transcript segments within `1.5 seconds` across `>= 18` simultaneous speakers.

#### Scenario: Preflight rejects wireless peripherals and sustains 12-hour wired streaming to .odt

- **WHEN** a wargaming capture session starts on an offline workstation and streams multi-channel wired audio across `>= 18` concurrent speaker channels
- **THEN** startup SHALL fail closed if any Bluetooth or Wi-Fi radio is enabled, and active wired sessions SHALL emit dual-confidence, PII-redacted utterances in under `1.5 seconds`
- **AND** continuous recording across a `12-hour` exercise window SHALL retain the raw audio archive alongside a valid OASIS `.odt` transcript document
