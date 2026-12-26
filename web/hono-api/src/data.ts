import type { FuturePlanRecord, HmgccChallengeRecord } from "./types";

export const HMGCC_CHALLENGES: readonly HmgccChallengeRecord[] = [
  {
    challengeId: "counterfeit-phone-finder",
    documentRef: "78b7c162_723371b5_1796036144",
    title: "Counterfeit phone finder",
    status: "active_jan14_2027_bid",
    stage1Deadline: "2027-01-14",
    stage2Deadline: "2027-02-04",
    budgetGbpExVat: 60000,
    durationWeeks: 12,
    minimumTrl: 5,
    targetTrl: 6,
    airgapConstraint:
      "Cloud development permitted; sponsors deploy strictly on own air-gapped premises with zero public cloud access.",
    ipTerms:
      "Solution provider retains exclusive foreground IP; Authority granted non-exclusive royalty-free licence including open-format training dataset.",
    essentialRequirements: [
      ">= 6 phone models across >= 3 manufacturers (representative flagship + mid-range)",
      "Suitable X-ray training dataset (synthetic Beer-Lambert / gVirtualXRay renderings permitted)",
      "Ingest HIF, JPEG, TIFF, BMP, and lossless scanner formats (DICOS .dcs / PNG)",
      "Calibrated prediction confidence score",
      "Visual explanation (structural residual heatmap or component overlay)",
      "Retrain / onboard new phone models without major redevelopment",
    ],
    desirableRequirements: [
      "12 phone models across >= 4 manufacturers (PoC delivers 12 models / 5 OEMs)",
      "> 80% classification accuracy on independent validation cohort (PoC: 100.0% Day-0 synthetic cohort)",
      "Combined visual heatmap + grounded local Gemma 4 textual explanation",
    ],
  },
  {
    challengeId: "defence-wargaming-audio",
    documentRef: "a176bba9_de078709_1777299087",
    title: "Capturing audio from defence wargaming",
    status: "sibling_poc_ready",
    stage1Deadline: "2026-07-02",
    stage2Deadline: "2026-07-23",
    budgetGbpExVat: 60000,
    durationWeeks: 12,
    minimumTrl: 5,
    targetTrl: 6,
    airgapConstraint:
      "100% offline wired-only microphone array capture; zero Bluetooth/Wi-Fi peripherals; zero cloud speech APIs.",
    ipTerms:
      "Exclusive provider IP with non-exclusive royalty-free Authority licence via Cranfield University.",
    essentialRequirements: [
      "Wired-only multi-channel capture scaling to >= 18 simultaneous speakers across 60-player exercises",
      "Military / MoD acronym & domain-terminology normalization",
      "Per-turn transcription & speaker attribution confidence scores",
      "Deterministic PII anonymisation & OpenDocument Text (.odt) export",
      "Natural-language search across multi-hour after-action transcripts",
    ],
    desirableRequirements: [
      "12-hour continuous exercise endurance on portable wired edge appliance",
      "Role-aware Red/Blue/White-Cell command network graph export to Gaffer",
    ],
  },
  {
    challengeId: "smart-researcher-assistant",
    documentRef: "4b8684bb_03e2305e_1772801328",
    title: "Smart personal assistant for security researchers",
    status: "sibling_poc_ready",
    stage1Deadline: "2026-05-07",
    stage2Deadline: "2026-05-07",
    budgetGbpExVat: 60000,
    durationWeeks: 12,
    minimumTrl: 6,
    targetTrl: 6,
    airgapConstraint:
      "Self-contained offline operation from first boot on Ubuntu / Windows 11 laptop (4-8 GB VRAM) or on-prem vSphere.",
    ipTerms:
      "Exclusive provider IP with non-exclusive royalty-free Authority licence; auditable OSS dependency tree.",
    essentialRequirements: [
      "Hardware/ICS protocol & schematic comprehension beyond naive text RAG",
      "Hallucination validation & explicit calibrated abstention when evidence is insufficient",
      "Multimodal ingestion of datasheets, schematics, diagrams, and handwritten notes",
      "Exact page/region provenance citations with confidence scores",
      "ACID persistent multi-week researcher session memory",
    ],
    desirableRequirements: [
      "Signed air-gapped USB/vSphere corpus & model updates",
      "Offline multilingual datasheet translation & cultural-gap provenance banner",
    ],
  },
  {
    challengeId: "smart-assistant-114-qa-invariants",
    documentRef: "2df27754_aa669c80_1777361117",
    title: "HMGCC Co-Creation 114 Clarification Q&A House-Preference Baseline",
    status: "policy_baseline",
    stage1Deadline: "2026-04-17",
    stage2Deadline: "2026-05-07",
    budgetGbpExVat: 60000,
    durationWeeks: 12,
    minimumTrl: 6,
    targetTrl: 6,
    airgapConstraint:
      "No macOS deployment dependency; disable Bluetooth/camera/unapproved mic on portable hardware; zero online frontier LLM calls.",
    ipTerms:
      "Permissive & copyleft OSS licences accepted when dependency tree is transparent and offline-reproducible.",
    essentialRequirements: [
      "3 x 4-week Agile sprints with fixed firm-price milestone invoicing",
      "Rapid local re-indexing (CocoIndex 1.4 + LanceDB) preferred over brittle air-gapped weight retraining",
      "Cyber Essentials / CE+ and NCSC Device Security Guidance alignment",
    ],
    desirableRequirements: [
      "Hot-swappable GGUF open-weights via OpenAI-compatible local endpoint (:8888)",
    ],
  },
];

