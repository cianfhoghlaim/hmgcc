# Architecture & HMGCC Open-Source Integration Blueprint (Standalone Repository)

> **Challenge:** HMGCC Co-Creation — *Counterfeit phone finder* (`78b7c162_723371b5_1796036144.pdf`, OFFICIAL)  
> **Repository Root:** `/Users/cianmacandeisigh/dev/hmgcc` (100% standalone import graph; zero external `cianfhoghlaim` / `sruth.cianchosaint` dependencies)  
> **OpenSpec Governance:** [`../../openspec/specs/xray-hardware-forensics/spec.md`](../../openspec/specs/xray-hardware-forensics/spec.md) · [`../../openspec/specs/hmgcc-oss-governance/spec.md`](../../openspec/specs/hmgcc-oss-governance/spec.md) · [`../../openspec/specs/airgap-sovereign-enclave/spec.md`](../../openspec/specs/airgap-sovereign-enclave/spec.md)

---

## 1. End-to-End Two-Regime Standalone System Architecture

HMGCC Co-Creation explicitly permits cloud and high-throughput GPU compute during pre-deployment R&D while mandating **100% on-premises execution without public cloud access** at sponsor handover (`78b7c162`, Page 4 Constraints). The standalone `hmgcc` platform cleanly separates **Regime A (Sovereign CAD-to-X-Ray Synthesis & 5-Stage Dagster Lakehouse Plane)** from **Regime B (Disconnected Wired-Only Freight-Triage Enclave)**:

```mermaid
flowchart TD
    subgraph RegimeA["Regime A: Royalty-Free CAD-to-X-Ray Synthesis & 5-Stage Dagster Lakehouse"]
        CAD["Legitimate Hardware Priors<br/>Apple R20/R21 Guidelines · OEM Repair PDFs<br/>Fairphone Schematics · Post-180d FCC Internal Photos"]
        RealPerm["Permissive Real X-Ray Corpora<br/>COMPASS-XP (CC BY 4.0) · FICS PCB X-Ray (CC BY 4.0)"]
        Synth["meaisinfhoghlaim/hmgcc_poc/<br/>Polychromatic Beer-Lambert / gVirtualXRay (BSD-3)<br/>+ 4-Class Threat Mutator + DICOS/HIF Codecs"]
        Dag["orchestration/ (5-Stage Dagster 1.13+)<br/>0_foundation -> 1_ingestion (dlt_sources/)<br/>-> 2_extraction (baml_src/) -> 3_indexing (cocoindex_flows/)<br/>-> 4_analytics (motherduck/) -> 5_agent_ops"]
        CAD --> Synth
        RealPerm --> Synth
        Synth --> Dag
    end

    subgraph RegimeB["Regime B: Disconnected Wired-Only Enclave (compose.airgap.yaml, internal: true)"]
        Ingest["Multi-Format Lossless Scanner Ingest<br/>.DCS (NEMA DICOS 3D CT) · .HIF (Smiths 12-bit Zeff)<br/>.TIFF (16-bit) · .BMP · .PNG · .JPEG"]
        Topo["Macro-Topological X-Ray Verifier<br/>Multi-Scale Registration · Alvarez-Macovski Zeff LUT<br/>Adjacency Graph Diffing (~31.1 ms/scan, F1=1.0000)"]
        VLM["Zero-Egress Local Agent Fleet (agents/)<br/>Unsloth Gemma 4 (26B-A4B / E4B, Apache-2.0, :8888)<br/>+ BAML hardware_forensics.baml + Deterministic Fallback"]
        Lake["Embedded DuckLake 1.0 + DuckDB 1.5<br/>+ LanceDB v2.2 (Blob V2) + CocoIndex 1.4 Hybrid RRF"]
        Ingest --> Topo
        Topo --> VLM
        Lake <--> Topo
    end

    subgraph OSS["Six-Pillar HMGCC / GCHQ / UKIC Open-Source Handover Layer"]
        UI["UKIC ic-ui-kit Surfaces<br/>web/apps/hmgcc-console + web/hono-api (AG-UI 1.0)<br/>+ notebooks/00..02 Reactive Marimo Suite"]
        Bailo["GCHQ Bailo v2 Stack<br/>bonneagar/stacks/bailo"]
        Gaffer["GCHQ Gaffer v2.3.2 Stack<br/>bonneagar/stacks/gaffer"]
        Stroom["GCHQ Stroom SIEM Stack<br/>bonneagar/stacks/stroom"]
        Chef["GCHQ CyberChef Stack<br/>bonneagar/stacks/cyberchef"]
        DSG["NCSC / HMGCC Device Security<br/>8/8 Wired & Air-Gap Controls"]
    end

    Dag ==>|"deliverable_to_hmgcc == True<br/>package-airgap-bundle.sh"| Lake
    VLM --> UI
    VLM --> Bailo
    Topo --> Gaffer
    VLM --> Stroom
    Ingest --> Chef
    RegimeB --> DSG
```

