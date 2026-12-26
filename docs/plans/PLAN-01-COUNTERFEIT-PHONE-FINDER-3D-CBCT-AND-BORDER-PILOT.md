# PLAN-01: Counterfeit Phone Finder — Phase 1 (12-Week Contract) to Phase 2 3D CBCT UK Border Force & Freight Pilot

> **OpenSpec Change:** [`../../openspec/changes/plan-01-counterfeit-phone-3d-cbct-scaleup/proposal.md`](../../openspec/changes/plan-01-counterfeit-phone-3d-cbct-scaleup/proposal.md)  
> **Canonical Specs:** [`xray-hardware-forensics`](../../openspec/specs/xray-hardware-forensics/spec.md) · [`hmgcc-oss-governance`](../../openspec/specs/hmgcc-oss-governance/spec.md)  
> **Target Sponsors & Customers:** HMGCC Co-Creation & Cranfield University (`78b7c162`) → UK Border Force (Home Office), HMRC Postal/Air-Freight Hubs, DHL / FedEx / Royal Mail International Sortation  
> **UKRI / STFC TRL Trajectory:** `current_trl = 4` (Day-0 PoC) → `TRL 6` (Week 12 Contract Handover) → **`target_trl = 8`** (Qualified Inline Conveyor Tunnel System)

---

## 1. Strategic Objective & Operational Problem

Phase 1 (`19 March – 11 June 2027`, `£60,000 ex-VAT`, detailed in [`../bid/STAGE2-12-WEEK-SPECIFICATION.md`](../bid/STAGE2-12-WEEK-SPECIFICATION.md)) delivers a `TRL 6` offline demonstrator classifying **14 smartphone models across 5 OEMs/ODMs** at `>85%` independent validation accuracy across `.DCS`, `.HIF`, `.TIFF`, `.BMP`, `.PNG`, and `.JPEG` scans. **PLAN-01** defines the seamless **Phase 2 (`Q3 2027 – Q2 2028`) technical and operational scale-up** required by HMGCC Stage 2 Viability (*"Or have they got a project plan post stage 1? ... Are there rough costings for future work?"* — `78b7c162`, Page 7): scaling from a 14-model offline triage workstation (`TRL 6`) to an inline, `< 250 ms/parcel` **50+ model 3D Cone-Beam CT (CBCT) & Dual-Energy Freight Conveyor Appliance (`TRL 7 → TRL 8`)**.

---

## 2. Deep Technical Architecture (`TRL 4 → TRL 8` Evolution)

```mermaid
flowchart LR
    FCC["Automated FCC KDB 726920<br/>180-Day Post-Grant Harvester<br/>(dlt_sources/hardware_forensics)"] --> Mesh["Parametric 3D .STL/.STEP<br/>Extruder + Fairphone/OEM Specs<br/>(50+ Handset & Tablet Families)"]
    Mesh --> GVXR["GPU gVirtualXRay (BSD-3)<br/>+ TIGRE Cone-Beam CT Synth<br/>(100,000+ Multi-Pose .DCS/.HIF Volumes)"]
    GVXR --> Lance["LanceDB v2.2 (Blob V2)<br/>+ CocoIndex 1.4 Incremental RRF"]
    Scanner["Live Smiths HI-SCAN (.HIF) /<br/>NEMA DICOS 3D CT (.DCS)<br/>Conveyor Tap (Wired VLAN)"] --> Seg["TensorRT 3D/2.5D Voxel<br/>Sub-Assembly Segmenter<br/>+ Gaffer Topological Diff (<40 ms)"]
    Lance --> Seg
    Seg --> GRPO["Unsloth Gemma 4 Vision GRPO<br/>Zero-Hallucination Discrepancy<br/>Explainer (:8888 Loopback)"]
    GRPO --> Console["UKIC ic-ui-kit + roxel WebGPU<br/>Customs Officer Console<br/>+ Stroom OFFICIAL Audit Feed"]
```

### Key Phase 2 Engineering Innovations
1. **Full 3D Volumetric DICOS (`.DCS`) & Dual-Energy $Z_{\text{eff}}$ Voxel Decomposition**: Extends `meaisinfhoghlaim/hmgcc_poc/physics_xray_synth.py` from 2D dual-energy projections to full 3D cone-beam CT (`512 × 512 × 800` slices at `0.98–1.2 mm³` voxel pitch) with metal-streak artifact modelling (`TIGRE`), enabling detection of stacked counterfeit batteries and O.MG-class implanted USB-C connectors even when packed vertically beneath laptops or dense parcel clutter.
2. **Continuous Post-180-Day FCC `KDB 726920` Model-Onboarding Pipeline**: Automates Stage 1 of our 5-stage Dagster DAG (`orchestration/defs/1_ingestion/`) in Regime A to track newly unembargoed FCC Equipment Authorization Internal Photos (`47 CFR § 0.457`), building segmented 3D `.STL` golden baselines for **50+ Apple, Samsung, Google, Fairphone, Nothing, Xiaomi, Motorola, and Huaqin/Wingtech ODM platforms** with `< 90-minute` zero-code onboarding per new model.
3. **Unsloth Vision Reinforcement Learning (`GRPO`) Entailment Fine-Tuning**: Fine-tunes local **Apache-2.0 Gemma 4 (`E4B` & `26B-A4B`)** using Group Relative Policy Optimization (`GRPO`) with a topological-entailment reward function that penalizes any textual claim not backed by a non-zero residual cluster in `topological_verifier.py` (`0%` fabricated anomalies, `ECE < 0.025`).

