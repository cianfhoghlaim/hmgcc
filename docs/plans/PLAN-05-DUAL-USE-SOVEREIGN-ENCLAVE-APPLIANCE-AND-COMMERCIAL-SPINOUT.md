# PLAN-05: Commercial Dual-Use Spin-Out & Turnkey Sovereign Enclave Appliance ("HMGCC-Ready Sovereign Box")

> **OpenSpec Change:** [`../../openspec/changes/plan-05-dual-use-sovereign-appliance/proposal.md`](../../openspec/changes/plan-05-dual-use-sovereign-appliance/proposal.md)  
> **Canonical Specs:** [`airgap-sovereign-enclave`](../../openspec/specs/airgap-sovereign-enclave/spec.md) · [`hmgcc-oss-governance`](../../openspec/specs/hmgcc-oss-governance/spec.md) · [`five-stage-lakehouse-pipeline`](../../openspec/specs/five-stage-lakehouse-pipeline/spec.md)  
> **Target Markets:** UK Crown (`G-Cloud` / DASA / Border Force / MoD / Policing) + Commercial Express Air-Freight (`3PL`), Circular-Economy Smartphone Authentication, InsurTech & CNI Procurement  
> **UKRI / STFC TRL Trajectory:** `current_trl = 5` (18 Validated `GOLD_STANDARD` Bonneagar Stacks) → `TRL 7` (Q4 2027 Customer Pilot Appliance) → **`target_trl = 9`** (Accredited Multi-Sector Mission Operations)

---

## 1. Strategic Objective — Answering HMGCC FAQ #2 ("Modest Market → Dual-Use Exploitation")

In `78b7c162` FAQ #2 (Page 9), HMGCC Co-Creation explicitly advises suppliers:
> *"National security users include a wide range of different UK government departments which varies from challenge to challenge. This is a modest market and so we would encourage solution providers to consider dual use and commercial exploitation."*

**PLAN-05** productizes the complete 18-stack infrastructure and compliance substrate built in `/Users/cianmacandeisigh/dev/hmgcc/bonneagar/` into a repeatable, high-margin commercial product: the **"HMGCC-Ready Sovereign Box"** — a pre-hardened, zero-egress AI & multimodal inspection appliance available in two form factors (**Disconnected Wired Air-Gap Rack/Workstation** and **Two-Host Pangolin EE + Komodo v2 Sovereign Private Enclave**) onto which `PLAN-01` (Parcel X-Ray), `PLAN-02` (CNI PCB Lab), `PLAN-03` (Wired Wargaming Audio), and `PLAN-04` (4GB Researcher Workstation) load as modular signed software packs.

---

## 2. Two-Topology Product Architecture (`18 GOLD_STANDARD Stacks`)

```mermaid
flowchart TD
    subgraph Control["Self-Hosted GitOps, Zero-Trust & Secret Plane (Zero Vendor SaaS)"]
        Pulumi["Self-Hosted 4-Tier Pulumi IaC<br/>(file:// -> Garage S3 -> rclone -> PG)"]
        Komodo["Komodo v2 Declarative Procedure Engine<br/>(bonneagar/komodo/stacks.toml)"]
        Pangolin["Pangolin EE 1.28.3 WireGuard Zero-Trust<br/>(Private Resources + RBAC + SIEM Stream)"]
        Locket["Infisical + Locket tmpfs Sidecar<br/>(0400 In-Memory Secrets, Non-Root 65532)"]
        Pulumi --> Komodo
        Pangolin --> Komodo
        Locket --> Komodo
    end

    subgraph DataAI["Embedded Lakehouse, Orchestration & Local AI Plane"]
        Lake["lakehouse Stack: Garage S3 + Postgres 16<br/>+ Lakekeeper Iceberg + DuckLake + LanceDB v2.2"]
        Dag["hmgcc-dagster Stack: 5-Stage Pipeline<br/>+ @asset_check TRL / IP / Air-Gap Gates"]
        LLM["unsloth-serve (:8888 Gemma 4 Apache-2.0)<br/>+ docling-serve + litellm + langfuse"]
    end

    subgraph UKICOSS["Pre-Integrated UKIC & GCHQ Compliance Plane"]
        Console["hmgcc-web: UKIC ic-ui-kit Console<br/>+ Hono AG-UI 1.0 SSE + Marimo Suite"]
        Gov["bailo (v2 Cards) · gaffer (v2.3.2 Graph)<br/>stroom (OFFICIAL SIEM) · cyberchef (HITL)"]
    end

    subgraph AirGap["Disconnected Wired Delivery Artifact"]
        Bundle["scripts/devops/package-airgap-bundle.sh<br/>Signed OCI Tarballs + GGUF + LanceDB<br/>+ compose.airgap.yaml (internal: true)"]
    end

    Control --> DataAI --> UKICOSS
    UKICOSS ==> Bundle
```

