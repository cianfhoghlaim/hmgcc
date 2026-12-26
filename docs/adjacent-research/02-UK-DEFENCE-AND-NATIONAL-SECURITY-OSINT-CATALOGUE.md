# 02 — UK Defence, Intelligence & National-Security OSINT Catalogue & Allowlist Governance

> **Refactored Lineage:** Synthesised from `sruth/cianchosaint/docs/source-catalogue/{README,01,05,07,08,10,12..17}.md`, `sruth/cianchosaint/docs/source-policy/README.md`, and `sruth/cianchosaint/dlt_sources/cianchosaint/common/osint_allowlist.yaml`.
>
> **Standalone Repository Mapping:** `dlt_sources/common/osint_allowlist.yaml`, `dlt_sources/{hmgcc,hardware_forensics,defence,cyber_oversight}/`, `scripts/cli/lint_license.py`, and `packages/codeolas/catalog/hmgcc_cocreation.yaml`.

---

## 1. Governance Principle: The Legally Binding British-Isles OSINT Ceiling

Every automated or offline-cached external source in `/Users/cianmacandeisigh/dev/hmgcc` is governed by two load-bearing rules inherited from `cianchosaint` and sharpened for HMGCC Co-Creation:

1. **Public-Facing Official OSINT Ceiling (`dlt_sources/common/osint_allowlist.yaml`):**
   - Automated `dlt_sources/` pipelines ingest **only** explicitly allowlisted public-facing URLs belonging to UK and British-Isles public-sector, defence, academic-collaborator (e.g., Cranfield University), regulatory, and open-source governance bodies (plus explicitly audited upstream open-source repositories such as `github.com/gchq/*`, `github.com/mi6/*`, `github.com/ukncsc/*`).
   - `scripts/cli/lint_license.py` AST/regex-audits every Python file across `dlt_sources/` and `agents/` in CI (`mise run lint:license`), exiting non-zero if any unallowlisted URL is introduced.
   - **Strictly Excluded:** Classified material on public networks, personal data / PII scraping, grey-market leaked schematic dump sites, and foreign intelligence agency feeds.
2. **Offline-First Air-Gap Determinism (`USE_LOCAL_SCRAPES=true`):**
   - Every DLT source supports `USE_LOCAL_SCRAPES=true` (and local `dlt+ Cache` staging) so that inside `ClearanceScope.INTERNAL` / `RESTRICTED` (`compose.airgap.yaml`), pipelines execute 100% deterministically against pre-verified local snapshots without touching the public internet.

---

## 2. Refactored UK National-Security, Defence & Customs OSINT Source Catalogue

### 2.1 Cohort A — UK Intelligence, Co-Creation & Cyber Innovation Bodies

| Body | Canonical Public URL | Standalone DLT / Tool Surface | Coverage & Cadence | OSINT Ceiling & Caveats |
|:--|:--|:--|:--|:--|
| **HMGCC & HMGCC Co-Creation** | `https://www.hmgcc.gov.uk/` · `https://www.hmgcc.gov.uk/co-creation/` · GOV.UK HMGCC Atom feed | `dlt_sources/hmgcc/{rolling_window,cocreation_catalog}.py` · `packages/codeolas/catalog/hmgcc_cocreation.yaml` | 12-week rolling window of public announcements, Co-Creation challenge briefs (`78b7c162`, `4b8684bb`, `2df27754`, `a176bba9`), Q&A logs, news | Public-facing publications & challenge briefs only; raw `OFFICIAL` PDFs in `stedding/hmgcc` stay local/private (`private: true`). |
| **GCHQ (Government Communications Headquarters)** | `https://www.gchq.gov.uk/` · `https://github.com/gchq/{Bailo,Gaffer,stroom,CyberChef}` | `dlt_sources/cyber_oversight/` · `agents/tools/hmgcc_integrations.py` · `bonneagar/stacks/{bailo,gaffer,stroom,cyberchef}/` | Public technical papers, AI/crypto assurance guidance, and Crown Copyright Apache-2.0 OSS releases | Public releases & OSS repos only. |
| **NCSC (National Cyber Security Centre)** | `https://www.ncsc.gov.uk/` · `https://github.com/ukncsc/Device-Security-Guidance-Configuration-Packs` | `dlt_sources/cyber_oversight/` · `evaluate_device_security_compliance()` | NCSC 2025 platform hardening packs (Windows MDM/AppLocker, Ubuntu/Linux, Android, ChromeOS, iOS), Trusted Research & Secure Innovation advisories | Public advisories & Apache-2.0 MDM packs only. |
| **MI5 (Security Service) & NPSA** | `https://www.mi5.gov.uk/` · `https://www.npsa.gov.uk/` | `dlt_sources/cyber_oversight/` | Director-General speeches, threat-level notices, NPSA Trusted Research, Secure Innovation Action Plan & supply-chain protective security guidance | Public corporate/protective-security guidance only. |
| **MI6 (Secret Intelligence Service / SIS)** | `https://www.sis.gov.uk/` · `https://design.sis.gov.uk/` · `https://github.com/mi6/ic-ui-kit` | `web/packages/ic-ui-theme/` · `notebooks/00..02.py` | UK Intelligence Community Design System (`ic-ui-kit` MIT + `ic-design-system` OGL v3.0) co-created with GCHQ, MI5, and HMGCC | Public design system & corporate releases only. |

