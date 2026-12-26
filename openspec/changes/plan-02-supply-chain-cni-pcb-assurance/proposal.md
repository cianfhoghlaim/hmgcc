# Proposal: PLAN-02 — Multi-Modal Hardware Supply-Chain, Cable/Interposer & CNI PCB Assurance Lab

- **Change ID:** `plan-02-supply-chain-cni-pcb-assurance`
- **Flow:** `xray-forensics` + `lakehouse-agents`
- **Created:** `2026-12-26`
- **Master Plan:** [`../../../docs/plans/PLAN-02-SUPPLY-CHAIN-HARDWARE-IMPLANT-AND-CNI-PCB-ASSURANCE.md`](../../../docs/plans/PLAN-02-SUPPLY-CHAIN-HARDWARE-IMPLANT-AND-CNI-PCB-ASSURANCE.md)
- **TRL Posture (UKRI / STFC):** `current_trl = 4` → `TRL 6` (16-Week Lab Prototype) → `target_trl = 7` (Operational CNI & Defence Hardware Intake Assurance Cell)

## Why

Covert wireless cable implants (`O.MG Elite` inside `12 mm` USB-C/Lightning plugs), malicious replacement display/BMS interposers, and tampered edge routers or UAV flight controllers threaten MoD, HMGCC TSCM, and UK Critical National Infrastructure (CNI) supply chains. Detecting dormant dual-die implants and tracking contaminated distributor lots requires fusing **benchtop X-ray / micro-CT cavity verification**, **quarantined GCHQ CyberChef USB/EDID/JTAG/TLV descriptor inspection**, and **GCHQ Gaffer multi-hop supply-chain property graphs**.

## What Changes

1. **Connector Overmould & CNI PCB Open-ECAD Library**: Adds 20 open-hardware KiCad/connector 3D `.STL` templates (`0.05–0.5 mm` benchtop X-ray regime) to `meaisinfhoghlaim/hmgcc_poc/` (`deliverable_to_hmgcc=True`).
2. **Cross-Modal X-Ray + CyberChef Descriptor Correlation**: Fuses physical X-ray IC/die counts inside connectors and FRU assemblies against quarantined offline CyberChef USB HID/CDC, 128-byte VESA EDID, and firmware TLV entropy inspections (`requires_hitl_confirmation=True`).
3. **Gaffer v2.3.2 Multi-Hop Lot-Contagion Graph & Signed Bailo Hardware Certificates**: Persists cross-batch `SourcedFrom`, `SharesLotWith`, and `AnomalousTapEdge` relationships in `bonneagar/stacks/gaffer/` with cryptographic Bailo v2 lot certificates.

## Capabilities

### New Capabilities

### Modified Capabilities
- `hmgcc-oss-governance`: Adds cross-modal X-ray die-count versus CyberChef bus-descriptor reconciliation and Gaffer multi-hop supply-chain lot-contagion traversal.

## Impact

- Extends `agents/tools/hmgcc_integrations.py`, `baml_src/oss_governance.baml`, `web/apps/hmgcc-console/src/views/{GafferTopologyView,OssGovernanceView}.tsx`, and `bonneagar/stacks/{gaffer,cyberchef,bailo}/`.

## Dependencies

`Blocked by (soft): 2026-12-26-hmgcc-jan14-poc-and-bid-v1`
`Affected repos: hmgcc`
