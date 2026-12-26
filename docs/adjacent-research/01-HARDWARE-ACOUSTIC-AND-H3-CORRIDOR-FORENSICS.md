# 01 — Hardware, Acoustic, and H3 Corridor Forensics (Spatial Risk & Statutory Chain of Custody)

> **Refactored Lineage:** Synthesised from `sruth/cianchosaint/docs/ROAD-RISK-ENGINE.md` and `sruth/cianchosaint/docs/case-study/plate-to-social-media-statutory-chain-uk-ni-roi.md`, paired with [02-COUNTERFEIT-PHONE-XRAY-AND-INDUSTRIAL-DATA.md](../corpus/02-COUNTERFEIT-PHONE-XRAY-AND-INDUSTRIAL-DATA.md).
>
> **Standalone Repository Mapping:** `dlt_sources/geospatial_forensics/`, `meaisinfhoghlaim/{hmgcc_poc,wargaming_audio,ocr}/`, `motherduck/geospatial_corridor_dive.py`, and `agents/security.py`.

---

## 1. Architectural Convergence: From Multi-Sensor Corridor Physics to Freight X-Ray Interdiction

In UK customs, mail sorting hubs (e.g., Langley HWDC, East Midlands air-freight hub, Belfast/Larne NI sea corridors), and police technical-surveillance operations, **inside-the-parcel hardware forensics** and **corridor-level spatial risk intelligence** form two halves of a single lawful interdiction loop:

1. **Pre-Scan & Corridor Anomaly Triage (`dlt_sources/geospatial_forensics/`):** Aggregates zero-PII `H3_HEXAGON` logistics, freight-corridor, infrastructure-disruption, and seizure-density signals across British-Isles ports, airports, and arterial freight routes so customs officers ("Evelyn Rogers") know *which consignment streams carry elevated counterfeit or modified-electronics risk* without tracking personal identifiers.
2. **Non-Destructive Radiographic & Optical Verification (`meaisinfhoghlaim/hmgcc_poc/` + `meaisinfhoghlaim/ocr/`):** Applies structural background/occlusion masking, Beer-Lambert dual-energy `Z_eff` decomposition, macro-topological graph diffing, and offline schematic/manifest OCR to flag counterfeit phones, side-rail IR spy cameras, laser/optical modifications, and `25–33 kHz` ultrasonic jammer hardware at conveyor speed (`~31 ms/scan`).
3. **Lawful Statutory Escalation & Evidential Chain of Custody:** Governs exact SHA-256 evidence hashing, Stroom `OFFICIAL` audit logging, HITL human verification, and statutory handover thresholds when a flagged parcel or seized modified handset transitions into a formal HMRC, UK Border Force, NCA, Met Police, or PSNI criminal investigation.

---

## 2. Fail-Closed H3 Geospatial Forensics & Licence Quarantine (`dlt_sources/geospatial_forensics/`)

Ported and refactored from `cianchosaint`'s Geospatial Risk Engine into `dlt_sources/geospatial_forensics/` and `motherduck/geospatial_corridor_dive.py`, the spatial subsystem enforces four non-negotiable engineering invariants:

```mermaid
flowchart LR
  FEEDS["Open Corridor & Environmental Feeds<br/>(USE_LOCAL_SCRAPES=true offline fixtures)"] --> GATE["Licence Quarantine Gate<br/>(assert_dataset_allowed -> LicenceQuarantineError)"]
  GATE --> CRS["Native Metre-CRS & H3 Hierarchy<br/>(EPSG:27700 GB · EPSG:29903 NI · EPSG:2157 IE -> H3 Res 6-10)"]
  CRS --> MASK["Structural & Elevation Masking<br/>(Bridge/Tunnel/Canopy + DSM - DTM > 3.5 m)"]
  MASK --> SCORE["5-Factor Corridor Anomaly Risk Score<br/>(assert_h3_only_no_pii -> PrivacyBoundaryError)"]
  SCORE --> DUCK["DuckLake Zero-PII H3 Tables<br/>+ Stroom OFFICIAL Audit"]
```

### 2.1 Four Machine-Enforced Spatial & Physics Primitives