### 2.2 Cohort B — UK Defence, Science & Commercial Contracting Collaborators

| Body | Canonical Public URL | Standalone DLT / Agent Surface | Coverage & Cadence | Relevance to HMGCC Co-Creation |
|:--|:--|:--|:--|:--|
| **Ministry of Defence (MoD) Corporate & Armed Forces (`RAF`, `Royal Navy`, `British Army`)** | `https://www.gov.uk/government/organisations/ministry-of-defence` · `raf.mod.uk` · `royalnavy.mod.uk` · `army.mod.uk` | `dlt_sources/defence/` · `agents/fleet/osint_defence_agent.py` | Daily press releases, procurement notices, equipment plans, **JSP** (Joint Service Publications) & **JDP** (Joint Doctrine Publications) collections | Sponsor ecosystem for Defence wargaming (`a176bba9`, British Army *Camberley Kriegsspiel*) and CNI hardware assurance (`PLAN-02`). |
| **Dstl (Defence Science and Technology Laboratory)** | `https://www.gov.uk/government/organisations/defence-science-and-technology-laboratory` | `dlt_sources/defence/` · `dlt_sources/hmgcc/cocreation_catalog.py` | Co-founder of **HMGCC Co-Creation** alongside HMGCC; S&T programmes, AI/sensing publications | Co-sponsor of all HMGCC Co-Creation challenges (`Co-Creation@dstl.gov.uk`). |
| **jHub / UK Defence Cyber & Specialist Operations Command** | `https://www.gov.uk/government/groups/jhub-defence-innovation` · `cyberandspecialistoperationscommand.blog.gov.uk` | `dlt_sources/defence/` · `meaisinfhoghlaim/wargaming_audio/` | Defence innovation pilots, wargaming modernisation doctrine (*8 facts to level up your knowledge on wargames*) | Direct co-sponsor of Challenge `a176bba9` (*Automated audio capture and transcription for Defence wargaming*, `PLAN-03`). |
| **Defence Intelligence (DI)** | `https://www.gov.uk/government/organisations/defence-intelligence` | `dlt_sources/defence/` | Public threat assessments and corporate publications | Dual-use defence intelligence context. |
| **Cranfield University** | `https://www.cranfield.ac.uk/` | `dlt_sources/defence/` · `docs/bid/IP-LICENSING-AND-TRL-EVIDENCE.md` | Commercial collaborator contracting & disbursing funds for successful HMGCC Co-Creation awards | Counterparty on fixed firm-price £60,000 12-week Co-Creation contracts. |
| **UKRI / STFC** | `https://www.ukri.org/councils/stfc/.../eligibility-of-technology-readiness-levels-trl/` | `dlt_sources/hmgcc/cocreation_catalog.py` · `scripts/cli/trl_assess.py` | Canonical 9-level Technology Readiness Level (TRL 1–9) definitions | Referenced verbatim across all HMGCC Co-Creation challenge forms. |

