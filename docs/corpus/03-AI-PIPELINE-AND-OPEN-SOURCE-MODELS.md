# 03 — Air-Gapped AI Pipeline Adaptation & 2026 Open-Source Foundation Models

> **Sources Synthesised (Local Offline Extraction from `hmgcc_corpus_raw/` -> `stedding/hmgcc/`):**
> 1. `AI%20Pipeline%20Adaptation%20for%20Co-Creation%20Bid.pdf.pdf` (14 pages, 33 references — *Strategic Architecture and Proposal Blueprint: Air-Gapped Multimodal AI Assistants for National Security Vulnerability Research*)
> 2. `Hugging%20Face%20&%20Open%20Source%20Models.pdf.pdf` (14 pages, 37 references — *The 2026 State of Open-Source Foundation Models: Architectural Innovations, Agentic Workflows, and Test-Time Compute*)
>
> **Standalone Repository Mapping:** Implemented across `meaisinfhoghlaim/{models,hmgcc_poc,wargaming_audio,ocr,evaluation}/`, `baml_src/`, `cocoindex_flows/`, `orchestration/`, and `agents/`.

---

## 1. Architectural Evolution: From Cloud-First Legacy to Standalone `/Users/cianmacandeisigh/dev/hmgcc`

`AI Pipeline Adaptation for Co-Creation Bid.pdf` formulated the April 2026 transition plan from the legacy `kings_college_galway` repository (`sruth/oideachais`, `sruth/bonneagar`, `sruth/meaisínfhoghlaim`, `Qwen2.5-VL 7B`, `Gemma 3`) into an air-gapped national-security prototype. In our standalone **`/Users/cianmacandeisigh/dev/hmgcc`** repository (see [05-TANGENT-FORK-LINEAGE-AND-FEATURE-PARITY-AUDIT.md](../adjacent-research/05-TANGENT-FORK-LINEAGE-AND-FEATURE-PARITY-AUDIT.md)), every layer is promoted to top-level standalone packages upgraded to the late-2026 open-source frontier:

| Pipeline Layer | April 2026 Research Blueprint | Standalone `/Users/cianmacandeisigh/dev/hmgcc` Architecture |
|:--|:--|:--|
| **Zone A Pre-Deployment Harvesting** | Firecrawl `/extract` v2 (`Spark 1 Pro`) + Browserbase `Stagehand` semantic caching prior to severing network access | Self-hosted **`Crawl4AI v0.9.6`** (`bonneagar/stacks/crawl4ai`) + `packages/oss-browser/` primary, strictly gated by `dlt_sources/common/osint_allowlist.yaml` + `USE_LOCAL_SCRAPES=true` offline cache quarantine before air-gap transfer |
| **Declarative Data & 5-Stage Orchestration** | `dlt` nested JSON shredding into relational component hierarchies (`dlt+ Cache` + `dlt` MCP tools) | `dlt_sources/{hmgcc,hardware_forensics,defence,cyber_oversight,geospatial_forensics}/` + **`CocoIndex v1.4`** (`cocoindex_flows/hmgcc/flows.py`, `google/embeddinggemma-2` `768-d` hybrid RRF) + **5-stage Dagster 1.13+** (`orchestration/defs/0_foundation..5_agent_ops`) |
| **Embedded Multimodal Lakehouse** | `DuckLake` (SQLite/DuckDB ACID catalog + snapshot time-travel) + `LanceDB` (`Lance v2.2 Blob V2`) + zero-copy Arrow `lance` DuckDB extension | Embedded **`DuckDB 1.5` + `DuckLake 1.0` + `LanceDB v2.2 (Blob V2)`** (`motherduck/` router keeps MotherDuck strictly Zone A public-only while offline mode runs 100% on local disk) |
| **Air-Gapped Cognitive & Vision/Audio Runtime** | 4-bit Unsloth `Qwen2.5-VL 7B` (`7–8 GB` VRAM) + `Gemma 3` + Unsloth Vision RL (`GRPO`/`GSPO`) + vLLM secondary entailment verifier | **`meaisinfhoghlaim/models/model_registry.py` 3-Tier Policy:** Zone A R&D uses **Gemini 4 Carbon/Neon/Hydrogen**; **Zone B (`agents/security.py` `ClearanceScope.INTERNAL` / `RESTRICTED`)** enforces fail-closed zero cloud egress on **local Unsloth Studio `Gemma 4` (`E4B` & `26B-A4B MoE`, Apache-2.0, `:8888`)** + deterministic **Macro-Topological Verifier** & **Wargaming Audio** fallbacks |
| **Schema & Hallucination Guardrails** | Secondary lightweight entailment checker + source-citation scoring | **`BAML v0.226.3`** typed contracts (`baml_src/{hardware_forensics,cocreation_challenges,trl_assessment,wargaming_audio,smart_assistant,oss_governance}.baml`) + topological residual scoring + ADK/AG-UI HITL confirmation gates |
| **Sovereign Packaging & UKIC UI** | Air-gapped Docker Compose + local DuckDB WASM browser UI | **18 `GOLD_STANDARD` stacks** in `bonneagar/stacks/` (`compose.airgap.yaml` `internal: true` + `scripts/devops/package-airgap-bundle.sh`) + `web/apps/hmgcc-console` (Vite/React + `web/packages/ic-ui-theme` + `web/hono-api`) & `notebooks/00..02.py` |

