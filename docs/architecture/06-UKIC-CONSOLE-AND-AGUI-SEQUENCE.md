# 06 — UKIC React Console, AG-UI 1.0 SSE & Live Upload Sequences

> **Back to:** [`00-INDEX.md`](./00-INDEX.md)

---

## 1. Live Multipart X-Ray Upload Sequence (`:3088` → `:8788` → `:8789`)

```mermaid
sequenceDiagram
    actor Op as Evelyn Rogers (Browser :3088)
    participant UI as XRayForensicsView.tsx (UKIC)
    participant Hono as Hono AG-UI API (:8788)
    participant Py as FastAPI Worker (:8789)
    participant Ver as MacroTopologicalVerifier
    participant VLM as Local Gemma 4 (:8888, optional)

    Op->>UI: Drop .hif / .dcs / .tiff / .bmp / .jpg / .png
    UI->>Hono: POST /api/inspection/upload (FormData)
    Hono->>Py: Proxy multipart bytes + declared_model_id
    Py->>Ver: verify_uploaded_bytes() (~34 ms CPU)
    Ver->>Ver: Decode -> De-blend -> Clutter Debias -> Register -> Graph Diff
    Ver-->>Py: VerificationArtifacts + 4 arrays
    Py->>VLM: Local-only explanation (if :8888 reachable)
    VLM-->>Py: Plain-English narrative (or deterministic fallback)
    Py-->>Hono: Verdict + 4 base64 PNGs + Gaffer JSON + Stroom OFFICIAL JSONL
    Hono-->>UI: JSON response / AG-UI 1.0 SSE stream
    UI-->>Op: Render 4-panel visual explanation & disposition pill
```

---

## 2. Live Zero-Code 15th-Model Onboarding Sequence (`Essential #6`)

```mermaid
sequenceDiagram
    actor Lead as TJ (Technical Lead)
    participant UI as XRayForensicsView.tsx
    participant API as FastAPI /models/onboard
    participant Reg as _PHONE_TEMPLATE_REGISTRY

    Lead->>UI: Click "+ Onboard 15th Model (Zero Code)"
    UI->>API: POST /api/inspection/models/onboard
    API->>Reg: load_phone_template_from_spec(oneplus_nord_4_odm.json)
    Reg->>Reg: assert_deliverable_to_hmgcc(provenance)
    Reg-->>API: Registered (total = 13..15 models, ~76 ms)
    API-->>UI: Refresh /models selector immediately
    Lead->>UI: Upload blind OnePlus Nord 4 scan (no restart!)
```

---

## 3. Six Console Tabs (`web/apps/hmgcc-console/src/App.tsx`)

1. **`1. X-Ray Forensics (Jan 14 PoC)`** — Live file upload, hydrated sample buttons, 4-panel PNG overlays, `+ Onboard 15th Model`.
2. **`2. Gaffer PCB Topology`** — Hardware component & anomaly `Entity`/`Edge` graph view.
3. **`3. Bailo, Stroom & Air-Gap`** — Model/Data Cards, `OFFICIAL` audit logs, NCSC 8-control posture.
4. **`4. Wargaming 18-Speaker Audio`** — Adjacent `a176bba9` wired capture & `.odt` export view.
5. **`5. Five Future Best Plans`** — Strategic portfolio matrix (`PLAN-01` .. `PLAN-05`).
6. **`6. Architecture & Schematics`** — Interactive embedded schematics, 18-stack filter, ADR trade-off inspector, and live telemetry badge.