1. **Fail-Closed Geospatial Licence Quarantine (`LicenceQuarantineError`):**
   - Just as `meaisinfhoghlaim/hmgcc_poc/` quarantines `CC BY-NC` X-ray datasets (`HiXray`, `PIDray`) from HMGCC handover, the geospatial licence gate maintains a machine-readable registry of approved open British-Isles feeds (with mandatory attribution strings) and **hard-blocks non-commercial or unapproved spatial datasets** (such as `fabdem_v1_2`, `osni_2010_lidar`, `opw_floodinfo_ie`, `tailte_mapgenie`, `epa_dtm_contours`) even during offline fixture runs.
2. **Native Metre-CRS Fidelity & H3 Resolution 6–10 Hierarchy:**
   - Rejects unprojected degree-based planar slope/distance distortion by enforcing native national metre grids — **Great Britain `EPSG:27700` (OSGB36 / British National Grid)**, **Northern Ireland `EPSG:29903` (Irish Grid)**, and **Republic of Ireland `EPSG:2157` (IRENET95 / ITM)** — before indexing cells into **Uber H3 Resolutions 6–10** (with pure-Python deterministic fallback when native `pyproj`/`h3` C wheels are absent on locked-down air-gapped hosts).
3. **Structural Deck, Canopy & Occlusion Masking Transfer:**
   - In terrain/corridor modelling, dual bridge/tunnel/viaduct/canopy masking (`OSM` structural tags + canopy interpolation over `copernicus_glo30` + `DSM - DTM > 3.5 m` elevated-deck recovery) prevents over-bridge artifacts from corrupting ground-level slope physics.
   - In `meaisinfhoghlaim/hmgcc_poc/topological_verifier.py`, the exact same mathematical principle drives **parcel clutter & chassis background stripping**: isolating the `384 × 192` smartphone bounding silhouette and expected OEM shield-can/frame keep-outs before computing connected-component Z-effective residual clusters (`min_cluster_area_px=24`, `anomaly_threshold=2.40`).
4. **Zero-PII `H3_HEXAGON` Privacy Firewall (`PrivacyBoundaryError`):**
   - Every spatial risk record enforces `entity_scope == "H3_HEXAGON"` and runs `assert_h3_only_no_pii()`, which **fails closed (`PrivacyBoundaryError`) if any dictionary or schema contains personal identifiers** (`vrm`, `license_plate`, `anpr`, `imei`, `imsi`, `mac_address`, `person_name`, `consignee_name`, `street_address`, `postcode`, `phone_number`).
   - Multi-factor 15-minute risk aggregation uses geometric 5th-root scaling in `[0, 1]` across volume exposure, transit/kinetic overrun physics (including 44-tonne HGV `10,864 kJ` / `20.1×` kinetic-energy & `0.45 s` air-brake lag models for heavy freight corridors), disruption, temporal cohort, and inspection-hub isolation.

---

## 3. Multi-Backend Offline Schematic/Manifest OCR & Acoustic Forensics

### 3.1 Offline Document, Manifest & Annotated-Schematic OCR (`meaisinfhoghlaim/ocr/`)
- Customs parcels and hardware tear-downs routinely pair **radiographs** (`.HIF` / `.DCS`) with **shipping manifests, FCC/CE regulatory labels, PCB silkscreen photographs, and hand-annotated schematics** (`4b8684bb` / `2df27754` Q22, Q65, Q107).
- `meaisinfhoghlaim/ocr/` provides an offline-first multi-backend OCR & layout router (classical deterministic OCR/table extraction + `bonneagar/stacks/docling-serve` + Tier-3 local Unsloth `Gemma 4` vision OCR on `:8888`) that extracts declared manifest make/model (`declared_model_id`), IMEI/FCC-ID format validity (without cloud lookup), and schematic callout labels so `MacroTopologicalVerifier` can immediately detect **Manifest-vs-Radiograph ODM fraud (`MODEL_MISMATCH_COUNTERFEIT`)**.

### 3.2 Acoustic & Laser Hardware Forensics Across Two Domains
Our corpus establishes two complementary national-security intersections of **optical/laser** and **acoustic** physics:
- **In Freight X-Ray Screening (`78b7c162`):** High-power laser diodes/collimators (`1.2 km` rangefinders, side-rail `850 nm` IR spy-camera LED triads) and covert silent **`25–33 kHz` ultrasonic MEMS microphone jammers** (`3×3` piezo arrays + wound-copper LC resonant tank boost coils) require dense physical hardware readily flagged by `MacroTopologicalVerifier`, whereas `<20 kHz` audible "jammer apps" are software-only.
- **In Classified Defence Wargaming (`a176bba9` -> `meaisinfhoghlaim/wargaming_audio/`):** Conversely, inside classified MoD wargaming rooms (*Camberley Kriegsspiel*), wireless/Bluetooth microphones are banned for counter-surveillance reasons, requiring **100% wired microphone arrays** feeding offline multi-channel speaker diarization (`>=18` simultaneous speakers / `60` players), military acronym normalisation, deterministic PII redaction, and immediate `.odt` transcription export.

