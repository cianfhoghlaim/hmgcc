# HMGCC Co-Creation Sovereign Assurance Platform — Antigravity Workspace Instructions

## 1. Repository Architecture & Sovereign Isolation Contract

`hmgcc` (`/Users/cianmacandeisigh/dev/hmgcc`) is the standalone production monorepo for **HMGCC Co-Creation** (*Counterfeit phone finder* `78b7c162`, *Defence wargaming audio* `a176bba9`, and *Smart personal assistant for security researchers* `4b8684bb` / `2df27754`), UKIC/GCHQ open-source governance (**Bailo**, **Gaffer**, **Stroom**, **CyberChef**, **IC UI Kit**, **NCSC Device Security Guidance**), and the **Five Future Best Plans** (`2027–2028`).

- **100% Standalone Package Root**: The repository root is self-contained. Zero Python or TypeScript modules may import from sibling repositories or legacy `sruth.*` paths.
- **Shared Python Substrate (`packages/*`)**: Exposes canonical `hmgcc_platform.{model_registry,dlt_common,agui_bridge,observability,theming,fleet,oss_browser,codeolas}` modules alongside backward-compatible `cianfhoghlaim.*` PEP 420 re-export shims.
- **Physics, Vision, Audio & Typed Extraction (`meaisinfhoghlaim/` + `baml_src/`)**:
  - `meaisinfhoghlaim/hmgcc_poc/` — **PHOTON-TOPO** polychromatic Beer-Lambert X-ray forward projection, 4-class procedural implant threat-mutator, Macro-Topological X-Ray Verification Engine, `.HIF` / NEMA `DICOS (.dcs)` / `.TIFF` / `.BMP` / `.JPEG` / `.PNG` codecs, and fail-closed `ClearanceScope` zero-egress air-gap inference.
  - `meaisinfhoghlaim/wargaming_audio/` — Wired-only `>= 18`-speaker / `60`-player defence wargaming audio diarization, MoD acronym normalization, PII redaction, natural-language AAR search, and OpenDocument Text (`.odt`) export.
  - `baml_src/` — Typed BAML v0.226+ contracts (`hardware_forensics.baml`, `cocreation_challenges.baml`, `trl_assessment.baml`, `wargaming_audio.baml`, `smart_assistant.baml`, `oss_governance.baml`).
- **5-Stage Data & Agent Fleet (`dlt_sources/`, `cocoindex_flows/`, `orchestration/`, `motherduck/`, `agents/`)**:
  - Offline-first (`USE_LOCAL_SCRAPES=true`) `dlt` 1.33+ pipelines (`hmgcc`, `hardware_forensics`, `defence`, `cyber_oversight`, `geospatial_forensics` H3-only zero-PII) with `osint_allowlist.yaml` + fail-closed `deliverable_to_hmgcc` provenance firewall.
  - CocoIndex 1.4 incremental hybrid vector/FTS indexing into LanceDB + DuckLake 1.0, orchestrated by a 5-layer Dagster 1.13+ asset graph (`orchestration/definitions.py`).
  - Specialist HMGCC Agent Fleet (`agents/fleet/`) and all 5 UKIC/GCHQ OSS adapters (`agents/tools/hmgcc_integrations.py`) gated by `agents/security.py` (`ClearanceScope`, HITL confirmation).
- **UKIC Analyst Console & Workbenches (`web/`, `notebooks/`, `scripts/cli/`)**:
  - `web/packages/ic-ui-theme/`, `web/hono-api/` (AG-UI 1.0 SSE), and `web/apps/hmgcc-console/` (`UK OFFICIAL` protective marking banners + Antithesis Bombadil LTL invariants).
  - 3 PEP-723 reactive Marimo apps (`notebooks/00_hmgcc_control_panel.py`, `01_counterfeit_phone_xray_workbench.py`, `02_hmgcc_multi_challenge_atlas.py`) and `scripts/cli/run_hmgcc_poc_demo.py`.
