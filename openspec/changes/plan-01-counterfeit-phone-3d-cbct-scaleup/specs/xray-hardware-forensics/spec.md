# Spec Delta

## ADDED Requirements

### Requirement: Volumetric 3D DICOS CBCT Sub-Assembly Segmentation and Sub-250ms Conveyor Triage

The system SHALL ingest full 3D NEMA DICOS (`.DCS`) cone-beam CT parcel volumes alongside 12-bit dual-energy `.HIF` streams, isolate individual handset bounding volumes under multi-item contact occlusion, and complete macro-topological + local VLM verification within `250 ms` per parcel on a single on-premises COTS GPU server.

#### Scenario: Occluded 3D DICOS parcel scan classifies 50+ models within conveyor cycle budget

- **WHEN** a 3D `.DCS` parcel volume containing a smartphone partially occluded by benign clutter or implanted USB-C accessories enters the inline verification pipeline
- **THEN** the 3D/2.5D segmenter and `MacroTopologicalVerifier` SHALL isolate the handset sub-assemblies and return a calibrated `XRayInspectionVerdict` in under `250 ms`
- **AND** every textual discrepancy emitted by the GRPO-tuned local Gemma 4 explainer SHALL reference a verified residual bounding volume with `ECE < 0.025`