---

## 4. Statutory Chain-of-Custody & Lawful Escalation Guardrails (UK, NI & Cross-Border)

When our software flags a counterfeit consignment, an `O.MG` implanted USB-C cable, a covert side-rail IR spy phone, or an illegal high-power laser module, operational use by UK Border Force, HMRC, NCA, PSNI, or British policing bodies must preserve **court-admissible evidential integrity** and obey strict statutory authority gates:

| Statutory Stage | Governing UK / NI / Cross-Border Legal Authority | Mandatory Platform Guardrail in `/Users/cianmacandeisigh/dev/hmgcc` |
|:--|:--|:--|
| **Stage 0: Automated Pre-Opening Triage & Evidence Hashing** | Customs and Excise Management Act 1979 (CEMA 1979) / Border Force mail & freight examination powers; public/operator intake stops at non-auto-submitting advisory | Every ingested `.HIF`/`.DCS`/`TIFF` scan and Bailo compliance bundle receives a **SHA-256 cryptographic digest** (`sha256Digest`), calibrated confidence score, visual residual overlay, and **ADK/AG-UI HITL checkpoint** — **never** autonomous enforcement action without officer review. |
| **Stage 1–2: Physical Inspection, Seizure & Consignment Attribution** | CEMA 1979 forfeiture/detention; Trade Marks Act 1994 (counterfeit goods); **DPA 2018 Part 3** law-enforcement processing (noting UK ICO's strict on-premises data-protection enforcement standards, e.g., PSNI enforcement notice) | All Zone B runtime processing runs **100% on-premises (`ClearanceScope.INTERNAL` / `RESTRICTED`)** with zero public cloud egress and immutable **Stroom `OFFICIAL` `event-logging:v4.2` JSONL** audit trails recording operator ID, timestamp, and HITL confirmation. |
| **Stage 3: Seriousness & Indictable Threshold for Modified/Laser/Spy Hardware** | **Article 8 ECHR** proportionality; **Laser Misuse (Vehicles) Act 2018** (UK-wide incl. NI, up to 5 yrs imprisonment); Computer Misuse Act 1990 (implanted `O.MG` / FRU hardware Trojans); Wireless Telegraphy Act 2006 | Distinguishes commercial trademark counterfeits (`SUSPICIOUS_COUNTERFEIT` / `MODEL_MISMATCH_COUNTERFEIT`) from active covert surveillance/exfiltration/jamming implants (`COVERT_IMPLANT_DETECTED`) in `XRayInspectionVerdict` and **Gaffer** anomaly edges. |
| **Stage 4: Lawful Forensic Device Examination & Decryption** | **PACE 1984** s.8/s.18–20 (E&W) & **PACE (NI) Order 1989** Art. 10/20–22 warrant/seizure + **RIPA 2000 s.49** decryption notices (ROI cross-border equivalent: *CJA 2011 s.15*) | Offline **CyberChef** USB/EDID/TLV/serial descriptor inspection (`agents/tools/hmgcc_integrations.py`) requires explicit **`requires_hitl_confirmation=True`** and logs full provenance to Stroom without modifying raw captured bytes. |
| **Stage 5–7: Upstream Supply-Chain & Cross-Border Coordination** | **IPA 2016 Part 3** (OCDA), **PACE Schedule 1**, **Crime (Overseas Production Orders) Act 2019**; **NPCC Open Source Guidance Levels 1–5** / **RIPA Part II** (**IPCO** & **IPT** oversight; **Sept 2025 McCullough Review** centralisation); **UK–EU TCA Part III** & **EU e-Evidence Reg (EU) 2023/1543** (NI <-> ROI corridors) | Multi-hop batch/lot/ODM board-sharing relationships export cleanly as **Gaffer `Entity`/`Edge` graphs** while spatial corridor summaries remain strictly aggregated to zero-PII `H3_HEXAGON` cells. |
