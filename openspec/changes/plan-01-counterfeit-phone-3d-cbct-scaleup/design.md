# Design: PLAN-01 3D CBCT Volumetric Verification & Border Pilot

## Context

Builds directly upon the `2026-12-26-hmgcc-jan14-poc-and-bid-v1` baseline (`docs/plans/PLAN-01-COUNTERFEIT-PHONE-FINDER-3D-CBCT-AND-BORDER-PILOT.md`) to bridge Phase 1 (`£60k`, `TRL 6`) into Phase 2A (`£165k` Border Force shadow pilot, `TRL 7`) and Phase 2B (`TRL 8` multi-lane appliance).

## Goals / Non-Goals

**Goals:**
- Reconstruct and segment 3D NEMA DICOS (`.DCS`) baggage/parcel CT volumes (`0.98–1.5 mm³` voxels) alongside 12-bit Smiths `.HIF` dual-energy streams in `< 250 ms` per parcel.
- Automate `< 90-minute` zero-code onboarding across `50+` OEM and Huaqin/Wingtech/Longcheer ODM handset families using statutory post-180-day FCC `KDB 726920` Internal Photos.
- Enforce topological-entailment Vision GRPO rewards on local Gemma 4 so every textual discrepancy maps 1-to-1 to a non-zero physical residual cluster.

**Non-Goals:**
- Automated conveyor belt diversion hardware actuation without human customs officer HITL confirmation during `TRL 7` shadow trials.

## Decisions

- **BSD-3-Clause `gVirtualXRay` + `TIGRE` Cone-Beam CT**: Preserves 100% royalty-free dataset handover eligibility while reproducing realistic high-$Z$ metal streaking from steel ballast plates and ultrasonic LC copper coils.
- **Shadow-Mode Read-Only VLAN Tap**: Connects downstream of Smiths HI-SCAN / DICOS workstations without altering certified aviation/customs primary prohibited-item firmware.

## Risks / Trade-offs

- **High Multi-Device Parcel Density**: Mitigated via 3D connected-component bounding-volume isolation prior to per-device canonical pose registration, deferring extreme metal-shielded parcels (`confidence < 0.55`) to manual secondary inspection.
