# Design: PLAN-02 Hardware Supply-Chain, Cable & CNI PCB Assurance Lab

## Context

Extends our macro-topological X-ray verifier and GCHQ OSS adapters (`docs/plans/PLAN-02-SUPPLY-CHAIN-HARDWARE-IMPLANT-AND-CNI-PCB-ASSURANCE.md`) from `0.5–2.0 mm` parcel tunnels down to `0.05–0.5 mm` benchtop X-ray / cabinet CT inspection paired with optically isolated wired electrical descriptor capture.

## Goals / Non-Goals

**Goals:**
- Detect dormant multi-die wireless implants inside USB-C/Lightning/RJ45/HDMI connector overmoulds and inline FRU interposers by reconciling radiographic die/antenna counts against enumerated bus descriptors.
- Traverse multi-hop vendor, wafer/lot, and distributor provenance graphs in GCHQ Gaffer v2.3.2 in `< 150 ms` to quarantine sibling CNI hardware batches.

**Non-Goals:**
- Destructive acid decapsulation or scanning-electron-microscope (SEM) standard-cell reverse engineering.

## Decisions

- **HITL-Gated Offline CyberChef Sandbox**: Electrical descriptor dumps (USB descriptors, 128-byte VESA EDID, SPI header TLVs) are captured on an air-gapped sacrificial microcontroller bridge and parsed deterministically via `decode_and_inspect_payload_offline` (`requires_hitl_confirmation=True`) so hostile USB payloads never touch the analyst host USB stack directly.
- **Open-ECAD & First-Party Gerber Priors Only**: Strictly prohibits grey-market leaked schematics, preserving 100% `deliverable_to_hmgcc=True` IP hygiene.

## Risks / Trade-offs

- **Potted Epoxy Power/RF Modules**: High-density potting compounds reduce low-energy X-ray contrast; mitigated via 130 kVp high-energy dual-energy $Z_{\text{eff}}$ stripping + acoustic/weight/TLV anomaly correlation.
