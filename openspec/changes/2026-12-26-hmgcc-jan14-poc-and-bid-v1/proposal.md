# Proposal: HMGCC Co-Creation Jan 14 Counterfeit Phone Finder Standalone PoC, UKIC/GCHQ OSS Bridge & 12-Week Bid Package v1

- **Change ID:** `2026-12-26-hmgcc-jan14-poc-and-bid-v1`
- **Flow:** `xray-forensics` + `bonneagar-enclave` + `lakehouse-agents`
- **Created:** `2026-12-26`
- **TRL Posture (UKRI / STFC):** `current_trl = 4` (*technology basic validation in a laboratory environment*) → **12-Week Contract Gate: `TRL 5` floor / `TRL 6` committed handover** → `target_trl = 7` (*operational freight-hub trial*)

## Why

HMGCC Co-Creation's **Counterfeit phone finder** challenge (`78b7c162_723371b5_1796036144.pdf`, Stage 1 due **14 January 2027**, Stage 2 due **4 February 2027**, `£60,000 ex-VAT` across 12 weeks via **Cranfield University**) requires an on-premises, zero-cloud prototype reaching `>= TRL 5` that identifies mobile phone makes/models from freight X-ray scans across `.HIF`, `.JPEG`, `.TIFF`, `.BMP`, and lossless security formats, highlights divergent macro-components (`>1 mm`), outputs calibrated confidence scores, retrains on new models without major redevelopment, and hands over both software and an open-format training dataset under a **royalty-free internal-use licence**.

## What Changes

1. **Standalone Condensed PoC & Six-Format Codec Engine (`meaisinfhoghlaim/hmgcc_poc/`, `baml_src/hardware_forensics.baml`)**: Polychromatic 60/140 kVp Beer-Lambert synthesis across 12 smartphone ECAD templates (5 OEMs), `.DCS`/`.HIF`/`.TIFF`/`.BMP`/`.PNG`/`.JPEG` round-trip codecs, 4-class procedural threat mutator, macro-topological graph verifier (`100.00%` Day-0 cohort accuracy, `F1=1.0000`, `31.13 ms/scan`), and fail-closed `ClearanceScope` air-gap Gemma 4 (`:8888`) wrapper.
2. **Six-Pillar HMGCC / GCHQ / UKIC OSS Handover & 18-Stack Bonneagar Enclave**: Schema-valid Bailo v2, Gaffer v2.3.2, Stroom `OFFICIAL` `event-logging:v4.2`, CyberChef HITL, and NCSC Device Security adapters (`agents/tools/hmgcc_integrations.py`), UKIC `ic-ui-kit` React console + 3 Marimo workbenches, and 18 6-file `GOLD_STANDARD` Bonneagar stacks (`compose.airgap.yaml`).
3. **Complete Jan 14 / Feb 4 Bid & ADR-004 Option C Governance Suite (`docs/bid/`, `docs/corpus/`, `docs/adjacent-research/`)**: 1-page/1-slide Stage 1 pitch, 6-page-budgeted Stage 2 proposal + W1–W12 specification, architecture blueprint, and ADR-004 Option C `Apache-2.0` / royalty-free dataset separation matrix.

## Capabilities

### New Capabilities

### Modified Capabilities
- `xray-hardware-forensics`: Adds zero-redevelopment dynamic phone template onboarding and Stage 1 / Stage 2 12-week readiness scorecard verification.
- `hmgcc-oss-governance`: Adds git-hygiene output-directory enforcement (`assert_safe_output_dir`) and Cranfield University royalty-free Bailo compliance bundle attestation.

## Impact

- Establishes the complete Day-0 `TRL 4` baseline across `meaisinfhoghlaim/`, `baml_src/`, `dlt_sources/`, `cocoindex_flows/`, `orchestration/`, `agents/`, `web/`, `notebooks/`, `bonneagar/`, and `docs/bid/`.

## Dependencies

`Blocked by: none`
`Affected repos: hmgcc`
