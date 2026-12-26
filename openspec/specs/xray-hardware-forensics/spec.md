# xray-hardware-forensics Capability

## Purpose

Provides polychromatic Beer-Lambert synthetic X-ray generation, lossless security scanner codecs (`.DCS`, `.HIF`, `.TIFF`, `.BMP`, `.PNG`, `.JPEG`), procedural macro-threat mutation, macro-topological graph verification, and fail-closed royalty-free dataset provenance enforcement for non-destructive hardware screening.

## Requirements

### Requirement: Polychromatic Beer-Lambert X-Ray Synthesis and Six-Format Codec Fidelity

The system SHALL synthesize dual-energy smartphone X-ray radiographs from permissive parametric ECAD templates (`>= 12` models across `>= 4` manufacturers) using polychromatic Beer-Lambert attenuation and Alvarez-Macovski $Z_{\text{eff}}$ estimation, and SHALL support round-trip persistence across `DCS`, `HIF`, `TIFF`, `BMP`, `PNG`, and `JPEG` formats.

#### Scenario: Dual-energy transmission obeys physical thickness and Z-effective monotonicity

- **WHEN** `beer_lambert_polychromatic_transmission` renders layered smartphone sub-assemblies across 60 kVp low-energy and 140 kVp high-energy spectra
- **THEN** transmitted photon intensity SHALL decrease monotonically with increasing material thickness and effective atomic number
- **AND** `save_xray_image` and `load_xray_image` SHALL round-trip `.dcs`, `.hif`, `.tiff`, `.bmp`, `.png`, and `.jpg` radiographs without dimensional or header corruption

### Requirement: Macro-Topological Graph Verification and Royalty-Free Provenance Firewall

The system SHALL verify observed radiographs against golden ECAD component adjacency graphs, detect macro-structural counterfeit and covert implant anomalies with calibrated confidence scores and visual overlay heatmaps, and block non-deliverable benchmark datasets from HMGCC handover archives.

#### Scenario: Verifier attributes macro anomalies while enforcing deliverable_to_hmgcc gate

- **WHEN** `MacroTopologicalVerifier.verify_scan` evaluates golden and mutated smartphone scans and `filter_deliverable_scans_for_handover` audits dataset provenance
- **THEN** the verifier SHALL return a typed `XRayInspectionVerdict` with predicted make/model, calibrated confidence in `[0.0, 1.0]`, residual heatmap, and attributed bounding boxes
- **AND** any record carrying `deliverable_to_hmgcc == False` or `BENCHMARK_ONLY` provenance SHALL raise `NonDeliverableDatasetError`
