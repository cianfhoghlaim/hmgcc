# IP Licensing, Dataset Provenance Firewall & UKRI/STFC TRL Evidence

> **Challenge:** HMGCC Co-Creation — *Counterfeit phone finder* (`78b7c162_723371b5_1796036144.pdf`, OFFICIAL)  
> **Commercial Collaborator:** Cranfield University (contracting & funding vehicle for HMGCC + Dstl Co-Creation)  
> **Standalone Governance:** [`../../LICENSE.md`](../../LICENSE.md) · [`./TRL-COMPLIANCE.md`](./TRL-COMPLIANCE.md) · [`../../openspec/changes/2026-12-26-hmgcc-jan14-poc-and-bid-v1/proposal.md`](../../openspec/changes/2026-12-26-hmgcc-jan14-poc-and-bid-v1/proposal.md)

---

## 1. HMGCC Co-Creation & Cranfield University Commercial IP Clauses

The official **Counterfeit phone finder** challenge brief (`78b7c162_723371b5_1796036144.pdf`, Pages 3, 8, and 9) establishes three binding intellectual-property and commercial exploitation conditions:

1. **Foreground IP Retained by Solution Provider (`FAQ #1`, Page 9)**:
   > *"As per the HMGCC Co-Creation terms and conditions, project IP shall belong exclusively to the solution provider, granting the Authority a non-exclusive, royalty free licence."*
2. **Mandatory Open-Format Royalty-Free Training Dataset Handover (`Project scope — Deliverables`, Page 3)**:
   > *"The software prototype and training dataset, handed over to the sponsors. Supply the dataset in an open format with a royalty-free license for internal use."*
3. **Dual-Use Commercial Exploitation Encouraged (`FAQ #2`, Page 9 & Stage 1/2 Rubric, Pages 6–7)**:
   > *"National security users include a wide range of different UK government departments which varies from challenge to challenge. This is a modest market and so we would encourage solution providers to consider dual use and commercial exploitation."*  
   Contracting and milestone funding (`£60,000 ex-VAT` across 12 weeks; covers 100% of time, materials, overheads, and indirect costs) are executed via **Cranfield University**.

---

## 2. ADR-004 Option C: Surgical `Apache-2.0` Deliverable Carve-Out vs. `BUSL-1.1 v2` OSINT Boundary

In the standalone `/Users/cianmacandeisigh/dev/hmgcc` repository, **ADR-004 Option C** (documented in [`../../LICENSE.md`](../../LICENSE.md) and [`./TRL-COMPLIANCE.md`](./TRL-COMPLIANCE.md)) cleanly separates the **HMGCC Co-Creation Contract Deliverables** from the **British-Isles Public-Sector OSINT Governance Substrate**:

| Architectural Zone | Standalone `/Users/cianmacandeisigh/dev/hmgcc` Paths | Governing Licence & Grant | Rationale & Legal Isolation |
| :--- | :--- | :--- | :--- |
| **Zone 1 — Carved-Out HMGCC Contract Deliverable Software** | `meaisinfhoghlaim/hmgcc_poc/`, `meaisinfhoghlaim/wargaming_audio/`, `baml_src/{hardware_forensics,wargaming_audio,smart_assistant,oss_governance}.baml`, `agents/tools/hmgcc_integrations.py`, `web/`, `notebooks/01_counterfeit_phone_xray_workbench.py`, `scripts/cli/run_hmgcc_poc_demo.py`, and `bonneagar/stacks/{hmgcc-poc,hmgcc-web,bailo,gaffer,stroom,cyberchef}/` | **Foreground IP owned by Licensor (`Cian Pierce Lyons`)**; delivered to HMGCC / Dstl / jHub / Cranfield University under **explicit `Apache-2.0` + Perpetual Non-Exclusive Royalty-Free UK Crown Internal-Use Licence** | Zero `BUSL-1.1` non-commercial restriction on UK Government deployment or on our dual-use commercial spin-out ([`PLAN-05`](../plans/PLAN-05-DUAL-USE-SOVEREIGN-ENCLAVE-APPLIANCE-AND-COMMERCIAL-SPINOUT.md)). Verified by zero imports from `BUSL-1.1` OSINT crawlers. |
| **Zone 2 — Carved-Out Deliverable X-Ray Training & Validation Dataset** | Exported `LanceDB v2.2` / Parquet / `.HIF`+`.DCS`+`.TIFF`+JSON archive filtered fail-closed to `deliverable_to_hmgcc == True` (`gVirtualXRay` synthetic scans + `COMPASS-XP` + `FICS PCB X-ray` + permissive CAD templates) | **Open Format + Perpetual Royalty-Free Internal-Use Licence (`CC BY 4.0` / `BSD-3-Clause-generated`)** | Satisfies `78b7c162` Page 3 verbatim (*"open format with a royalty-free license for internal use"*). Verified by `assert_deliverable_to_hmgcc()` and Bailo Data Card v2 (`60/60` pass). |
| **Zone 3 — British-Isles Public-Sector OSINT & Corridor Governance Substrate** | `dlt_sources/{defence,cyber_oversight,geospatial_forensics}/`, `dlt_sources/common/osint_allowlist.yaml`, and multi-constituency OSINT oversight modules | **`BUSL-1.1-v2-cianchosaint`** ([`../../LICENSE.md`](../../LICENSE.md) — British-Isles public-sector Additional Use Grant naming HMGCC in Clause `(b)(x)`, 3-step foreign-use gate, warrant-to-enforce; converts to `AGPL-3.0` after 4 years) | Protects British-Isles sovereign OSINT crawlers against unauthorised foreign intelligence exploitation while keeping all HMGCC Co-Creation deliverables 100% `Apache-2.0` / royalty-free. |