---

## 3. Multi-Phase Milestones, Acceptance Gates & TRL Progression

| Phase & Window | UKRI TRL Gate | Deliverables | Quantitative Exit Criterion |
| :--- | :---: | :--- | :--- |
| **Phase 1 (`W1–W12`, Mar–Jun 2027)**<br/>*HMGCC Co-Creation Contract* | `TRL 4 → TRL 6` | 14-model 2D/3D `gVXR` + physical clone dataset (`28k` scans), `.HIF`/`.DCS`/raster loaders, UKIC console, `<2h` 15th-model retrain, Bailo/Gaffer/Stroom handover. | `>= 85%` independent validation accuracy; `100%` royalty-free dataset audit (`£60,000 ex-VAT`). |
| **Phase 2A (`M4–M9`, Q3–Q4 2027)**<br/>*HMGCC Follow-On / Border Force Shadow Pilot* | `TRL 6 → TRL 7` | 50-model 3D CBCT library (`100k+` volumes); wired read-only tap alongside a live Smiths HI-SCAN / DICOS CT belt at a UK international postal/freight hub (e.g., Langley HWDC / Coventry). | `< 250 ms` end-to-end parcel cycle; `>= 91%` make/model accuracy & `< 1.5%` false-alarm rate on 10,000 live parcels (`£165,000`). |
| **Phase 2B (`M10–M18`, H1 2028)**<br/>*Qualified Multi-Lane Production Rollout* | `TRL 7 → TRL 8` | NCSC-hardened 1U/2U rackmount edge appliance (`compose.airgap.yaml`), multi-lane Stroom SIEM correlation, and H3 freight-corridor anomaly analytics (`dlt_sources/geospatial_forensics/`). | Continuous 30-day `99.9%` uptime across `>= 4` screening lanes; formal IAO / Border Force accreditation (`£340,000`). |

---

## 4. Financial Budget, Commercial Pricing & IP Firewall

- **Phase 2A Funding (`£165,000 ex-VAT`, 6 Months)**: `£108,000` engineering/MLops (`2.0 FTE`), `£22,000` expanded 50-device genuine/counterfeit physical test library & CT beamtime, `£18,000` ruggedized 2U dual-GPU edge server (`NVIDIA L40S / 2× RTX 4000 Ada`), `£17,000` security accreditation, air-side clearances & travel.
- **Commercial Dual-Use Unit Economics**: Licensed to express air-freight integrators (`DHL`, `FedEx`, `UPS`) and mobile trade-in refurbishment hubs at **`£18,000 / screening lane / year`** (software + quarterly 50-model golden baseline updates), yielding `>82%` gross margin while UK Crown agencies retain their **royalty-free Phase 1 internal-use licence** and discounted Phase 2 Crown framework rates.
- **IP & Dataset Firewall**: 100% of the 100k+ synthetic `gVirtualXRay` (`BSD-3-Clause`), `COMPASS-XP` (`CC BY 4.0`), `FICS PCB` (`CC BY 4.0`), and project-captured physical scans enforce `deliverable_to_hmgcc = True`; zero `CC BY-NC` baggage benchmarks (`HiXray`/`PIDray`) ever enter training or handover.

---

## 5. Direct Mapping to `/Users/cianmacandeisigh/dev/hmgcc` Modules

- **Physics & 3D CT Codecs**: `meaisinfhoghlaim/hmgcc_poc/{physics_xray_synth,threat_mutator,topological_verifier,airgap_inference}.py`
- **Typed BAML & Evaluation**: `baml_src/hardware_forensics.baml` · `meaisinfhoghlaim/evaluation/`
- **5-Stage Pipeline & H3 Corridor Risk**: `dlt_sources/hardware_forensics/` · `dlt_sources/geospatial_forensics/` · `cocoindex_flows/hmgcc/flows.py` · `orchestration/definitions.py` · `motherduck/hardware_forensics_dive.py`
- **UKIC Operator UI & Air-Gap Stack**: `web/apps/hmgcc-console/src/views/XRayForensicsView.tsx` · `notebooks/01_counterfeit_phone_xray_workbench.py` · `bonneagar/stacks/{hmgcc-poc,hmgcc-web,bailo,gaffer,stroom}/`
