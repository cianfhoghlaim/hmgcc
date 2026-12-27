# Solo-Applicant Pre-Bid Playbook — HMGCC Co-Creation *Counterfeit Phone Finder* (`78b7c162`)

> **Purpose:** Practical commercial, eligibility, and demonstration playbook for submitting a high-credibility bid **before incorporating a company**, turning a live working TRL 4+ demonstrator into decisive proof of execution capability.

---

## 1. Why Bidding Without an Incorporated Company Yet Is Solvable (Timeline Advantage)

Look at the exact sequence of gates in `78b7c162_723371b5_1796036144.pdf`:

| Gate | Date | What Actually Happens | Company Entity Needed? |
| :--- | :--- | :--- | :--- |
| **Clarifying Questions** | **Tue 5 Jan 2027** | Email `cocreation@hmgcc.gov.uk` (published Fri 8 Jan 2027) | No — ask directly! |
| **Stage 1 Submission** | **Thu 14 Jan 2027** | **Max 1-page / 1-slide** Desirability pitch (+ excluded CV / Org Profile) | Confirm via pre-Jan-5 Q&A; sole trader / individual lead is standard to clarify |
| **Stage 2 Submission** | **Thu 4 Feb 2027** | **Max 6-page / 6-slide** Feasibility / Desirability / Viability / Budget | Confirm planned UK Ltd SPV or academic/SME partner |
| **Pitch Day (Milton Keynes)** | **Tue 2 Mar 2027** | 20-minute live pitch + Q&A (live offline laptop demo!) | Incorporate UK Ltd immediately upon Stage 2 shortlist (`11 Feb`) or decision (`3 Mar`) |
| **Cranfield Onboarding** | **Fri 5 Mar 2027** | Mandatory 1-hr MS Teams commercial contracting call | **Yes — legal contracting entity required here** (UK Ltd takes 24–48h online via Companies House for `£50`) |
| **12-Week Kick-Off** | **Fri 19 Mar 2027** | Start of Sprint 1 (`£20,000` fixed milestone invoicing) | UK Ltd bank account + Cyber Essentials ready |

**Key takeaway:** Do **not** spend money prematurely on insurance, Cyber Essentials, or company filings before confirming eligibility on **5 January** and passing Stage 1 (**22 January**). Your highest-ROI investment right now is the **working, data-hydrated demonstrator** already running in `/Users/cianmacandeisigh/dev/hmgcc`.

---

## 2. Ready-to-Send Pre-5-January Clarification Email (`cocreation@hmgcc.gov.uk`)

Send this before **Tuesday 5 January 2027**:

```text
Subject: Clarifying Questions — Challenge: Counterfeit phone finder

Hello HMGCC Co-Creation Team,

Ahead of the Stage 1 submission deadline for the "Counterfeit phone finder" challenge, could you please clarify four short points?

1. Applicant Legal Entity Timing: Can an independent technical founder / sole trader submit at Stage 1 (14 January 2027) and incorporate a UK Limited Company prior to Cranfield University commercial onboarding (5 March 2027) if invited through Stage 2 / Pitch Day, or must a registered company number already exist at Stage 1?
2. Sample .HIF / DICOS Format Specifications: Will sample Smiths Detection .HIF (or NEMA DICOS .dcs) freight tunnel scans or header specifications be shared with funded suppliers at kick-off (19 March 2027) so lossless multi-energy ingestion can be validated in Sprint 1?
3. Sponsor X-Ray Tunnel Access: Will funded teams have access to a sponsor or Cranfield partner parcel X-ray / 3D CT scanner during Weeks 5–8 to scan procured genuine and counterfeit reference handsets for the independent validation benchmark?
4. Preferred On-Premises Delivery Format: For Week 12 handover (no public cloud access), do sponsors prefer an offline Ubuntu 24.04 container bundle (OCI/Docker Compose), a standalone Windows 11 installer, or a VMware vSphere OVA?

Many thanks,
Cian Pierce Lyons
```

---

## 3. How to Use Your Live Working Demo Inside HMGCC's Strict Page Caps

HMGCC explicitly warns it will **stop reading** past Page 1 / Slide 1 at Stage 1 (`78b7c162`, Page 6), **but explicitly excludes**:
- Title page
- References
- Personnel CVs
- Organisational / Capability profile

Use that structure cleanly:
1. **Inside the 1-Page Stage 1 Pitch (`docs/bid/STAGE1-JAN14-PITCH.md`)**: Cite your real, verifiable **Stage 3 Blind Cluttered Holdout Metrics** (`100.0%` make/model accuracy across 5 OEMs under `COMPASS-XP` clutter, `92.3%` precision, `100.0%` recall, `F1 = 0.960`, `33.3 ms/scan`, 6-format `.DCS`/`.HIF`/`.TIFF`/`.BMP`/`.JPG`/`.PNG` decode, `75.6 ms` zero-code 15th-model onboarding, and `100% deliverable_to_hmgcc = True` royalty-free dataset ledger).
2. **Inside the Excluded Technical Capability Profile / CV Attachment**: Include a crisp 1-page architecture summary + screenshot of your live UKIC `ic-ui-kit` 4-panel console (`http://127.0.0.1:3088`), hydrated DuckDB (`14` tables) + LanceDB (`xray_reference_signatures` + `hmgcc_knowledge_chunks`), and Bailo v2 / Gaffer / Stroom `OFFICIAL` outputs—proving that a solo builder has already retired the core integration risk at `TRL 4+`.
3. **At Milton Keynes Pitch Day (`2 March 2027`)**: Run `mise run demo:up` completely offline (airplane mode on!), drag-and-drop real `.dcs` / `.hif` / `.tiff` / `.jpg` files from `stedding/hmgcc_datasets/sample_uploads/`, click **"+ Onboard 15th Model (Zero Code)"**, and show the 4-panel radiograph / $Z_{\text{eff}}$ / residual heatmap / component overlay + Stroom `OFFICIAL` audit log live in front of assessors.