### Third-Party Open-Source Dependency Licence Audit (100% Royalty-Free Compatible)

| Component | Role in Standalone Platform & 12-Week Deliverable | Upstream Licence | Deliverable Handover Compatible? |
| :--- | :--- | :--- | :---: |
| **`gVirtualXRay` (`gVXR` / `SimpleGVXR`)** | GPU Beer-Lambert 2D multi-energy & 3D CT synthetic X-ray forward projection | `BSD-3-Clause` | **Yes** |
| **Google `Gemma 4` (`26B-A4B MoE`, `E4B`)** | On-premises multimodal Vision-Language explainability & $1000\times 1000$ bbox grounding | `Apache-2.0` | **Yes** |
| **Alibaba `Qwen 3.6` (`35B-A3B MoE`)** | Optional secondary local agentic verifier (`:8889/v1`) | `Apache-2.0` | **Yes** |
| **`dicos.rs` & `roxel`** | Pure-Rust NEMA DICOS (`.DCS`) 3D security CT parser & WebGPU volume viewer | `MIT` / `Apache-2.0` | **Yes** |
| **GCHQ `Bailo`, `Gaffer`, `Stroom`, `CyberChef`** | ML compliance cards, PCB/supply-chain graph store, OFFICIAL event-logging, binary inspection | `Apache-2.0` | **Yes** |
| **NCSC `Device-Security-Guidance-Configuration-Packs`** | Air-gapped & wired workstation compliance policy baselines | `Apache-2.0` (Crown Copyright) | **Yes** |
| **UKIC `ic-ui-kit` (`@ukic/react`)** | Intelligence Community Design System components & typography | `MIT` / `OGL v3.0` | **Yes** |
| **`DuckDB 1.5`, `DuckLake 1.0`, `LanceDB v2.2`, `dlt`, `CocoIndex 1.4`, `Dagster`, `BAML`, `Marimo`, `Hono`, `React`** | Local embedded lakehouse, 5-stage orchestration, Blob V2 multimodal storage, typed VLM schemas, analyst UI | `MIT` / `Apache-2.0` | **Yes** |
| **Bria `FIBO` (8B DiT)** | *Optional internal R&D clutter exploration only* | Non-Commercial base licence | **EXCLUDED** (`deliverable_to_hmgcc=False`; never enters handed-over dataset) |

---

## 3. Strict Dataset Provenance Firewall (`deliverable_to_hmgcc=True` vs `False`)

Detailed corpus analysis ([`../corpus/02-COUNTERFEIT-PHONE-XRAY-AND-INDUSTRIAL-DATA.md`](../corpus/02-COUNTERFEIT-PHONE-XRAY-AND-INDUSTRIAL-DATA.md)) confirms that famous academic airport-baggage datasets enforce `CC BY-NC` or `Research-Only` terms. `dlt_sources/hardware_forensics/hmgcc_counterfeit_phone_ontology.py` and `meaisinfhoghlaim/hmgcc_poc/physics_xray_synth.py` enforce a **fail-closed `NonDeliverableDatasetError` gate**:

### 3.1 Approved Royalty-Free Deliverable Assets (`deliverable_to_hmgcc = True`)

| Asset Class / Repository | Scale & Modality | Licence | Role in Handed-Over HMGCC Dataset |
| :--- | :--- | :--- | :--- |
| **`physics_guided_synthetic_xray_mutations`** (`hmgcc_poc` / `gVirtualXRay`) | Multi-angle 2D dual-energy (`.HIF`/`.TIFF`/`.BMP`/`.PNG`/`.JPEG`) & 3D CT (`.DCS`) golden + mutated smartphone scans | `generated_royalty_free` (`BSD-3-Clause` engine over permissive CAD) | **Primary labelled make/model & implant training corpus**; enables `< 2 hr` onboarding of new phone models without manual warehouse scanning. |
| **`COMPASS-XP`** (Zenodo `2654887`) | `11,568` images (`1,928` poses × `501` objects × `6` modalities: RGB + Low-E, High-E, Density, Colour, Greyscale X-ray) | `CC BY 4.0` | **Deliverable real dual-energy calibration set**; anchors $Z_{\text{eff}}$ pseudo-colour transfer and authentic parcel background clutter. |
| **`FICS PCB X-ray & FPIC`** (Univ. of Florida) | 3D X-ray CT slice stacks + raw unaligned 2D PCB X-rays + optical PCB annotations | `CC BY 4.0` | **Deliverable real multi-layer PCB tomography set**; calibrates copper trace/via attenuation density and BGA/shield-can textures. |
| **`Zenodo 21700 Li-Ion EDDT`** (Zenodo `23320488`) | Energy-Dispersive X-ray Diffraction Tomography cross-sections of commercial Li-ion cells | `CC BY 4.0` / Open Access | **Deliverable real battery density baseline**; calibrates authentic wound electrode attenuation vs counterfeit pouch voids. |
| **`open_ecad_3d_component_geometries`** | Parametric 3D `.STL` meshes derived from Apple Accessory Design Guidelines (R20/R21), OEM Self-Service Repair manuals, **Fairphone 3/4/5/Gen 6 open schematics**, **post-180-day US FCC Internal Photos** (47 CFR § 0.457 / KDB 726920 D01), and audited `CC0` / `CC BY 4.0` footprints | `permissive_royalty_free` (`CC0` / `CC BY 4.0` / factual dimensions) | **Deliverable golden reference CAD/topology library** powering visual component overlays and new-model retraining. |
| **Sprint 2 Physical Test Specimen Scans** | Real X-ray / CT scans captured during Sprint 2 on project-procured genuine & clone handsets | **100% Project Foreground IP** | **Deliverable independent real-hardware validation & holdout set** handed over royalty-free to HMGCC. |

### 3.2 Quarantined Benchmark-Only Assets (`deliverable_to_hmgcc = False` — Hard-Blocked from Handover)

| Quarantined Corpus | Scale | Restrictive Licence | Enforcement Action |
| :--- | :--- | :--- | :--- |
| **`HiXray`** (`45,364` scans), **`LDXray`** (`146,997` scans), **`PIDray`/`PIXray`** (`129,532` scans), **`SIXray`/`GDXray`** (`1.07M` scans), **`ALERT CT TO4`** (`188` CT volumes), **`Glimpse Battery CT`** (`1,015` CT stacks) | Academic baggage & battery benchmarks | `CC BY-NC 4.0` / `CC BY-NC-SA 4.0` / Research-Only | Rejected at export by `assert_deliverable_to_hmgcc()` (`NonDeliverableDatasetError`); `0 bytes` included in weights or handed-over dataset. |
| **`iFixit` Raw Photos, `Lumafield` Voyager Scans & `Bria FIBO` Renders** | Web teardowns, proprietary CT showcases & NC diffusion images | `CC BY-NC-SA` / Proprietary / NC | Excluded from dataset bundling; only factual millimetre measurements verified against FCC/OEM drawings enter parametric CAD. |

---

## 4. UKRI / STFC Technology Readiness Level (TRL) Evidence Matrix

