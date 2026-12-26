# Design: Standalone HMGCC Jan 14 Condensed PoC & 12-Week Contract Baseline

## Context

Forked cleanly into `/Users/cianmacandeisigh/dev/hmgcc` with zero external `cianfhoghlaim` or `sruth.*` imports, this change anchors the immediate **14 January 2027** Stage 1 and **4 February 2027** Stage 2 submissions for HMGCC Co-Creation's **Counterfeit phone finder** challenge (`£60,000 ex-VAT`, 12 weeks).

## Goals / Non-Goals

**Goals:**
- Prove `< 5 s` deterministic offline execution across 12 built-in handset templates (5 OEMs) and 6 lossless/raster scanner formats (`.DCS`, `.HIF`, `.TIFF`, `.BMP`, `.PNG`, `.JPEG`).
- Enforce programmatic `deliverable_to_hmgcc == True` dataset provenance gating (`NonDeliverableDatasetError`) and ADR-004 Option C `Apache-2.0` deliverable licensing.
- Emit validated Bailo v2, Gaffer, Stroom `OFFICIAL`, CyberChef HITL, and NCSC Device Security artefacts strictly outside git-tracked directories.

**Non-Goals:**
- Sub-millimetre SMD resistor/capacitor/die inspection (explicitly excluded by `78b7c162` Page 4).
- Runtime reliance on public cloud LLMs or wireless Bluetooth/Wi-Fi peripherals.

## Decisions

- **Macro-Topological Graph Verification (`>1 mm`)**: Matches freight-scanner `0.5–2.0 mm` spatial/voxel resolution while whitelisting regional SIM/eSIM factory variants and catching ODM manifest re-badging.
- **Dual-Mode Infrastructure (`GOLD_STANDARD` + `compose.airgap.yaml`)**: Enables sovereign WireGuard R&D in Regime A and `internal: true` kernel-isolated wired execution on sponsor premises in Regime B.

## Risks / Trade-offs

- **Proprietary `.HIF` Firmware Variations**: Mitigated via pre-Jan-5 clarifying question to `cocreation@hmgcc.gov.uk` requesting sample `.HIF` scans/SDK specs ahead of the 19 March 2027 kick-off, backed by modular binary frame parsers and `dicos.rs` `.DCS` support.