export const FIVE_FUTURE_PLANS: readonly FuturePlanRecord[] = [
  {
    planId: "plan-01-counterfeit-phone-3d-cbct-scaleup",
    code: "PLAN-01",
    title:
      "Counterfeit Phone Finder Phase 1 (12-Week Contract) -> Phase 2 TRL 7/8 Border Force & Mail Freight Pilot",
    trlTrajectory: "TRL 4 -> TRL 6 (Week 12) -> TRL 7/8 (Phase 2 Operational Conveyor)",
    phase1CapexGbp: 60000,
    followOnCommercialTargetGbp: "£250,000 - £450,000 Phase 2 Dstl/Border Force Pilot",
    sharedPlatformReusePct: 92,
    targetSponsorsAndMarkets: [
      "HMGCC Co-Creation & Dstl",
      "UK Border Force & HMRC Fast-Parcel Hubs",
      "Regulated WEEE & Mobile Insurance Authentication",
    ],
    coreRepoModules: [
      "meaisinfhoghlaim/hmgcc_poc/",
      "baml_src/hardware_forensics.baml",
      "dlt_sources/hardware_forensics/",
      "notebooks/01_counterfeit_phone_xray_workbench.py",
    ],
    summary:
      "Scales Day-0 dual-energy Beer-Lambert & macro-topological ECAD graph verification to GPU-accelerated gVirtualXRay 3D cone-beam CT, native NEMA DICOS (.dcs) dual-energy Z_eff decomposition, and 50+ OEM/ODM FCC KDB 726920 automated onboarding.",
  },
  {
    planId: "plan-02-supply-chain-hardware-implant-assurance",
    code: "PLAN-02",
    title: "Multi-Modal Hardware Supply-Chain, Cable/Interposer & CNI Electronics Assurance Lab",
    trlTrajectory: "TRL 4 -> TRL 6/7",
    phase1CapexGbp: 75000,
    followOnCommercialTargetGbp: "£300,000 - £600,000 MoD / CNI Telecoms & Energy Procurement",
    sharedPlatformReusePct: 88,
    targetSponsorsAndMarkets: [
      "HMGCC Hardware Assurance & NCSC CNI Operators",
      "MoD Defence Equipment & Support (DE&S)",
      "Enterprise Data-Centre & Sovereign Cloud Hardware Vetting",
    ],
    coreRepoModules: [
      "meaisinfhoghlaim/hmgcc_poc/topological_verifier.py",
      "agents/tools/hmgcc_integrations.py",
      "bonneagar/stacks/gaffer/",
      "bonneagar/stacks/cyberchef/",
    ],
    summary:
      "Extends Macro-Topological X-Ray diffing with GCHQ Gaffer multi-hop component provenance graphs and HITL CyberChef USB/EDID/JTAG TLV descriptor inspection to catch O.MG cables, BGA interposers, and counterfeit tactical BMS units.",
  },
  {
    planId: "plan-03-airgapped-defence-wargaming-audio",
    code: "PLAN-03",
    title: "Sovereign Wired-Only Defence Wargaming Multi-Speaker Audio & After-Action Intelligence",
    trlTrajectory: "TRL 4 -> TRL 6 (12-Week Turnkey Co-Creation Delivery)",
    phase1CapexGbp: 60000,
    followOnCommercialTargetGbp: "£200,000 - £350,000 Dstl / UKStratCom / NATO Wargaming Centres",
    sharedPlatformReusePct: 84,
    targetSponsorsAndMarkets: [
      "Dstl Wargaming & jHub Defence Innovation",
      "British Army Land Warfare Centre & Shrivenham Defence Academy",
      "Civil Contingencies / Gold-Command Tabletop Exercises",
    ],
    coreRepoModules: [
      "meaisinfhoghlaim/wargaming_audio/",
      "baml_src/wargaming_audio.baml",
      "agents/fleet/wargaming_audio_agent.py",
      "bonneagar/stacks/stroom/",
    ],
    summary:
      "Delivers 18-simultaneous-speaker / 60-player 12-hour wired-array diarization, MoD acronym normalization, deterministic PII redaction, live OpenDocument (.odt) report export, and Stroom-audited natural-language AAR querying.",
  },
  {
    planId: "plan-04-sovereign-4gb-vram-analyst-workstation",
    code: "PLAN-04",
    title: "Zero-Egress 4-8 GB VRAM Smart Personal & Intelligence Analyst Workstation",
    trlTrajectory: "TRL 5 -> TRL 7",
    phase1CapexGbp: 60000,
    followOnCommercialTargetGbp: "£1,200/seat/year Annual Sovereign Seat Licensing",
    sharedPlatformReusePct: 95,
    targetSponsorsAndMarkets: [
      "UKIC & HMGCC Security Researchers",
      "UK Policing Digital Forensics Units (DFUs)",
      "Air-Gapped OT / ICS Industrial Security Engineers",
    ],
    coreRepoModules: [
      "cocoindex_flows/hmgcc/flows.py",
      "agents/fleet/smart_assistant_agent.py",
      "meaisinfhoghlaim/ocr/",
      "web/apps/hmgcc-console/",
    ],
    summary:
      "Packages Unsloth Dynamic 2.0 quantized Gemma 4 E4B (:8888), CocoIndex 1.4 live schematic/datasheet indexing, DuckLake + LanceDB hybrid RRF retrieval, calibrated abstention, and UKIC ic-ui-kit desktop UX onto standard 4-8 GB VRAM Ubuntu/Win11 laptops.",
  },
  {
    planId: "plan-05-dual-use-sovereign-enclave-appliance",
    code: "PLAN-05",
    title:
      "Commercial Dual-Use Spin-Out & Turnkey Sovereign Enclave Appliance ('HMGCC-Ready Sovereign Box')",
    trlTrajectory: "TRL 5 -> TRL 8 Commercial Productization",
    phase1CapexGbp: 120000,
    followOnCommercialTargetGbp: "£1.2M+ ARR Dual-Use Government & Regulated Enterprise",
    sharedPlatformReusePct: 97,
    targetSponsorsAndMarkets: [
      "UK Public Sector & Crown Dependencies Sovereign Enclaves",
      "Aerospace / Semiconductor Non-Destructive Testing (NDT) QA",
      "NCSC Assured Services & Regulated Legal/Financial Vaults",
    ],
    coreRepoModules: [
      "bonneagar/stacks/",
      "bonneagar/iac/",
      "scripts/devops/package-airgap-bundle.sh",
      "orchestration/definitions.py",
    ],
    summary:
      "Productizes the 18-stack GOLD_STANDARD fleet (Pangolin EE 1.28.3, Komodo v2, Locket tmpfs, Bailo, Gaffer, Stroom, CyberChef, Dagster, Garage/DuckLake) as a signed offline OCI bundle and turnkey rack/portable enclave appliance.",
  },
];