### Commercial Differentiators Over Generic Enterprise AI Platforms
1. **Zero Cloud Control-Plane Dependency**: Unlike cloud-tethered "hybrid" AI boxes, our Pulumi 4-tier state (`scripts/devops/pulumi-backend.sh`), Komodo v2 orchestrator, Pangolin WireGuard access layer, and Locket `tmpfs` secret injectors operate with **zero external vendor telemetry**, passing `stack-doctor.sh`, `hmgcc-stack-lint.ts`, and `preflight-blueprint.py` with `0` warnings.
2. **Pre-Wired UK Government Governance Out of the Box**: Ships with GCHQ **Bailo**, **Gaffer**, **Stroom**, **CyberChef**, NCSC **Device Security Guidance** auditing, and MI6/UKIC **`ic-ui-kit`** pre-integrated — slashing 6–9 months of public-sector authority-to-operate (ATO) integration cost.
3. **One-Command Signed Air-Gap Media Generation**: `scripts/devops/package-airgap-bundle.sh` produces SHA-256-attested offline installation media enforcing Docker `internal: true` networking, non-root `65532:65532` containers, `cap_drop: [ALL]`, and `no-new-privileges:true`.

---

## 3. Commercialization Roadmap & TRL 5 → TRL 9 Milestones (`2027–2028`)

| Quarter | Milestone | Concrete Deliverables | Target TRL & Commercial Gate |
| :--- | :--- | :--- | :--- |
| **Q2 2027** | **Appliance v0.9 & CE+ Certification** | Complete Phase 1 `PLAN-01` handover via Cranfield University; obtain company-wide **Cyber Essentials Plus**; validate 18-stack offline installer on 3 COTS GPU server SKUs. | `TRL 6` — Reference UK Crown contract completed. |
| **Q3 2027** | **First Paid Dual-Use Pilot Lanes** | Deploy 2 commercial trial appliances: (a) UK smartphone trade-in / returns authentication warehouse (`PLAN-01` SKU), and (b) CNI OT/ICS cyber teardown consultancy (`PLAN-04` SKU). | `TRL 7` — `£120k` early commercial pilot bookings. |
| **Q4 2027** | **G-Cloud / DASA Listing & ISO 27001** | Achieve ISO 27001 accreditation; publish "HMGCC-Ready Sovereign Box" on UK Crown Commercial Service **G-Cloud** & Defence **DASA Marketplace** with automated Bailo/Stroom ATO pack. | `TRL 8` — Qualified commercial & Crown appliance (`£450k` cumulative bookings). |
| **H1–H2 2028** | **Multi-Lane Scale & `£1.5M+` ARR** | Scale across `30+` express air-freight / returns X-ray lanes, `4` CNI hardware labs, and `2` Defence exercise halls with quarterly signed golden-CAD & quantized-model update subscriptions. | **`TRL 9`** — **`£1.5M+` Annual Recurring Revenue (ARR)**. |

---

## 4. Pricing Tiers, Investment Allocation & Dual-Licence Governance

| Commercial SKU | Target Customer | Hardware Footprint | Annual Subscription / Licence |
| :--- | :--- | :--- | :--- |
| **Edge Workstation Edition** *(SKU-E)* | Security researchers, police forensics, legal/ICS analysts (`PLAN-04`) | Customer COTS laptop/desktop (`4–16 GB VRAM`) | **`£1,800 / seat / yr`** *(min 10 seats)* |
| **Freight & Returns Lane Edition** *(SKU-X)* | Express air-freight hubs, mobile trade-in/returns centres (`PLAN-01`) | 1U/2U COTS GPU edge server (`16–24 GB VRAM`) | **`£18,000 / X-ray lane / yr`** *(incl. quarterly 50+ OEM CAD packs)* |
| **Sovereign Enclave Rack Edition** *(SKU-S)* | CNI hardware labs, Defence wargame halls, Crown departments (`PLAN-02`/`03`/`05`) | 2U Dual-GPU rack appliance (`2× L40S / RTX 4000 Ada`) | **`£65,000 / enclave / yr`** *(UK Crown receives royalty-free foreground IP rights on sponsored Co-Creation modules)* |

- **IP & Dual-Licensing Integrity**: Under **ADR-004 Option C**, all foreground modules funded under HMGCC Co-Creation contracts carry a **perpetual, non-exclusive, royalty-free UK Crown internal-use licence** (`Apache-2.0` carve-out) and `100%` royalty-free open datasets (`deliverable_to_hmgcc=True`), while commercial private-sector customers license turnkey enterprise appliance updates, SLA support, and proprietary commercial OEM CAD packs without conflicting with British-Isles `BUSL-1.1 v2` OSINT protections.

---

## 5. Direct Mapping to `/Users/cianmacandeisigh/dev/hmgcc` Modules

- **18-Stack Bonneagar Fleet & Air-Gap Builder**: `bonneagar/GOLD_STANDARD.md` · `bonneagar/stacks/*` · `bonneagar/iac/` · `bonneagar/komodo/stacks.toml` · `bonneagar/pangolin/` · `scripts/devops/{stack-doctor.sh,hmgcc-stack-lint.ts,remediate-sidecars.py,pulumi-backend.sh,package-airgap-bundle.sh}`
- **Control Panel & Portfolio UI**: `notebooks/00_hmgcc_control_panel.py` · `web/apps/hmgcc-console/src/views/FiveFuturePlansView.tsx` · `web/hono-api/src/routes/plans.ts`
- **Automated Governance**: `scripts/cli/{lint_license.py,trl_assess.py,lint_baml_frontmatter.py,cocoindex_api_scan.py}` · `openspec/`