- **18-Stack Bonneagar Sovereign Enclave (`bonneagar/` + `scripts/devops/`)**:
  - 6-file `GOLD_STANDARD` Docker Compose stacks (`hmgcc-poc`, `hmgcc-web`, `hmgcc-dagster`, `bailo`, `gaffer`, `stroom`, `cyberchef`, `lakehouse`, `litellm`, `unsloth-serve`, `docling-serve`, `crawl4ai`, `langfuse`, `infisical`, `komodo`, `pangolin`, `paseo`, `adk-web`) with `compose.airgap.yaml` (`internal: true` zero-egress wired enclaves).
- **Gitignored Local Vault Symlinks (`./stedding` & `./hmgcc_corpus_raw`)**:
  - Point to `/Users/cianmacandeisigh/dev/stedding` and `/Users/cianmacandeisigh/dev/stedding/hmgcc`. **NEVER** commit, modify, delete, or transmit `stedding/` files to external cloud APIs. All runtime PoC outputs write strictly outside this repo to `/Users/cianmacandeisigh/dev/stedding/hmgcc_poc_artifacts/` (enforced fail-closed by `assert_safe_output_dir()`).

## 2. Air-Gap First & 3-Tier Model Routing Chain

1. **Zone B Air-Gapped Primary (`CLEARANCE_SCOPE=internal` / `restricted`, `HMGCC_OFFLINE_MODE=true`)**:
   - **Zero Cloud Egress (Fail-Closed)**: Cloud endpoints are hard-blocked (`ClearanceViolationError`). All VLM/LLM/ASR calls route exclusively to local on-premises **Unsloth Studio Gemma 4** (`UNSLOTH_BASE_URL=http://localhost:8888/v1`: `unsloth/gemma-4-E4B-it-GGUF:UD-Q4_K_XL` 4–8 GB VRAM multimodal & `unsloth/gemma-4-26B-A4B-it-GGUF:UD-Q4_K_XL` MoE) with deterministic physics/topological fallback when `:8888` is offline.
2. **Zone A Public OSINT / Dev Routing (`CLEARANCE_SCOPE=public` only)**:
   - Tier 1: Google AI Ultra (`gemini-4-carbon-aistudio`, `gemini-4-neon-aistudio`, `gemini-4-hydrogen-aistudio`) → Tier 2: Vertex AI (`europe-west2`) → Tier 3: Local Unsloth Studio Gemma 4 (`:8888`).

## 3. Licensing (`ADR-004 Option C`), Secrets, OpenSpec v2.3 & Pulumi State

- **ADR-004 Option C Licensing ([`LICENSE.md`](LICENSE.md))**: Zone 1 HMGCC contract deliverable software is `Apache-2.0` + perpetual non-exclusive royalty-free UK Crown / Cranfield University grant; Zone 2 deliverable datasets enforce `deliverable_to_hmgcc == True` (`CC BY 4.0` / `BSD-3-Clause-generated`, zero `CC BY-NC` contamination); Zone 3 multi-tenant British Isles public-sector OSINT modules retain `BUSL-1.1` British Isles Public-Sector governance.
- **Secrets ([`.infisical.env`](.infisical.env))**: Never hand-edit `.env`. Use `infisical://dev-baile/hmgcc/...` references injected into `tmpfs` via Locket sidecars and `mise`.
- **OpenSpec v2.3 ([`openspec/AGENTS.md`](openspec/AGENTS.md))**: Validate all canonical specs and changes (`2026-12-26-hmgcc-jan14-poc-and-bid-v1` + `plan-01`..`plan-05`) via `openspec validate <id> --strict` (`mise run openspec:validate`).
- **4-Gate Pangolin & Self-Hosted Pulumi Invariant**: Never use Pulumi Cloud (`PULUMI_ACCESS_TOKEN`); use self-hosted `file://` (`./stedding/pulumi-state/hmgcc`) or Garage S3 (`s3://pulumi-state`) encrypted via `PULUMI_CONFIG_PASSPHRASE`. Every Pangolin blueprint must use flat `${PANGOLIN_OCI_SITE_NICE_ID}` / `${PANGOLIN_SITE_NICE_ID}` placeholders (nested `${A:-${B}}` is forbidden and rejected by `stack-doctor.sh` and `preflight-blueprint.py`).
