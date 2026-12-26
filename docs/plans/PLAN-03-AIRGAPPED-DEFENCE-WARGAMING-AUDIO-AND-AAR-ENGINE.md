# PLAN-03: Sovereign Wired-Only Defence Wargaming Multi-Speaker Audio & After-Action Intelligence Engine

> **OpenSpec Change:** [`../../openspec/changes/plan-03-defence-wargaming-audio-aar-engine/proposal.md`](../../openspec/changes/plan-03-defence-wargaming-audio-aar-engine/proposal.md)  
> **Canonical Specs:** [`wargaming-audio-capture`](../../openspec/specs/wargaming-audio-capture/spec.md) · [`airgap-sovereign-enclave`](../../openspec/specs/airgap-sovereign-enclave/spec.md)  
> **Governing Official Brief:** HMGCC Co-Creation + **jHub** (Cyber & Specialist Operations Command) — *Automated audio capture and transcription for Defence wargaming* (`a176bba9_de078709_1777299087.pdf`, 11 pp, OFFICIAL; synthesised in [`../corpus/01-OFFICIAL-CHALLENGE-BRIEFS.md`](../corpus/01-OFFICIAL-CHALLENGE-BRIEFS.md))  
> **UKRI / STFC TRL Trajectory:** `current_trl = 4` (Day-0 `meaisinfhoghlaim/wargaming_audio/` PoC) → `TRL 6` (12-Week Minimum Floor Met) → **`target_trl = 7`** (Classified Multi-Room Exercise Deployment)

---

## 1. Strategic Objective & Verbatim `a176bba9` Requirement Fit

During high-tempo classified UK Defence wargames (`60` total players across Red, Blue, White, and Green cells, with **`>= 18` simultaneous speakers** across `12-hour` continuous sessions), manual note-takers miss critical command decisions and friction points. HMGCC and jHub require a **100% offline, wired-only** (`0` Bluetooth, `0` Wi-Fi, `0` cloud, COTS GPUs only) system reaching **`TRL 6`** within 12 weeks (`£60,000 ex-VAT`) with **Cyber Essentials at award and Cyber Essentials Plus at kick-off**.

Our standalone repository **already ships a working Day-0 `TRL 4` core module** at `meaisinfhoghlaim/wargaming_audio/` (18-speaker turn segmentation, MoD acronym normalizer, transcription + speaker confidence scoring, deterministic PII redactor, natural-language search, and valid OpenDocument Text `.odt` ZIP/XML exporter). **PLAN-03** scales that module into a turnkey multi-table wired audio appliance for future jHub, Dstl, Defence Academy Shrivenham, and NATO wargaming tenders.

---

## 2. Wired-Only Hardware & Real-Time Streaming Architecture

```mermaid
flowchart LR
    Mics["Discreet Wired Boundary / Gooseneck<br/>Dante / AES67 PoE Ethernet Mic Pods<br/>(24-32 Wired Channels, 0 Bluetooth/RF)"] --> AudioIF["Rackmount Wired Dante-to-USB/PCIe<br/>Multi-Channel Audio Interface<br/>(12-Hour Continuous WAV Ring Buffer)"]
    AudioIF --> ASR["Streaming COTS-GPU ASR & Diarization<br/>(Faster-Whisper Large-v3-Turbo + Pyannote<br/>Per-Channel Beamforming, <1.2s Latency)"]
    ASR --> Norm["meaisinfhoghlaim/wargaming_audio/<br/>MoD JSP/JDP Acronym Normalizer<br/>+ Dual Confidence + UK GDPR PII Redactor"]
    Norm --> Lake["DuckLake 1.0 + LanceDB v2.2<br/>+ CocoIndex 1.4 Live Cell/Role Tagging"]
    Lake --> ODT["Valid OpenDocument Text (.ODT)<br/>Exporter + Raw WAV Retention"]
    Lake --> UI["UKIC ic-ui-kit WargamingAudioView<br/>+ Local Gemma 4 (:8888) NL Query<br/>+ Stroom OFFICIAL Audit Trail"]
```