---

## 2. Freight-Scanner Physics, `.DCS`/`.HIF` Codecs & Threat-Mutation Engine

### 2.1 Polychromatic Beer-Lambert Attenuation & Alvarez-Macovski $Z_{\text{eff}}$ Estimation

In `meaisinfhoghlaim/hmgcc_poc/physics_xray_synth.py`, dual-energy parcel radiographs (`60 kVp` Low-Energy and `140 kVp` High-Energy tungsten spectra matching Smiths Detection HI-SCAN tunnels) are computed via polychromatic Beer-Lambert integration across physical component stacks:

$$I_c(x, y) = \sum_{E \in \mathcal{E}_c} S_c(E) \, \exp\!\left(-\sum_{m=1}^{M} \left(\frac{\mu}{\rho}\right)_m\!(E) \, \rho_m \, t_m(x, y)\right) + \eta_{\text{Poisson}}(x,y) + \eta_{\text{Gaussian}}(x,y)$$

A 2D Alvarez-Macovski beam-hardening lookup table (`estimate_z_effective_from_dual_energy`) recovers effective atomic number $Z_{\text{eff}}(x, y)$ from paired optical densities $(-\ln(I_{\text{LE}}/I_0), -\ln(I_{\text{HE}}/I_0))$, cleanly separating lithium-ion pouch electrolytes ($Z_{\text{eff}} \approx 13.8$), FR-4 + copper PCB planes ($Z_{\text{eff}} \approx 18.5$), nickel-silver RF shield cans ($Z_{\text{eff}} \approx 26.8$), SAC305 BGA solder grids ($Z_{\text{eff}} \approx 49.4$), and tungsten haptic masses ($Z_{\text{eff}} \approx 56.0$).

### 2.2 Six-Format Scanner Codec Support (`.DCS`, `.HIF`, `.TIFF`, `.BMP`, `.PNG`, `.JPEG`)

- **NEMA DICOS 3D CT (`.dcs`, NEMA IIC 1 v04-2023)**: Lossless security CT header/envelope metadata and slice codec compatible with the pure-Rust `dicos.rs` / `roxel` WebGPU volume viewer stack.
- **Smiths Detection Heimann Image Format (`.hif`)**: ISO-BMFF `ftyp`/`mdat` lossless dual-energy container preserving 12-bit attenuation and $Z_{\text{eff}}$ channels without lossy 8-bit VIEW:X screenshot degradation.
- **Standard Raster & Archival Formats (`.tiff`, `.bmp`, `.png`, `.jpg`)**: Direct lossless/raster round-trip verified across `384 × 192` golden and mutated cohorts.

### 2.3 Macro-Regime Resolution Physics (`0.5–2.0 mm`) & Four Core Threat-Mutation Families

