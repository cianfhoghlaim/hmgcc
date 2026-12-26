# PLAN-04: Sovereign 4–8 GB VRAM Grounded Security Researcher & Intelligence Analyst Workstation

> **OpenSpec Change:** [`../../openspec/changes/plan-04-sovereign-4gb-vram-analyst-workstation/proposal.md`](../../openspec/changes/plan-04-sovereign-4gb-vram-analyst-workstation/proposal.md)  
> **Canonical Specs:** [`grounded-analyst-workstation`](../../openspec/specs/grounded-analyst-workstation/spec.md) · [`five-stage-lakehouse-pipeline`](../../openspec/specs/five-stage-lakehouse-pipeline/spec.md)  
> **Governing Official Briefs:** HMGCC Co-Creation — *Smart personal assistant for security researchers* (`4b8684bb_03e2305e_1772801328.pdf`, 10 pp) + *Clarification questions and answers* (`2df27754_aa669c80_1777361117.pdf`, 40 pp / **114 official Q&As**; synthesised in [`../corpus/01-OFFICIAL-CHALLENGE-BRIEFS.md`](../corpus/01-OFFICIAL-CHALLENGE-BRIEFS.md))  
> **UKRI / STFC TRL Trajectory:** `current_trl = 4` → `TRL 6` (12-Week Target) → **`target_trl = 8`** (Standard Offline Laptop Build for Security Researchers)

---

## 1. Strategic Objective & 114-Q&A Engineering Alignment

When national-security researchers ("Alicia" in `4b8684bb`) tear down complex Industrial Control Systems (ICS), additive manufacturing machinery, or embedded firmware inside air-gapped facilities, they drown in thousands of unstructured vendor PDFs, wiring schematics, handwritten engineering notes, and nested component databases. Across **114 official clarification Q&As (`2df27754`)**, HMGCC revealed its exact operational constraints for offline AI assistants:
1. **Strict Commodity Hardware Ceiling**: Must run self-contained from first boot on a standard **Ubuntu LTS or Windows 11 laptop with only `4–8 GB VRAM`** (or scale optionally to an on-premises vSphere OpenAI-compatible open-weights endpoint — **no macOS delivery target, zero runtime cloud frontier LLM calls**).
2. **Hallucination Prevention via Self-Verification & Abstention**: Must verify every claim against local source spans, cite exact page/bounding-box provenance, score confidence, and **explicitly abstain / request additional data** when the local corpus lacks evidence.
3. **Multimodal Characterization & Long-Term Investigation Memory**: Must parse schematics, tables, handwritten annotations (including regional British-Isles industrial scripts), and nested JSON/SQL hierarchies while preserving persistent multi-week session memory on local ACID storage.

**PLAN-04** packages our standalone `CocoIndex 1.4` + `DuckLake 1.0` + `LanceDB v2.2` + `Unsloth Dynamic 2.0 Gemma 4 E4B` + `UKIC ic-ui-kit` stack into a **turnkey 4–8 GB VRAM Offline Researcher Workstation**.

---

## 2. Constrained-VRAM Zero-Egress Architecture

```mermaid
flowchart TD
    Drop["Local Researcher Evidence Drop-Folder<br/>ICS Manuals · Wiring Schematics · Handwritten Notes<br/>Datasheets · Nested JSON/CSV BOMs"] --> OCR["meaisinfhoghlaim/ocr/ + docling-serve<br/>Layout/Table/Schematic BBox Extraction<br/>+ British-Isles HTR Support"]
    OCR --> Coco["CocoIndex 1.4 Live Incremental Watcher<br/>(cocoindex_flows/hmgcc/flows.py)<br/>Debounce + SHA-256 Memoization"]
    Coco --> Store["Embedded DuckLake 1.0 + LanceDB v2.2<br/>(Blob V2 >50% Disk Savings, 68x Random Read)<br/>Hybrid Vector + BM25 FTS RRF"]
    Store --> Gemma["Unsloth Dynamic 2.0 Quantized Gemma 4 E4B<br/>(Apache-2.0, ~2.9 GB VRAM Footprint on :8888)<br/>+ Optional On-Prem vSphere Gemma 4 26B-A4B / Qwen 3.6"]
    Gemma --> Verify["Two-Pass Entailment & Abstention Guard<br/>(baml_src/smart_assistant.baml)<br/>Confidence < 0.65 -> Explicit 'Insufficient Evidence'"]
    Verify --> UI["UKIC ic-ui-kit Analyst Console + AG-UI 1.0 SSE<br/>Clickable Source BBox Citations + Persistent DuckDB Memory"]
```

