# 04 — Security, `ClearanceScope`, IP Firewall & 3-Tier Model Routing

> **Vector Schematic:** [`./assets/05-security-ip-and-model-routing.svg`](./assets/05-security-ip-and-model-routing.svg) · **Back to:** [`00-INDEX.md`](./00-INDEX.md)

![Security, ClearanceScope, IP Firewall & Model Routing](./assets/05-security-ip-and-model-routing.svg)

---

## 1. Three-Tier Model Routing & Hard Zone-A / Zone-B Cutoff

```mermaid
flowchart LR
    Req["Agent / BAML Request"] --> Scope{"ClearanceScope?"}
    Scope -->|"PUBLIC (OSINT only)"| T1["Tier 1: Google AI Ultra<br/>Gemini 4 Carbon / Neon / Hydrogen"]
    T1 -.->|"429 / outage"| T2["Tier 2: Vertex AI Gemini"]
    T2 -.->|"offline"| T3
    Scope -->|"INTERNAL / RESTRICTED<br/>(Air-Gap Enforced)"| Guard["validate_model_for_clearance()<br/>Non-loopback URL -> ClearanceViolationError"]
    Guard --> T3["Tier 3: Local Unsloth Gemma 4<br/>127.0.0.1:8888/v1 (Apache-2.0)"]
    T3 -.->|":8888 offline"| Det["Deterministic Offline BAML<br/>Structured Fallback Narrative"]
```

---

## 2. Royalty-Free `deliverable_to_hmgcc` IP Firewall

```mermaid
flowchart TD
    Src["Candidate Dataset / CAD Prior"] --> Check{"SPDX in<br/>{CC-BY-4.0, CC0-1.0,<br/>BSD-3-Clause, Apache-2.0}?"}
    Check -->|Yes| Pass["deliverable_to_hmgcc = True<br/>Allowed in Training & Sponsor Handover<br/>(COMPASS-XP, FICS-PCB, gVXR, FCC KDB 726920)"]
    Check -->|No| Block["NonDeliverableDatasetError<br/>Quarantined (deliverable_to_hmgcc = False)<br/>(HiXray, PIDray, SIXray, LDXray, Glimpse)"]
    Pass --> Bailo["Bailo v2 Data Card + SHA-256 Ledger"]
```

---

## 3. ADK HITL Confirmation & Stroom `OFFICIAL` Audit Sequence

```mermaid
sequenceDiagram
    participant Op as Customs / Security Operator
    participant UI as UKIC Console (:3088)
    participant API as FastAPI / Agent Guard
    participant Chef as CyberChef Offline Inspector
    participant Stroom as Stroom OFFICIAL JSONL Sink

    Op->>UI: Trigger USB/EDID/TLV inspection
    UI->>API: cyberchef_offline_inspect(payload)
    API-->>UI: requires_hitl_confirmation = True (HITL gate)
    Op->>UI: Confirm operator approval + checkpoint ID
    UI->>API: Re-invoke with hitl_confirmed=True
    API->>Chef: Deterministic offline decode (zero network)
    Chef-->>API: Entropy + TLV + EDID frames
    API->>Stroom: Append OFFICIAL event-logging:v4.2 record
    API-->>UI: Return verified result + audit receipt
```