---

## 2. 2026 Open-Source Foundation Model Audit (`Hugging Face & Open Source Models.pdf`)

By mid-2026, open-weight foundation models shifted from parameter-count brute force to **test-time compute scaling** (`<think>` deliberation + post-training RL), **sparse Mixture-of-Experts (MoE)** routing, **linear/shared-KV long-context attention**, and **deterministic structured visual/schema generation**.

### 2.1 Head-to-Head Model Matrix for HMGCC On-Premises Deployment

| Model Family (2026) | Architecture & Active Params | Context Window | Licence & Supply-Chain Posture | Key 2026 Benchmarks | Standalone `/Users/cianmacandeisigh/dev/hmgcc` Role |
|:--|:--|:--|:--|:--|:--|
| **Google `Gemma 4 E2B` & `E4B`** | Dense edge multimodal (`2.3B` / `4.5B` effective; `5.1B` / `8B` w/ embeddings) + **Per-Layer Embeddings (PLE)** + **USM Conformer native audio** | `128,000` tokens (512-tok sliding + global dual-RoPE + **Shared KV Cache**) | **Apache-2.0** (unrestricted commercial & gov handover; Western provenance) | `E4B`: `69.4%` MMLU Pro, `58.6%` GPQA Diamond, `52.0%` LiveCodeBench v6; native `1000×1000` JSON bbox detection | **Tier-3 Air-Gap Laptop Default (`4–8 GB` VRAM):** Default `model_id="gemma-4-e4b"` in `airgap_inference.py` & `PLAN-04`; variable-aspect-ratio vision encoder (`70–1120` tok/image) + USM native audio powering `PLAN-03` Wargaming Audio. |
| **Google `Gemma 4 26B-A4B MoE` & `31B Dense`** | Sparse MoE (`26B` total / **`4B` active/tok**) & Dense (`31B`) multimodal VLM + **Shared KV Cache** (`num_kv_shared_layers`) | `256,000` tokens (1024-tok sliding + global dual-RoPE) | **Apache-2.0** (unrestricted commercial & gov handover) | `26B-A4B`: **`88.3%`** AIME 2026, **`77.1%`** LiveCodeBench v6, **`82.3%`** GPQA Diamond (`31B`: `89.2%` AIME, `2150` Codeforces ELO, `85.2%` MMLU Pro) | **Tier-3 On-Prem Workstation / Server Default (`16–24 GB` VRAM):** Near-31B reasoning accuracy at 4B active-parameter latency in `bonneagar/stacks/unsloth-serve` & `hmgcc-poc`. |
| **Alibaba `Qwen3.6-35B-A3B MoE` & `Qwen3.6-27B Dense`** | Hybrid `16 × (3 × Gated DeltaNet O(N) -> 1 × Gated Attention GQA)` + **Multi-Token Prediction (MTP)** + **Thinking Preservation** | `262,144` native -> **`1,010,000`** via YaRN (`factor=4.0`) | Open weights (permitted by HMGCC Q42/Q81 when documented in Bailo v2 Model Card) | `27B`: **`77.2%`** SWE-bench Verified, **`59.3%`** Terminal-Bench 2.0, **`94.1%`** AIME 2026, **`87.8%`** GPQA, **`82.9%`** MMMU, **`92.5%`** RefCOCO (`35B-A3B`: `73.4%` SWE-bench in `18–24 GB` dynamic quant) | **Opt-In Secondary High-Context On-Prem Reasoner (`:8889/v1`):** Registered in `MODEL_REGISTRY` (`available=False` default) via SGLang (`>=0.5.10`, `NEXTN`) / vLLM (`>=0.19.0`, `qwen3_next_mtp`) for 1M-token schematic/codebase teardowns. |
| **Zhipu AI `GLM-5`** | Massive MoE (`744B` total / `40B` active, 256 experts top-8, **DeepSeek Sparse Attention** + **Slime** async RL; trained on Huawei Ascend / MindSpore) | `200,000` (`202,752` verified) | **MIT Licence** (non-NVIDIA supply-chain benchmark) | **`77.8%`** SWE-bench Verified, `73.3%` SWE-bench Multilingual, `92.7%` AIME 2026 I, **#1 OSS on Vending Bench 2 (`$4,432`)** | **Reference Benchmark Only (Not Laptop-Viable):** Institutional cluster scale only; tracked for geopolitical supply-chain horizon scanning. |
| **Bria AI `FIBO` & `FIBO-Edit`** | `8B` Diffusion Transformer (DiT flow-matching) + `SmolLM3-3B` + `Wan 2.2 VAE` + `DimFusion` over **Visual GenAI Language (VGL)** 1,000-word JSON schemas | Long structured JSON blueprints | **`bria-fibo` Non-Commercial base licence** (100% licensed training data; commercial API needed for commercial redistribution) | Deterministic disentangled single-key JSON image editing without prompt drift | **Zone A R&D Only (`deliverable_to_hmgcc=False`):** Excluded from royalty-free HMGCC dataset handover; BSD-3 `gVirtualXRay` generates all handed-over synthetic X-rays. |

