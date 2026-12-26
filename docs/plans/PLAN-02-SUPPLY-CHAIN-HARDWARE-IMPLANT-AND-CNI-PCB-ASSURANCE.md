# PLAN-02: Multi-Modal Hardware Supply-Chain, Cable/Interposer & CNI PCB Assurance Lab

> **OpenSpec Change:** [`../../openspec/changes/plan-02-supply-chain-cni-pcb-assurance/proposal.md`](../../openspec/changes/plan-02-supply-chain-cni-pcb-assurance/proposal.md)  
> **Canonical Specs:** [`xray-hardware-forensics`](../../openspec/specs/xray-hardware-forensics/spec.md) · [`hmgcc-oss-governance`](../../openspec/specs/hmgcc-oss-governance/spec.md)  
> **Target Sponsors & Customers:** HMGCC TSCM & Hardware Assurance · MoD / DASA · NPSA (National Protective Security Authority) · UK Telecoms, Energy & Autonomous UAV Critical National Infrastructure (CNI)  
> **UKRI / STFC TRL Trajectory:** `current_trl = 4` → `TRL 6` (16-Week Lab Prototype) → **`target_trl = 7`** (Operational CNI Procurement Assurance Cell)

---

## 1. Strategic Objective & Threat Landscape

While `PLAN-01` targets high-throughput `0.5–2.0 mm` freight-tunnel screening of commercial handsets, national-security procurement and CNI operators face a deeper hardware-implant threat documented in [`../corpus/02-COUNTERFEIT-PHONE-XRAY-AND-INDUSTRIAL-DATA.md`](../corpus/02-COUNTERFEIT-PHONE-XRAY-AND-INDUSTRIAL-DATA.md):
- **Implanted USB-C / Lightning / HDMI Cables (`O.MG Elite Gen 3` class)**: Conceal an ESP32-class wireless SoC, stacked secondary die, and `2.4 GHz` Wi-Fi antenna inside a `12.05 × 6.30 mm` overmoulded plug while passing normal USB 2.0 traffic until triggered (`890 keys/sec` injection).
- **Malicious Field-Replaceable Units (FRUs) & Serialization Interposers**: Aftermarket touchscreen assemblies, BMS tag-on flexes, and board-to-board shim interposers (USENIX WOOT '17 *Shattered Trust*; USENIX Security '25) plus concealed `1.1 cm` electromagnetic fault-injection glitch coils positioned over ARM TrustZone SoCs.
- **Counterfeit & Tampered CNI / Tactical Assemblies**: Edge routers, smart-grid PLC/SCADA cards, tactical lithium batteries, and small-UAV flight controllers procured through multi-tier global distribution chains.

**PLAN-02** fuses **Micro/Meso-CT + 2D X-Ray Macro-Topological Diffing**, **GCHQ CyberChef USB/EDID/TLV/Firmware Descriptor Forensics**, and **GCHQ Gaffer Multi-Hop Supply-Chain Property Graphs** into an air-gapped **CNI Hardware Assurance Lab Workbench**.

---

## 2. Multi-Modal Fusion Architecture

```mermaid
flowchart TD
    XRay["2D Benchtop X-Ray & 30-200um Industrial CT<br/>(.DCS / .HIF / 16-bit .TIFF)<br/>meaisinfhoghlaim/hmgcc_poc/"] --> Topo["PCB, Connector & Cable Overmould<br/>Topological Verifier<br/>(Detects Bonded Dies, Coils & Interposer Shims)"]
    Probe["Quarantined Wired Electrical Sandbox<br/>USB Descriptor / VESA EDID 128B / JTAG IDCODE<br/>/ SPI Flash Entropy Capture"] --> Chef["Offline GCHQ CyberChef Engine<br/>(agents/tools/hmgcc_integrations.py<br/>+ bonneagar/stacks/cyberchef, HITL=True)"]
    BOM["Gerber / KiCad / Pick-and-Place BOM<br/>+ Octopart / Datasheet OCR<br/>(meaisinfhoghlaim/ocr/)"] --> Gaffer["GCHQ Gaffer v2.3.2 Multi-Hop Graph<br/>(Entity: Lot/Die/Vendor/Board<br/>Edge: SourcedFrom / TapsBus / AnomalousLink)"]
    Topo --> Gaffer
    Chef --> Gaffer
    Gaffer --> Bailo["Signed Bailo v2 Hardware & Dataset<br/>Assurance Certificate + Stroom OFFICIAL Log"]
```