### 2.3 Cohort C — Statutory Oversight, Customs/Border Enforcement & Supply-Chain Registries

| Body | Canonical Public URL | Standalone DLT / Agent Surface | Coverage & Cadence | Relevance to HMGCC Co-Creation |
|:--|:--|:--|:--|:--|
| **ISC, IPCO & IPT** (Intelligence & Security Committee, Investigatory Powers Commissioner's Office, Investigatory Powers Tribunal) | `https://isc.independent.gov.uk/` · `https://www.ipco.org.uk/` · `https://www.investigatorypowerstribunal.org.uk/` | `dlt_sources/cyber_oversight/` · `agents/fleet/oss_compliance_agent.py` | Annual parliamentary oversight reports, inspection reports, and tribunal rulings | Governs lawful investigative & technical-surveillance boundaries (`ClearanceScope` + HITL auditability). |
| **Home Office, UK Border Force, HMRC & NCA** | `https://www.gov.uk/government/organisations/home-office` · `hm-revenue-customs` · `nationalcrimeagency.gov.uk` | `dlt_sources/defence/` · `dlt_sources/geospatial_forensics/` | Freight seizure statistics, intellectual-property/counterfeit border interdiction reports, organised-crime threat assessments | Primary operational end-user community ("Evelyn Rogers" customs officer persona in `78b7c162` & `PLAN-01` Phase 2 pilot). |
| **NAO, ICO & Companies House** | `https://www.nao.org.uk/` · `https://ico.org.uk/` · `https://find-and-update.company-information.service.gov.uk/` | `dlt_sources/cyber_oversight/` | Value-for-money defence/border audits (NAO), DPA 2018 Part 3 law-enforcement guidance (ICO), corporate/PSC supply-chain filings | Supports `NS&I Act` supply-chain due diligence and GDPR/DPA 2018 compliance. |
| **Permissive Hardware & Metrology Standards** | Zenodo (`2654887` `COMPASS-XP`, `23320488` Li-Ion EDDT), Fairphone schematics, Apple Accessory Guidelines, US FCC OET (`KDB 726920` post-180d) | `dlt_sources/hardware_forensics/hmgcc_counterfeit_phone_ontology.py` | Royalty-free CC-BY-4.0 / public-specification mechanical & radiographic ground truth | Feeds `deliverable_to_hmgcc=True` training dataset synthesis (`gVirtualXRay` BSD-3). |

---

## 3. Unified Per-Source Policy Contract (`SourcePolicy`)

Following `cianchosaint`'s `source-policy` architecture (`configuration-surface.md` Layer 1), every ingested source is governed by an explicit, analyst-inspectable policy record rather than scattered hardcoded flags:

| Policy Field | Purpose in `/Users/cianmacandeisigh/dev/hmgcc` |
|:--|:--|
| `source_id` & `jurisdiction` | Stable identifier (e.g., `hmgcc_cocreation_catalog`, `compass_xp_zenodo`, `ncsc_device_security_2025`) + British-Isles jurisdiction tag (`uk`, `ni`, `ie`, `all_british_isles`). |
| `source_url_allowlist_entry` | Must match an approved entry in `dlt_sources/common/osint_allowlist.yaml` verified by `scripts/cli/lint_license.py`. |
| `deliverable_to_hmgcc` & `spdx_license` | Hard IP firewall distinguishing royalty-free handover assets (`True`: `BSD-3-Clause`, `CC-BY-4.0`, `Apache-2.0`, `MIT`, `OGL-UK-3.0`) from benchmark-only academic references (`False`: `CC-BY-NC-4.0`). |
| `osint_ceiling` & `gaps` | Explicitly documents what is **in-scope** (public publications, permissive specs) and what is **intentionally excluded** (classified feeds, PII, sub-mm IC die reverse engineering). |
| `baml_function` & `clearance_scope` | Binds the typed BAML contract (`baml_src/*.baml`) and whether processing runs in Zone A (`PUBLIC`) or Zone B air-gapped (`INTERNAL` / `RESTRICTED` on local Gemma 4 `:8888`). |
