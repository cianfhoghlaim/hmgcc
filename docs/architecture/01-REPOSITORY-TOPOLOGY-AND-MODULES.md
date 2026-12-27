# 01 — Repository Topology, Modules & Hard Boundaries

> **Vector Schematic:** [`./assets/01-repo-layers-and-boundaries.svg`](./assets/01-repo-layers-and-boundaries.svg) · **Back to:** [`00-INDEX.md`](./00-INDEX.md)

![Repository Layered Topology](./assets/01-repo-layers-and-boundaries.svg)

---

## 1. C4-Style Container & Subsystem Map

```mermaid
flowchart TB
    subgraph UX["1. Operator & Analyst Presentation Layer"]
        React["web/apps/hmgcc-console<br/>Vite + React 19 (6 Tabs)"]
        Theme["web/packages/ic-ui-theme<br/>UKIC ic-ui-kit Tokens & Banners"]
        NB["notebooks/00..02<br/>Reactive Marimo Workbenches"]
    end

    subgraph API["2. Loopback API & Agent Fleet Layer"]
        Hono["web/hono-api (:8788)<br/>AG-UI 1.0 SSE Gateway"]
        Fast["meaisinfhoghlaim/hmgcc_poc/server.py (:8789)<br/>Multipart Upload & 4-Panel PNG API"]
        Agents["agents/fleet/ (6 Specialists)<br/>+ agents/security.py + tools/hmgcc_integrations.py"]
    end

    subgraph Core["3. Core Physics, Audio, ML & Typed Contracts"]
        PoC["meaisinfhoghlaim/hmgcc_poc/<br/>Beer-Lambert · Threat Mutator · Verifier"]
        Audio["meaisinfhoghlaim/wargaming_audio/<br/>18-Speaker Wired Diarizer & .ODT"]
        Models["meaisinfhoghlaim/{models,ocr,evaluation}/<br/>MODEL_REGISTRY · OCR · Calibration"]
        BAML["baml_src/ (8 .baml Files)<br/>23 Classes · 11 Typed Functions"]
    end

    subgraph Data["4. 5-Stage Data & Lakehouse Layer"]
        DLT["dlt_sources/ (31 Allowlist URLs)<br/>Challenges · Forensics · Defence · H3"]
        Coco["cocoindex_flows/<br/>CocoIndex 1.4 Incremental Vector+FTS"]
        Dag["orchestration/ (Dagster 1.13+)<br/>18 Assets · 3 Checks · 1 Sensor"]
        MD["motherduck/<br/>DuckDB / DuckLake Federated Dives"]
    end

    subgraph Infra["5. Shared Packages, Governance & Deployment"]
        Pkgs["packages/* (8 Dual-Namespace Pkgs)<br/>hmgcc_platform.* + cianfhoghlaim.* shims"]
        OS["openspec/ (6 Specs + 6 Changes)<br/>Strict Spec-Driven Governance"]
        Bon["bonneagar/ (18 GOLD_STANDARD Stacks)<br/>10 compose.airgap.yaml Overlays"]
    end

    React --> Theme
    React --> Hono
    Hono --> Fast
    Fast --> PoC
    Fast --> Agents
    NB --> PoC
    NB --> Audio
    Agents --> Models
    Agents --> BAML
    Dag --> DLT
    Dag --> PoC
    Dag --> Coco
    Dag --> MD
    PoC --> Pkgs
    DLT --> Pkgs
    OS -.-> Data
    Bon -.-> UX
    Bon -.-> API
```

---

## 2. Shared Workspace Package Architecture (`packages/*`)

Every package under `packages/` exposes canonical PEP 420 **`hmgcc_platform.<name>`** modules with lightweight backward-compatible re-export shims so internal imports remain strictly standalone (zero `sruth.cianchosaint` or `/Users/cianmacandeisigh/dev/cianfhoghlaim` imports).

```mermaid
classDiagram
    class model_registry {
        +MODEL_REGISTRY
        +airgap_safe_models()
        +3-tier routing metadata
    }
    class dlt_common {
        +destination helpers
        +offline cache guards
    }
    class agui_bridge {
        +AG-UI 1.0 SSE schema
        +event serializers
    }
    class observability {
        +structlog setup
        +trace wrappers
    }
    class theming {
        +UKIC color tokens
        +classification banners
    }
    class fleet {
        +agent fleet metadata
        +routing definitions
    }
    class oss_browser {
        +Crawl4AI wrapper
        +offline fallback
    }
    class codeolas {
        +5 YAML catalogs
        +65 validated sources
    }

    agui_bridge --> observability : logs SSE events
    fleet --> model_registry : resolves tiers
    oss_browser --> dlt_common : cache conventions
    codeolas --> observability : audit output
```

---

## 3. Hard Repository & Air-Gap Vault Boundaries

| Path | Git Status | Purpose | Hard Rule |
| :--- | :---: | :--- | :--- |
| `/Users/cianmacandeisigh/dev/hmgcc/` | Tracked (`main`) | Standalone application, ML, data, web, docs & IaC | Zero raw binaries, zero `.env`, zero `stedding/` files |
| `./stedding` → `../stedding/` | **Gitignored** | `hmgcc_datasets/`, `hmgcc_lakehouse/`, `hmgcc_poc_artifacts/`, weights | Never commit; never send vault files to cloud APIs |
| `./hmgcc_corpus_raw` → `../stedding/hmgcc/` | **Gitignored** | Read-only source challenge PDFs & 6 cloned UKIC OSS repos | Strictly read-only local offline parsing |
| `.venv/`, `node_modules/`, `baml_client/` | **Gitignored** | Local bootstrapped runtime & generated BAML clients | Regenerate cleanly via `mise run bootstrap` |