### How PLAN-04 Fits Inside `4–8 GB VRAM` Without Compromising Accuracy
- **Unsloth Dynamic 2.0 4-Bit Quantization of `Gemma 4 E4B` (`Apache-2.0`)**: Per [`../corpus/03-AI-PIPELINE-AND-OPEN-SOURCE-MODELS.md`](../corpus/03-AI-PIPELINE-AND-OPEN-SOURCE-MODELS.md), `Gemma 4 E4B` leverages Per-Layer Embeddings (`PLE`) and Shared-KV caching to fit comfortably in **`~2.9–3.4 GB VRAM`** alongside a `~0.5 GB` local embedding model (`embeddinggemma-2` / `bge-m3`), leaving headroom on a **4 GB–8 GB VRAM** laptop while supporting drop-in switching (`00_hmgcc_control_panel.py`) to an on-prem vSphere `Gemma 4 26B-A4B MoE` (`4B` active params) endpoint when available.
- **Deterministic BAML Entailment & Abstention Loop (`smart_assistant_agent.py`)**: Every generated technical claim must bind to a retrieved `sha256 + page + bbox` citation in `DuckLake`; claims failing lexical/semantic entailment or falling below `0.65` calibrated confidence are stripped and replaced with a structured **"Additional Schematic / Datasheet Required"** prompt.
- **Zero-Server Embedded Persistence**: `DuckDB 1.5` (`DuckLake 1.0`) + embedded `LanceDB v2.2` run in-process on local NVMe encryption (`LUKS2` / `BitLocker`), requiring zero heavy Kubernetes/Java daemons on constrained laptops.

---

## 3. 12-Week Delivery Milestones (`TRL 4 → TRL 6`) & Enterprise Rollout (`TRL 8`)

| Phase | Timeline | Deliverables | Quantitative Acceptance Gate |
| :--- | :---: | :--- | :--- |
| **Sprint 1 (`W1–W4`)** | Weeks 1–4 | Standalone Ubuntu 24.04 & Windows 11 single-file offline installer; `dlt` nested-JSON/BOM shredder + `CocoIndex 1.4` live folder watcher over ICS & British-Isles industrial corpora. | Cold install `< 10 min` with physical network cable unplugged; `10,000` manual pages indexed on 8 GB laptop (`TRL 4+`). |
| **Sprint 2 (`W5–W8`)** | Weeks 5–8 | `Gemma 4 E4B` (`<3.6 GB` peak VRAM) schematic VLM + HTR pipeline + BAML two-pass citation entailment & abstention verifier (`RAGAS` faithfulness `>= 0.94`). | Peak GPU allocation **`<= 3.8 GB VRAM`**; hallucination rate **`< 1.5%`** on unanswerable adversarial traps (`TRL 5`). |
| **Sprint 3 (`W9–W12`)** | Weeks 9–12 | UKIC `ic-ui-kit` persistent multi-session investigation UI (AG-UI 1.0 SSE), Bailo v2 Model Card, Stroom `OFFICIAL` audit export, and security-researcher teardown trial. | `>= 3.2×` faster vulnerability architecture mapping vs manual baseline in researcher trial (`TRL 6`). |
| **Phase 2 (`Q3 2027–2028`)** | Months 4–12 | vSphere enterprise team server sync (read-only shared corpus packs), Ghidra/radare2 binary-decompilation MCP plugin, and NCSC Assured laptop build (`TRL 8`). | Deployed across `100+` offline security/forensic analyst seats (`TRL 8`). |

---

## 4. Budget, Commercial Dual-Use Model & IP Firewall

- **12-Week PoC / Productization Budget (`£60,000 ex-VAT`)**: `£43,000` quantized-VLM, OCR/schematic & UKIC frontend engineering, `£4,800` reference 4 GB & 8 GB VRAM Ubuntu/Windows 11 test laptops, `£5,200` permissive industrial manual/schematic benchmark curation & RAGAS evaluation, `£7,000` Cyber Essentials Plus & indirect overheads.
- **Commercial Dual-Use Licensing (`£1,800 / seat / year` or `£25,000 / site`)**: Targets **OT/ICS cyber-assurance consultancies**, **nuclear/rail/maritime safety-case engineers**, **police digital forensics units**, and **litigation/regulatory investigation teams** prohibited from uploading sensitive client schematics to cloud LLMs.
- **IP Posture**: **100% `Apache-2.0` / MIT runtime stack** (`Gemma 4`, `DuckDB`, `LanceDB`, `CocoIndex`, `ic-ui-kit`) under **ADR-004 Option C**; pre-loaded industrial benchmark corpora audited strictly to public-domain / `CC BY 4.0` / `OGL v3.0` sources.

---

## 5. Direct Mapping to `/Users/cianmacandeisigh/dev/hmgcc` Modules

- **OCR, Model Registry & Evaluation**: `meaisinfhoghlaim/models/model_registry.py` · `meaisinfhoghlaim/ocr/` · `meaisinfhoghlaim/evaluation/`
- **Grounded Agent & BAML Contracts**: `baml_src/smart_assistant.baml` · `agents/fleet/{smart_assistant_agent,osint_defence_agent}.py` · `agents/security.py`
- **Incremental Indexing & UI**: `cocoindex_flows/hmgcc/flows.py` · `dlt_sources/{hmgcc,defence,cyber_oversight}/` · `web/apps/hmgcc-console/` · `notebooks/{00_hmgcc_control_panel,02_hmgcc_multi_challenge_atlas}.py` · `bonneagar/stacks/{hmgcc-web,docling-serve,unsloth-serve}/`