### 2.2 Deep-Dive Architectural Mechanics Powering Our Air-Gap Runtime

1. **Gemma 4 Shared KV Cache & Per-Layer Embeddings (PLE):**
   - *Shared KV Cache:* Terminal `num_kv_shared_layers` decoder blocks reuse KV projections from the most recent non-shared block of matching attention type (512/1024 sliding vs pruned-RoPE global), slashing decoding VRAM and FLOPS on 4–8 GB laptops.
   - *Per-Layer Embeddings (PLE) on E2B/E4B:* Synthesises a lightweight per-layer vector (discrete token identity + learned context projection) before soft multimodal vision/audio tokens merge, modulating each layer's residual stream late-bound at minimal parameter cost.
   - *Configurable Multimodal Token Budgets:* Preserves true aspect ratio via 2D RoPE (critical for `~2:1` smartphone X-ray radiographs) with dynamic budgets of **`70, 140, 280, 560, or 1120` tokens/image** — allowing rapid conveyor triage (`140–280` tok) and deep forensic inspection (`1120` tok).
2. **Hugging Face Spring 2026 Platform Primitives (Kernel Hub & Quantization Buckets):**
   - *Embodied & Spatial Dataset Surge:* Robotics/spatial datasets on Hugging Face grew `23.6×` from `1,145` (2024) to `26,991` (2025, #1 category ahead of text's `~5,000`), driving major gains in native `1000×1000` bbox detection.
   - *Kernel Hub:* Pre-built kernels (`use_kernels=True`, `attn_implementation="kernels-community/flash-attn2"` / `vllm-flash-attn3`) locked to trusted namespaces (`allow_all_kernels=False`) and **vendored offline into `package-airgap-bundle.sh`** prior to air-gap deployment.
   - *Unsloth Dynamic 2.0 & 4-Bit Quantization Buckets:* Keeps `Gemma 4 E4B` under `~4.5 GB` VRAM and `Gemma 4 26B-A4B` inside `16–24 GB` VRAM without losing spatial fidelity.
3. **Unsloth Vision Reinforcement Learning (`GRPO` / `GSPO`) & `Unsloth Standby`:**
   - Trains VLMs `2×` faster using **`90%` less VRAM** than standard FlashAttention-2 RL pipelines, while **`Unsloth Standby`** extends effective context windows by `1.7×` with zero extra VRAM penalty.
   - In `PLAN-01` Sprint 2, `GRPO` rewards exact IoU overlap against `gVirtualXRay` ground-truth anomaly masks and penalises ungrounded component claims, reinforcing calibrated low-confidence abstention on occluded scans.

---

## 3. Standalone Two-Stage X-Ray Pipeline & 12-Week £60,000 Delivery Mapping

### 3.1 End-to-End Verification Pipeline (`meaisinfhoghlaim/hmgcc_poc/`)

1. **Stage A — Deterministic Physics & Macro-Topological Verifier (`~31 ms/scan` CPU-only, `63.3 MB` array RAM):**
   - `physics_xray_synth.py` + `topological_verifier.py` align incoming `.HIF`, NEMA `DICOS (.dcs)`, `TIFF`, `BMP`, `JPEG`, and `PNG` radiographs (including dual-energy Alvarez-Macovski `Z_eff` estimation) against golden parametric OEM/FCC/Fairphone templates (`12` built-in models across `5` OEMs).
   - Computes structural attenuation residuals, connected-component masks, and adjacency-graph diffs, achieving **`100.0%` make/model accuracy and `F1 = 1.0000` (`FPR = 0.0000`, `mean_bbox_iou = 0.8740`)** on our 60-scan Day-0 benchmark (`scripts/cli/run_hmgcc_poc_demo.py`).
2. **Stage B — Schema-Constrained Local Gemma 4 Multimodal Explanation (`airgap_inference.py` + `baml_src/hardware_forensics.baml`):**
   - Enforces `agents.security.ClearanceScope` (`INTERNAL` / `RESTRICTED` block all cloud URLs fail-closed).
   - Calls Tier-3 local Unsloth `Gemma 4` (`http://localhost:8888/v1`) via typed BAML contracts (`ExtractXRayInspectionVerdict`, `AssessDatasetProvenance`, `AssessTwelveWeekReadiness`), pairing visual residual heatmaps with plain-English customs explanations and deterministic offline fallback.
3. **Stage C — Zero-Redevelopment Onboarding (`orchestration/defs/` + `cocoindex_flows/hmgcc/`):**
   - Adding a 13th or 50th phone SKU requires only registering its permissive ECAD/`.STL` template, materialising the 5-stage Dagster asset pipeline (`orchestration/definitions.py`), and exporting updated **Bailo v2 Model & Data Cards** (`agents/tools/hmgcc_integrations.py`).

### 3.2 £60,000 / 12-Week Agile Delivery Plan (`3 × 4-Week` HMGCC Sprint Cadence)

| Sprint / Cost Line | Cadence / Allocation | Concrete *Counterfeit phone finder* (`78b7c162`) Milestone & TRL Gate |
|:--|:--|:--|
| **Sprint 1 (Weeks 1–4)** | Fixed Milestone 1 (`£20,000`) | **Dataset & Multi-Format Foundation (TRL 4 -> TRL 5 entry):** Expand to `14+` phone models across `5` OEMs via FCC 180-day + OEM specs into `gVirtualXRay` + `COMPASS-XP` + `FICS PCB` (`deliverable_to_hmgcc=True`); validate `.HIF`, `DICOS (.dcs)`, `TIFF`, `BMP`, `JPEG` ingestion in `DuckLake` + `LanceDB Blob V2` against initial HMGCC sample scans (arriving W1–W4 per Q38). |
| **Sprint 2 (Weeks 5–8)** | Fixed Milestone 2 (`£20,000`) | **Topological + Gemma 4 Vision RL Classifier (TRL 5 validated):** Train & calibrate Macro-Topological Verifier + Unsloth `Gemma 4` Vision RL (`GRPO`) across genuine vs counterfeit/implant cohorts, exceeding `>85%` independent validation accuracy (vs `>80%` desirable) with calibrated confidence scores, visual heatmaps + plain-text explanations, and `<2h` zero-redevelopment model onboarding. |
| **Sprint 3 (Weeks 9–12)** | Fixed Milestone 3 (`£20,000`) | **On-Premises Air-Gap Packaging & Handover (TRL 5 -> TRL 6 stretch):** Package self-contained Ubuntu / Windows / vSphere + `compose.airgap.yaml` (`web/apps/hmgcc-console` `ic-ui-kit` UI + Bailo v2 Model/Data Cards + Gaffer topology + Stroom `OFFICIAL` audit logs), execute Milton Keynes SME acceptance trials, and hand over prototype + open royalty-free dataset + final technical report. |
| **Cost Breakdown (inside £60k ex-VAT cap)** | **£60,000 Total** | **Data & Physics Simulation Engineering:** `£22,000` · **AI / Vision RL & Topological Verification:** `£24,000` · **ICDS Workstation UI & On-Prem Air-Gap Packaging:** `£8,000` · **Dedicated Offline COTS GPU Test Workstation / Reference Handsets:** `£4,000` · **Agile PM, CE/CE+ Governance & Overheads:** `£2,000` (**£0 recurring cloud/API fees**). |