### Core Technical Capabilities
1. **Connector Overmould & Layered PCB Cavity Verification**: Extends `physics_xray_synth.py` and `topological_verifier.py` with parametric CAD templates for USB-C, Lightning, RJ45-PoE, and HDMI connector shells (`0.05–0.5 mm` benchtop X-ray regime), flagging unscheduled wire-bond cavities, stacked Wi-Fi antennas, and `>0.15 mm` BGA interposer stand-off shifts.
2. **Quarantined CyberChef Binary & Bus-Descriptor Correlation**: Ingests read-only USB HID/CDC descriptors, 128-byte VESA EDID EEPROM dumps (display FRUs), and bootloader TLV headers through `decode_and_inspect_payload_offline()` (`requires_hitl_confirmation=True`), cross-checking observed VID/PID/EDID checksums and Shannon entropy against the X-ray-detected physical IC package count.
3. **Gaffer Multi-Hop Supply-Chain Lineage**: Extends `build_gaffer_pcb_topology_graph()` so every inspected board, component lot, distributor batch, and detected anomaly edge persists in `bonneagar/stacks/gaffer/`, enabling instant cross-batch queries (*"Which other CNI router deliveries share the PCB lot where an unscheduled UART tap was found?"*).

---

## 3. 16-Week Delivery Plan, Milestones & TRL Gates (`TRL 4 → TRL 7`)

| Phase / Sprint | Duration | Deliverables | Acceptance Gate & TRL |
| :--- | :---: | :--- | :--- |
| **WP1: Cable, Connector & Router Open-ECAD Library** | `Weeks 1–4` | KiCad / open-hardware 3D `.STL` templates (`bshada/open-schematics`, USB-C/RJ45/HDMI specs, open BMC/router/UAV flight boards) + `gVirtualXRay` benchtop 50–130 kVp synthesis. | `20` open-ECAD device/cable families (`100%` `deliverable_to_hmgcc=True`, `TRL 4+`). |
| **WP2: CyberChef Descriptor + X-Ray Cross-Modal Fusion** | `Weeks 5–8` | Automated correlation between physical X-ray die count inside connector shells and USB/EDID/TLV descriptor enumeration (`oss_compliance_agent` + `xray_forensics_agent`). | `100%` detection of dormant O.MG-style dual-die cables & spoofed EDID display FRUs (`TRL 5`). |
| **WP3: Gaffer Multi-Batch Provenance & Bailo Lot Signing** | `Weeks 9–12` | Live Gaffer `2.3.2` multi-hop lot-contagion queries in `GafferTopologyView.tsx` + cryptographic SHA-256 Bailo v2 Hardware Assurance Cards & Stroom `OFFICIAL` audit trail. | `< 150 ms` 4-hop supply-chain contagion query across `100,000` Gaffer elements (`TRL 6`). |
| **WP4: CNI / TSCM Benchtop Lab Operational Trial** | `Weeks 13–16` | Wired air-gapped trial with benchtop cabinet X-ray scanner + quarantined USB/EDID capture box at a UK CNI / defence hardware intake lab. | `< 90 s` full physical + descriptor clearance per cable/board (`TRL 7`). |

---

## 4. Budget, Commercial Model & IP Firewall

- **Phase 1 R&D Budget (`£75,000 ex-VAT`, 16 Weeks via HMGCC Co-Creation / DASA Open Call)**: `£52,000` specialist hardware-security & graph engineering, `£9,500` benign/modified cable, FRU display, router & UAV test specimens + cabinet micro-CT beamtime, `£6,000` optically isolated wired descriptor capture rig + air-gap GPU host, `£7,500` CE+ assurance & overheads.
- **Dual-Use Commercial Model**: Annual software + golden-ECAD subscription at **`£45,000 / year / CNI or telecoms assurance lab`** plus **`£250 / high-assurance server or telecom board batch certificate`** for data-centre, energy-grid, and defence prime subcontractors.
- **IP & Licence Posture**: Delivered under **ADR-004 Option C (`Apache-2.0` + non-exclusive royalty-free UK Crown licence)**; strictly excludes proprietary OEM leaked boardviews (`mobile-manuals` etc.), relying exclusively on open KiCad/Gerber repositories, statutory FCC filings, and customer-supplied first-party design files.

---

## 5. Direct Mapping to `/Users/cianmacandeisigh/dev/hmgcc` Modules

- **X-Ray & OCR Engines**: `meaisinfhoghlaim/hmgcc_poc/` · `meaisinfhoghlaim/ocr/`
- **Gaffer, CyberChef & Bailo Bridges**: `agents/tools/hmgcc_integrations.py` · `baml_src/{hardware_forensics,oss_governance}.baml` · `agents/fleet/{xray_forensics_agent,oss_compliance_agent}.py`
- **Data & UI Surfaces**: `dlt_sources/{hardware_forensics,cyber_oversight}/` · `web/apps/hmgcc-console/src/views/{GafferTopologyView,OssGovernanceView}.tsx` · `bonneagar/stacks/{gaffer,cyberchef,bailo,stroom}/`