Per `78b7c162` FAQ #11 and [`./TRL-COMPLIANCE.md`](./TRL-COMPLIANCE.md), TRL progression across the active Jan 14 bid (`2026-12-26-hmgcc-jan14-poc-and-bid-v1`) and the Five Future Best Plans (`plan-01` .. `plan-05`) is anchored in auditable repository evidence:

| UKRI / STFC TRL Level & Verbatim Definition | Milestone Gate | Auditable Evidence in `/Users/cianmacandeisigh/dev/hmgcc` |
| :--- | :--- | :--- |
| **TRL 1–3**: *Basic principles → concept formulated → analytical & experimental PoC* | Completed (Pre-Bid) | Polychromatic Beer-Lambert equations, 0.5–2.0 mm freight-scanner bounds, FCC 180-day `KDB 726920` prior strategy, and compiled BAML schemas (`baml_src/`). |
| **TRL 4 (Current Day-0 Baseline)**: *technology basic validation in a laboratory environment* | **Achieved Today (Dec 2026 / Jan 14 Stage 1 Bid)** | Standalone `meaisinfhoghlaim/hmgcc_poc/` (12 models / 5 OEMs, 60-scan `F1=1.0000`, `FP=0`, `IoU=0.8740`, `31.13 ms/scan`), `wargaming_audio/` (`.odt` 18-speaker engine), 5-stage Dagster `orchestration/`, 18 `GOLD_STANDARD` Bonneagar stacks, UKIC web console + 3 Marimo workbenches, and `openspec validate --all --strict` exit 0. |
| **TRL 5 (HMGCC Mandatory 12-Week Floor)**: *technology basic validation in a relevant environment* | **Week 8 Gate (End of Sprint 2)** | Full 3D `.STL` → `gVirtualXRay` + real `COMPASS-XP`/`FICS` + physical genuine/clone handset X-ray validation across **14 phone models / 5 OEMs**; native `.HIF`, `.DCS` (`dicos.rs`), `.TIFF`, `.BMP`, `.JPEG` ingestion; **`> 85%` independent validation accuracy** on offline COTS GPU hardware. |
| **TRL 6 (Committed Week 12 Contract Deliverable)**: *technology model or prototype demonstration in a relevant environment* | **Week 12 Handover (End of Sprint 3)** | Disconnected wired air-gap customs triage appliance (`compose.airgap.yaml` + `package-airgap-bundle.sh`), `< 2 hr` automated 15th-model onboarding, signed royalty-free `LanceDB v2.2` open dataset archive, Bailo v2 Model/Data Cards, Gaffer topology pack, Stroom `OFFICIAL` audit feed, and Final Technical Report. |
| **TRL 7–8 (`PLAN-01` .. `PLAN-05` Operational Pilots)**: *prototype demonstration in operational environment → qualified system* | **Q3 2027 – 2028 Follow-On** | Inline UK Border Force / HMRC mail-hub shadow-mode conveyor trial ([`PLAN-01`](../plans/PLAN-01-COUNTERFEIT-PHONE-FINDER-3D-CBCT-AND-BORDER-PILOT.md)) and turnkey Sovereign Enclave Appliance rollout ([`PLAN-05`](../plans/PLAN-05-DUAL-USE-SOVEREIGN-ENCLAVE-APPLIANCE-AND-COMMERCIAL-SPINOUT.md)). |

---

## 5. Protective Security, Supply-Chain & Trusted Research Compliance

- **Classification & Personnel Vetting**: All contract work executes at **OFFICIAL**; team ready for **BPSS** checks prior to **19 March 2027** kick-off.
- **UK Sanctions, Arms Embargoes & NS&I Act 2021**: Zero collaboration, sub-contracting, or cloud routing involving UK-sanctioned/embargoed states; full compliance with the **National Security and Investment Act 2021** and **NPSA / NCSC Trusted Research and Secure Innovation** Core Security Measures.
- **Cyber Essentials / Cyber Essentials Plus**: Endpoint, firewall, patch-management, MFA, and least-privilege controls align to **Cyber Essentials** (at award) and **Cyber Essentials Plus** + NCSC `Device-Security-Guidance-Configuration-Packs` (`8/8` controls audited by `evaluate_device_security_compliance()`).