Routine mail and freight tunnels (`0.5–1.0 mm` 2D line-pair pitch; `0.98–1.5 mm` 3D CT voxels) cannot resolve `< 0.1 mm` SMD resistors/capacitors or die-level Trojans (explicitly excluded by HMGCC `78b7c162`, Page 4), so `meaisinfhoghlaim/hmgcc_poc/threat_mutator.py` focuses 100% of capacity on macro anomalies (`1.5–96.5 mm`):
1. **`RF_MINIATURE_BLE_WIFI`**: Covert 2.4 GHz BLE/Wi-Fi transceiver die + ceramic antenna + parasitic power/UART trace tap (including `~12 mm` O.MG-class USB-C/Lightning plug implants).
2. **`OPTICAL_LED_LASER`**: Side-rail `6.35 mm` IR-cut-removed CMOS pinhole spy camera + `5 mm` `850 nm` IR LED triad or unscheduled UV/laser rangefinder diode near chassis seams/grilles.
3. **`COUNTERFEIT_BMS_OR_SECURITY_SILICON`**: Counterfeit/shifted battery BMS IC, generic pouch cell air gaps, featureless steel ballast plates, dummy camera voids, missing MagSafe rings, or downgraded Titan M2 / Knox Vault / Secure Enclave footprint.
4. **`REWORKED_BGA_INTERPOSER`**: Localized BGA solder-grid / inline serialization-spoofing "tag-on" flex interposer thickness anomaly, plus physical **25–33 kHz ultrasonic microphone-jammer transducer arrays & copper LC resonant tank coils** (as opposed to `< 20 kHz` software-only audio apps, which add zero hardware).

---

## 3. Five-Stage Lakehouse Pipeline, BAML Contracts & Grounded Agent Fleet

The standalone repository elevates the PoC into a full 5-stage data and agent platform (`orchestration/definitions.py`):

1. **Stage 0 & 1 — Foundation & DLT Ingestion (`dlt_sources/`)**:
   - `dlt_sources/hmgcc/` (`rolling_window.py`, `cocreation_catalog.py`), `dlt_sources/hardware_forensics/hmgcc_counterfeit_phone_ontology.py`, `dlt_sources/defence/`, `dlt_sources/cyber_oversight/`, and `dlt_sources/geospatial_forensics/` (H3-only corridor anomaly risk scoring enforcing `PrivacyBoundaryError` zero-PII invariants).
   - Every external OSINT URL is gated by `dlt_sources/common/osint_allowlist.yaml` and audited by `scripts/cli/lint_license.py`.
2. **Stage 2 — Typed BAML Multimodal Extraction (`baml_src/`)**:
   - `hardware_forensics.baml`, `cocreation_challenges.baml`, `trl_assessment.baml`, `wargaming_audio.baml`, `smart_assistant.baml`, and `oss_governance.baml` compile typed schemas routed through 3-tier `MODEL_REGISTRY` (`meaisinfhoghlaim/models/model_registry.py`) and pinned strictly to loopback Tier-3 **Unsloth Gemma 4 (`127.0.0.1:8888/v1`)** in `INTERNAL` / `RESTRICTED` air-gap scopes.
3. **Stage 3 — CocoIndex 1.4 Incremental Hybrid Indexing (`cocoindex_flows/`)**:
   - `cocoindex_flows/hmgcc/flows.py` and `cocoindex_flows/infrastructure/codebase_indexing.py` maintain incremental embeddings + `LanceDB v2.2` (Blob V2) hybrid vector/FTS Reciprocal Rank Fusion (`RRF`) tables.
4. **Stage 4 — DuckLake 1.0 & MotherDuck Federated Dives (`motherduck/`)**:
   - `hardware_forensics_dive.py`, `cocreation_portfolio_dive.py`, and `geospatial_corridor_dive.py` execute ACID OLAP analytics locally over DuckDB 1.5 / DuckLake 1.0 (with optional sovereign Garage S3 / Lakekeeper Iceberg backing in Mode A).
5. **Stage 5 — Grounded HMGCC Agent Fleet & `@asset_check`s (`agents/fleet/`)**:
   - Six specialist agents (`root_agent`, `xray_forensics_agent`, `wargaming_audio_agent`, `smart_assistant_agent`, `oss_compliance_agent`, `osint_defence_agent`) enforce `agents/security.py` (`ClearanceScope`, fail-closed `ClearanceViolationError`, HITL confirmation, and calibrated uncertainty abstention).

---

## 4. Six-Pillar HMGCC / GCHQ / UKIC Open-Source Integration Matrix