### Verbatim `a176bba9` Requirement Satisfaction
1. **Zero Wireless / Discreet Table Geometry**: Uses low-profile wired PoE Dante / XLR boundary microphones daisy-chained over shielded Cat6A to a local COTS Ubuntu 24.04 workstation (`2× NVIDIA RTX 4070 Ti SUPER 16 GB` COTS GPUs; Wi-Fi/BLE kernel modules blacklisted and verified by `evaluate_device_security_compliance()`).
2. **Real-Time `>= 18` Simultaneous Speakers (`60` Total Players)**: Hardware channel isolation per cell table + neural speaker-embedding enrolment maps utterances to **Role IDs** (e.g., `BLUE-CDR`, `WHITE-UMPIRE-2`, `J2-INTEL`) rather than personal names, outputting dual `transcription_confidence` and `speaker_attribution_confidence` scores (`[0, 1]`).
3. **MoD Acronym Ontology & PII Anonymisation**: Hydrated from public UK MoD JSP/JDP doctrine glossaries (`dlt_sources/defence/`) to resolve defence acronyms (`C2`, `ISTAR`, `ORBAT`, `CONOPS`, `jHub`, `SHORAD`) while deterministically stripping real-world participant PII (names, phone numbers, service numbers) prior to indexing.
4. **Native `.ODT` (OASIS OpenDocument Text v1.3) + Raw Audio Retention**: Generates schema-valid `.odt` packages (`META-INF/manifest.xml`, `content.xml`, styled role/confidence tables) alongside time-linked raw multi-track `.wav` archives and natural-language RAG queries via `wargaming_audio_agent`.

---

## 3. 12-Week Sprint Plan (`TRL 4 → TRL 6`) & Phase 2 Exercise Scale-Up (`TRL 7`)

| Sprint / Phase | Window | Deliverables | Quantitative Acceptance Gate |
| :--- | :---: | :--- | :--- |
| **Sprint 1 (`W1–W4`)** | Weeks 1–4 | Wired 24-channel Dante/USB capture harness; 12-hour continuous disk ring-buffer soaking; MoD JSP/JDP acronym lexicon (`5,000+` terms) in DuckLake. | Zero dropped frames across continuous **14-hour** 24-channel wired soak test (`TRL 4+`). |
| **Sprint 2 (`W5–W8`)** | Weeks 5–8 | Real-time streaming Whisper-Turbo + speaker role attribution (`60` enrolled voices, `20` concurrent active channels) + calibrated confidence & UK GDPR PII redactor. | `< 1.5 s` end-to-end live caption latency; `WER < 9%` on overlapping military speech (`TRL 5`). |
| **Sprint 3 (`W9–W12`)** | Weeks 9–12 | Live `.odt` report generator, custom cell/phase tagging & natural-language AAR query in `WargamingAudioView.tsx`, Cyber Essentials Plus + NCSC air-gap sign-off. | **Full 60-player / 18-simultaneous-speaker 12-hr exercise simulation pass (`TRL 6`)**. |
| **Phase 2 (`M4–M9`)** | Post-PoC | Multi-room Fibre-Dante synchronization across 4 separated classified exercise syndicates + automated Commander's After-Action Review (AAR) timeline diffing. | Live deployment at UK Defence Academy / jHub wargame exercise (`TRL 7`, `£150,000`). |

---

## 4. Budget (`£60,000 ex-VAT` 12-Week Template) & Dual-Use Commercial Route

- **12-Week PoC Budget (`£60,000 ex-VAT`)**: `£39,000` speech/diarization & air-gap systems engineering, `£9,200` COTS wired multi-channel Dante/XLR boundary microphone kit & 24-channel audio interface, `£5,800` COTS GPU workstation allocation, `£6,000` Cyber Essentials Plus audit, acoustic room trials & overheads.
- **Dual-Use Commercial Markets (`£150k/hall` or `£24k/yr` enterprise subscription)**:
  1. **CNI Crisis & Cyber-Incident War Rooms** (National Grid, financial-sector CBEST red/blue exercises, nuclear emergency drills requiring offline air-gapped `.odt` post-incident transcripts).
  2. **Judicial, Police Major-Incident Gold Command & Boardroom Record-Keeping** where cloud SaaS transcription (`Otter`/`Teams Cloud`) is prohibited by protective security policy.
- **IP Posture**: **ADR-004 Option C `Apache-2.0` / perpetual royalty-free UK Crown licence** on software & public MoD acronym dictionaries; zero cloud speech APIs; zero retention of real participant biometric voiceprints beyond exercise reset.

---

## 5. Direct Mapping to `/Users/cianmacandeisigh/dev/hmgcc` Modules

- **Core Audio, PII & `.ODT` Engine**: `meaisinfhoghlaim/wargaming_audio/` · `baml_src/wargaming_audio.baml`
- **Defence Glossary & Agent Surface**: `dlt_sources/defence/` · `agents/fleet/wargaming_audio_agent.py` · `agents/tools/hmgcc_integrations.py` (Stroom `OFFICIAL` event-logging & NCSC wired-only device audit)
- **UKIC Console & Marimo Atlas**: `web/apps/hmgcc-console/src/views/WargamingAudioView.tsx` · `notebooks/02_hmgcc_multi_challenge_atlas.py` · `bonneagar/stacks/{hmgcc-poc,stroom,unsloth-serve}/`