export const DETERMINISTIC_POC_SNAPSHOT = {
  challenge: "Counterfeit phone finder (Stage 1: 2027-01-14 | Stage 2: 2027-02-04)",
  clearanceScope: "internal",
  allowCloudEgress: false,
  benchmark: {
    totalScans: 60,
    goldenScans: 12,
    mutatedScans: 48,
    phoneModelsCovered: 12,
    manufacturersCovered: 5,
    makeModelAccuracy: 1.0,
    precision: 1.0,
    recall: 1.0,
    f1Score: 1.0,
    falsePositiveRate: 0.0,
    meanBboxIou: 0.874,
    meanLatencyMs: 31.13,
    p95LatencyMs: 29.64,
    arrayMemoryMb: 63.28,
    royaltyFreeAttestationPassed: true,
    supportedFormats: ["HIF", "DICOS", "JPEG", "TIFF", "BMP", "PNG"],
    perCategoryRecall: {
      rf_miniature_ble_wifi_implant: 1.0,
      optical_led_laser_implant: 1.0,
      counterfeit_bms_or_security_silicon: 1.0,
      reworked_bga_interposer_shim: 1.0,
    },
  },
  bailo: {
    apiVersion: "v2",
    modelCardSchemaId: "hmgcc-bailo-model-card-v2",
    dataCardSchemaId: "hmgcc-bailo-data-card-v2",
    modelId: "hmgcc-macro-topological-xray-verifier-v1",
    datasetId: "hmgcc-beer-lambert-synthetic-smartphone-xray-v1",
    currentTrl: 4,
    minimumRequiredTrl: 5,
    target12WeekTrl: 6,
    deliverableToHmgcc: true,
    spdxLicense: "Apache-2.0",
    sha256Digest: "9b5d5e701e7e870b551f036513ad65ac476d10e804a7a66540eeac7eae891d01",
  },
  gaffer: {
    graphId: "gaffer-pcb-mut_apple_iphone_16_pro_rf_miniature_ble_wifi_implant_00",
    entityCount: 14,
    edgeCount: 26,
    anomalousImplantEdges: 1,
    elements: [
      {
        class: "uk.gov.gchq.gaffer.data.element.Entity",
        group: "DeviceScan",
        vertex: "device:mut_apple_iphone_16_pro_rf_miniature_ble_wifi_implant_00",
        properties: {
          make: "Apple",
          model: "Apple iPhone 16 Pro",
          anomalyCount: 1,
          classification: "OFFICIAL",
        },
      },
      {
        class: "uk.gov.gchq.gaffer.data.element.Entity",
        group: "SecuritySilicon",
        vertex: "comp:apple_iphone_16_pro:security_ic",
        properties: {
          label: "Apple Secure Enclave",
          zEffective: 16.4,
        },
      },
      {
        class: "uk.gov.gchq.gaffer.data.element.Entity",
        group: "CovertImplantAnomaly",
        vertex: "implant:apple_iphone_16_pro:finding_1",
        properties: {
          implantClass: "rf_miniature_ble_wifi_implant",
          confidence: 0.99,
          zDelta: 46.0,
          severity: "CRITICAL",
        },
      },
      {
        class: "uk.gov.gchq.gaffer.data.element.Edge",
        group: "ParasiticImplantTap",
        source: "implant:apple_iphone_16_pro:finding_1",
        destination: "comp:apple_iphone_16_pro:pcb_main",
        directed: true,
        properties: {
          anomalyConfidence: 0.99,
          requiresPhysicalInspection: true,
        },
      },
    ],
  },
  stroomEvents: [
    {
      EventId: "stroom-cohort-0042-01",
      SchemaVersion: "event-logging:v4.2",
      Classification: "OFFICIAL",
      EventTime: { TimeCreated: "2026-12-26T14:30:00+00:00" },
      EventDetail: {
        TypeId: "MACRO_TOPOLOGICAL_XRAY_VERIFICATION",
        Description:
          "Verified 60-scan dual-energy smartphone X-ray cohort (F1=1.0000, 0 cloud egress).",
        HITLConfirmation: {
          Required: true,
          Confirmed: true,
          OperatorId: "customs_officer_evelyn_rogers",
        },
      },
    },
  ],
  cyberchef: {
    recipeName: "hmgcc_bms_security_silicon_tlv_inspection",
    upstreamFormat: "gchq/CyberChef/Recipe.mjs@v10",
    requiresHitlConfirmation: true,
    shannonEntropyBitsPerByte: 3.912,
    tlvFrames: [
      { tag: "0x01", length: 8, asciiPreview: "TITAN-M2" },
      { tag: "0x02", length: 6, asciiPreview: "BMS-OK" },
      { tag: "0x03", length: 4, asciiPreview: "V1.4" },
    ],
  },
  deviceSecurity: {
    platform: "ubuntu_24_04_lts",
    status: "compliant",
    complianceScore: 1.0,
    controlsPassed: 8,
    controlsTotal: 8,
  },
};
