# Proposal: PLAN-01 — 3D Cone-Beam CT (`gVirtualXRay` + `DICOS`), 50+ OEM Automated FCC Onboarding & UK Border Force Conveyor Pilot

- **Change ID:** `plan-01-counterfeit-phone-3d-cbct-scaleup`
- **Flow:** `xray-forensics`
- **Created:** `2026-12-26`
- **Master Plan:** [`../../../docs/plans/PLAN-01-COUNTERFEIT-PHONE-FINDER-3D-CBCT-AND-BORDER-PILOT.md`](../../../docs/plans/PLAN-01-COUNTERFEIT-PHONE-FINDER-3D-CBCT-AND-BORDER-PILOT.md)
- **TRL Posture (UKRI / STFC):** `current_trl = 4` → `TRL 6` (Week 12 Contract Handover) → `target_trl = 8` (Qualified Multi-Lane Border Force & Express Freight Conveyor System)

## Why

Following completion of the 12-week Phase 1 HMGCC Co-Creation contract (`14` models, `TRL 6`), operational deployment across UK Border Force, HMRC international postal hubs, and commercial express air-freight integrators requires scaling to **`50+` handset and tablet families**, reconstructing full **3D Cone-Beam CT (`NEMA DICOS .DCS`)** volumes under dense multi-item parcel occlusion at **`< 250 ms/parcel`**, and eliminating VLM explanation drift via **Unsloth Gemma 4 Vision GRPO** entailment fine-tuning.

## What Changes

1. **GPU `gVirtualXRay` + `TIGRE` 3D CBCT Volumetric Pipeline**: Scales `meaisinfhoghlaim/hmgcc_poc/` to `100,000+` multi-angle 3D `.DCS` and 12-bit `.HIF` scans across `50+` OEM/ODM families harvested automatically from post-180-day US FCC `KDB 726920` filings.
2. **TensorRT 3D/2.5D Voxel Sub-Assembly Segmentation & Vision GRPO RL**: Adds `< 40 ms` GPU sub-assembly segmentation + topological graph matching paired with GRPO entailment-tuned local Gemma 4 (`ECE < 0.025`, `0%` ungrounded component claims).
3. **Inline Border Force / Freight Conveyor Shadow-Mode Tap**: Wires read-only `.HIF`/`.DCS` VLAN ingestion into `hmgcc-console` (`roxel` WebGPU 3D slicer) and live Stroom SIEM + H3 corridor anomaly dashboards.

## Capabilities

### New Capabilities

### Modified Capabilities
- `xray-hardware-forensics`: Adds volumetric 3D DICOS CBCT sub-assembly segmentation, automated post-180-day FCC `KDB 726920` 50-model onboarding, and `< 250 ms` inline conveyor latency gates.

## Impact

- Extends `meaisinfhoghlaim/hmgcc_poc/`, `dlt_sources/hardware_forensics/`, `orchestration/defs/`, and `web/apps/hmgcc-console/src/views/XRayForensicsView.tsx`.

## Dependencies

`Blocked by (soft): 2026-12-26-hmgcc-jan14-poc-and-bid-v1`
`Affected repos: hmgcc`