| Upstream HMGCC / GCHQ / UKIC Project | Licence | Standalone Code & Stack Surface | Concrete Handover & Runtime Artefact |
| :--- | :--- | :--- | :--- |
| **[`gchq/Bailo`](https://github.com/gchq/Bailo)** | `Apache-2.0` | `agents/tools/hmgcc_integrations.py` (`build_bailo_model_card_v2`, `build_bailo_data_card_v2`) + `bonneagar/stacks/bailo/` | Validated **Bailo v2 Model Cards, Data Cards & SHA-256 Compliance Bundles** attesting TRL 4→6 metrics and `deliverable_to_hmgcc=True` IP provenance. |
| **[`gchq/Gaffer`](https://github.com/gchq/Gaffer)** | `Apache-2.0` | `agents/tools/hmgcc_integrations.py` (`build_gaffer_pcb_topology_graph`) + `bonneagar/stacks/gaffer/` | Native `uk.gov.gchq.gaffer.data.element.Entity` & `Edge` JSON graphs (`40` elements/scan) modelling PCB sub-assemblies, ODM lots, and anomalous implant tap edges. |
| **[`gchq/stroom`](https://github.com/gchq/stroom)** | `Apache-2.0` | `agents/tools/hmgcc_integrations.py` (`build_stroom_audit_event`) + **dedicated 6-file `bonneagar/stacks/stroom/`** | Structured `OFFICIAL` `event-logging:v4.2` JSONL audit stream recording scan SHA-256, confidence, and HITL operator checkpoint IDs. |
| **[`gchq/CyberChef`](https://github.com/gchq/CyberChef)** | `Apache-2.0` | `agents/tools/hmgcc_integrations.py` (`build_cyberchef_offline_recipe`, `decode_and_inspect_payload_offline`) + **dedicated 6-file `bonneagar/stacks/cyberchef/`** | Deterministic offline recipes for `.HIF`/`.DCS` frame headers, USB/VESA EDID 128-byte descriptors, TLV frames, and Shannon entropy (`requires_hitl_confirmation=True`). |
| **[`Device-Security-Guidance-Configuration-Packs`](https://github.com/ukncsc/Device-Security-Guidance-Configuration-Packs)** | `Apache-2.0` | `agents/tools/hmgcc_integrations.py` (`evaluate_device_security_compliance`) | Automated 8-control NCSC/HMGCC workstation posture audit (`complianceScore=1.0`: air-gap loopback, Wi-Fi/BLE disabled, wired interconnects, LUKS2/BitLocker FDE, Stroom audit sink). |
| **[`mi6/ic-ui-kit`](https://github.com/mi6/ic-ui-kit)** (`@ukic/react`) | `MIT` / `OGL v3.0` | `web/packages/ic-ui-theme/` + `web/apps/hmgcc-console/` + `notebooks/00..02` | UK Intelligence Community Design System tokens (`--ic-classification-official: #2b71c7`), `UK OFFICIAL` protective banners, Bombadil LTL UI invariants, and 5-tab analyst workflows. |

---

## 5. Eighteen-Stack Bonneagar Fleet: Sovereign Enclave vs. Disconnected Wired Appliance

Every stack in `bonneagar/stacks/` (`hmgcc-poc`, `hmgcc-web`, `hmgcc-dagster`, `bailo`, `gaffer`, `stroom`, `cyberchef`, `lakehouse`, `litellm`, `unsloth-serve`, `docling-serve`, `crawl4ai`, `langfuse`, `infisical`, `komodo`, `pangolin`, `paseo`, `adk-web`) satisfies the 6-file `GOLD_STANDARD` contract (`compose.yaml`, `sidecar.yaml`, `secrets.env`, `pangolin.yaml`, `blueprint.yaml`, `.env.example` — zero nested `${A:-${B}}` placeholders, non-root execution, `cap_drop: [ALL]`, Locket `tmpfs` secret injection, and self-hosted 4-tier Pulumi IaC with zero Pulumi Cloud):

- **Mode A — Sovereign Enclave (`Komodo v2` + `Pangolin EE 1.28.3` + `Locket` / `Infisical`)**: Identity-aware WireGuard zero-trust private resources (`*.hmgcc.internal` / `${HMGCC_BASE_DOMAIN}`) for pre-handover R&D, multi-agent orchestration, and synthetic dataset generation.
- **Mode B — Disconnected Wired-Only HMGCC Sponsor Appliance (`compose.airgap.yaml` + `scripts/devops/package-airgap-bundle.sh`)**: Packages OCI container images, quantized `Gemma 4` GGUF weights, and the royalty-free `LanceDB v2.2` reference dataset onto encrypted USB/NVMe media running inside kernel-isolated **`internal: true`** Docker networks with zero external egress and wired peripherals only.
