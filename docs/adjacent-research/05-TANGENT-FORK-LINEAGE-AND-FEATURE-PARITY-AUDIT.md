# 05 — Tangent-Fork Lineage & Complete `cianfhoghlaim` -> `hmgcc` Feature Parity Audit

> **Refactored Lineage:** Synthesised from `sruth/cianchosaint/docs/TANGENT-FORK-PROMPT-TEMPLATE.md`, the root `/Users/cianmacandeisigh/dev/cianfhoghlaim` monorepo, and the `sruth/cianchosaint/` vertical.
>
> **Non-Destructive Lineage Bookmark:** `git -C /Users/cianmacandeisigh/dev/cianfhoghlaim branch hmgcc/tangent-fork-2026-12-26` (created without modifying or resetting the parent `cianfhoghlaim` working tree).
>
> **Standalone Production Target:** `/Users/cianmacandeisigh/dev/hmgcc` (zero `sruth.cianchosaint` or `/Users/cianmacandeisigh/dev/cianfhoghlaim` runtime imports).

---

## 1. Three-Generation Architectural Lineage

Following the canonical **Tangent Fork** methodology (`TANGENT-FORK-PROMPT-TEMPLATE.md`: *"wholesale-copy the battle-tested open-source data/AI/IaC substrate; replace domain-specific verticals cleanly; preserve licence, allowlist, and OpenSpec gates"*), `/Users/cianmacandeisigh/dev/hmgcc` represents the third generation of the platform architecture:

```mermaid
flowchart LR
  G1["Generation 1: cianfhoghlaim<br/>British-Isles Education Lakehouse<br/>(8 jurisdictions · BIEP · Tuatha MMO)<br/>Bookmark: hmgcc/tangent-fork-2026-12-26"]
  G2["Generation 2: sruth/cianchosaint<br/>British-Isles Defence, Policing & Oversight<br/>(BIPP · BIDP · BIIP · H3 Road Risk · UKIC OSS)"]
  G3["Generation 3: /Users/cianmacandeisigh/dev/hmgcc<br/>Standalone HMGCC Co-Creation & National-Security Platform<br/>(Counterfeit Phone X-Ray · Wargaming Audio · 4GB Analyst · 18 Stacks · 5 Plans)"]

  G1 -->|"Tangent Fork #1<br/>(Shared dlt/BAML/CocoIndex/Bonneagar)"| G2
  G2 -->|"Tangent Fork #2<br/>(Promoted to Standalone Top-Level Repo)"| G3
```

1. **Why Fork Into a Dedicated Standalone Repository (`/Users/cianmacandeisigh/dev/hmgcc`):**
   - **Cranfield / HMGCC Handover Clarity:** HMGCC Co-Creation deliverables (`78b7c162`, `4b8684bb`, `a176bba9`) require handing over a clean, auditable dependency tree (`2df27754` Q60) and royalty-free deliverable modules without pulling in unrelated educational MMO (`sruth/tuatha`), Celtic linguistics (`sruth/ciancheiltis`), civil-litigation (`sruth/ciandlithe`), or political-party campaign pipelines.
   - **ADR-004 Option C Licence Hygiene:** Cleanly separates permissive **`Apache-2.0` / `BSD-3-Clause` / `CC-BY-4.0` HMGCC Co-Creation deliverable modules & synthetic X-ray datasets** (`deliverable_to_hmgcc=True`) alongside British-Isles public-sector OSINT governance (`LICENSE.md`).
   - **Zero Cross-Repo Coupling:** All imports resolve natively against `/Users/cianmacandeisigh/dev/hmgcc` (`meaisinfhoghlaim.*`, `dlt_sources.*`, `cocoindex_flows.*`, `orchestration.*`, `motherduck.*`, `agents.*`, `hmgcc_platform.*` + backward-compatible `cianfhoghlaim.*` package shims in `packages/*/src`).

---

## 2. Complete Directory-by-Directory & Domain-by-Domain Feature Parity Matrix

Every root and nested directory of `/Users/cianmacandeisigh/dev/cianfhoghlaim` and `sruth/cianchosaint/` was audited and classified as **Promoted & Refactored**, **Wholesale-Ported (HMGCC-Scoped)**, or **Intentionally Excluded (Out-of-Domain)**:

| Source Path in `cianfhoghlaim` / `sruth/cianchosaint` | Classification | Target Standalone Path in `/Users/cianmacandeisigh/dev/hmgcc` | Refactoring & Upgrade Summary |
|:--|:--|:--|:--|
| `README.md`, `GEMINI.md`, `AGENTS.md`, `LICENSE.md`, `.gitignore`, `.infisical.env` | **Promoted & Refactored** | `/Users/cianmacandeisigh/dev/hmgcc/{README,GEMINI,AGENTS,LICENSE}.md`, `.gitignore`, `.infisical.env` | HMGCC-native routing, 3-tier AI policy + local Gemma 4 `:8888` air-gap rule, `infisical://dev-baile/hmgcc/...` URIs, ADR-004 Option C Apache-2.0 deliverable boundary, strict gitignore of `stedding` & `hmgcc_corpus_raw`. |
| `pyproject.toml`, `package.json`, `turbo.json`, `biome.json`, `mise.toml`, `.github/workflows/` | **Promoted & Refactored** | Root `pyproject.toml`, `package.json`, `turbo.json`, `biome.json`, `mise.toml`, `.github/workflows/ci.yaml` | Standalone `pytest` `pythonpath` covering root + 8 `packages/*/src`, Ruff linting, HMGCC `mise` tasks (`poc:demo`, `poc:workbench`, `trl:assess`, `lint:license`, `lint:baml`, `openspec:validate`, `verify:all`), and offline CI workflow. |
| `.agents/skills/*`, `.agents/agents/*`, `.gemini/`, `.cocoindex_code/` | **Wholesale-Ported + Extended** | `.agents/skills/*` (~28 core skills + **new `hmgcc-cocreation/SKILL.md`**), `.agents/agents/*`, `.gemini/mcp_config.template.json`, `.cocoindex_code/` | Retains core data/BAML/CocoIndex/Dagster/DuckLake/LanceDB/Marimo/ADK/Pangolin/Komodo/Secrets/OpenSpec/Bombadil skills refactored for `/Users/cianmacandeisigh/dev/hmgcc` + dedicated HMGCC Co-Creation master skill. |
| `packages/{model-registry,dlt-common,agui-bridge,observability,theming,fleet,oss-browser,codeolas}` | **Wholesale-Ported + Dual-Shim** | `packages/{model-registry,dlt-common,agui-bridge,observability,theming,fleet,oss-browser,codeolas}/` | Exposes clean `hmgcc_platform.*` namespaces + `cianfhoghlaim.*` compatibility shims; `packages/codeolas/catalog/` validates `hmgcc_cocreation.yaml` + core AI/infra catalogs with `0` errors. |
| `packages/{civic-resolver,web3-credentials}` | **Intentionally Excluded** | *(Omitted)* | Education/Web3 certificate & civic-constituency packages not relevant to HMGCC hardware/audio/analyst challenges (`2df27754` Q60 minimal auditable dependency tree). |
| `sruth/cianchosaint/meaisinfhoghlaim/hmgcc_poc/` | **Promoted & Upgraded** | `meaisinfhoghlaim/hmgcc_poc/` | Beer-Lambert polychromatic X-ray synth (12 models / 5 OEMs), 4-class procedural threat mutator, Macro-Topological Verifier, Zone-B `airgap_inference.py`, upgraded with **NEMA `DICOS (.dcs)` codec** alongside `.hif`, `.jpg`, `.tiff`, `.bmp`, `.png`. |
| *(New Phase 2 Module for `a176bba9`)* | **New Capability** | `meaisinfhoghlaim/wargaming_audio/` | Wired-only 18-simultaneous-speaker / 60-player diarization, MoD acronym normaliser, confidence scorer, deterministic PII redactor, NL transcript search, and valid OpenDocument Text (`.odt`) ZIP/XML exporter. |
| `meaisinfhoghlaim/{models,ocr,evaluation}/` | **Promoted & Refactored** | `meaisinfhoghlaim/{models/model_registry.py,ocr/,evaluation/}` | 3-tier `MODEL_REGISTRY` (Gemini 4 -> Vertex -> local Unsloth Gemma 4 `:8888` + vision/OCR/audio entries), offline multi-backend schematic/manifest OCR router, and IoU/precision/recall/RAGAS evaluators. |
| `baml_src/clients.baml` + `baml_src/sruth/cianchosaint/processing/*.baml` | **Promoted & Expanded** | `baml_src/{clients,generators,hardware_forensics,cocreation_challenges,trl_assessment,wargaming_audio,smart_assistant,oss_governance}.baml` | Full standalone BAML contract suite covering all 3 official HMGCC challenges, UKRI TRL 1–9 assessments, and UKIC OSS compliance cards (`baml-cli check` clean). |
| `dlt_sources/{common,_cross,british_isles/hmgcc}` + `sruth/cianchosaint/dlt_sources/{hardware_forensics,cianchosaint,road_safety}` | **Promoted & Refactored** | `dlt_sources/{common,_shared,_cross,hmgcc,hardware_forensics,defence,cyber_oversight,geospatial_forensics}/` | Standalone DLT suite with `osint_allowlist.yaml`, `USE_LOCAL_SCRAPES`, 4-challenge catalog, 12-model phone ontology (`deliverable_to_hmgcc` gate), UK MoD/Dstl/jHub/Cranfield/JSP/JDP defence sources, NCSC/ISC/IPCO/IPT oversight, and zero-PII `H3_HEXAGON` corridor risk scoring. |
| `cocoindex_flows/{_shared,infrastructure,british_isles/hmgcc}` | **Promoted & Expanded** | `cocoindex_flows/{_shared/_lifespan.py,infrastructure/codebase_indexing.py,hmgcc/flows.py}` | CocoIndex `1.4.0` compliant flows (`google/embeddinggemma-2` `768-d` + FTS hybrid RRF) indexing challenge briefs, hardware-forensics ontologies, research corpus, and defence/cyber OSINT. |
| `orchestration/` (5-layer Dagster asset tree) | **Promoted & Refactored** | `orchestration/{definitions.py,defs/{0_foundation,1_ingestion,2_extraction,3_indexing,4_analytics,5_agent_ops}/}` | Clean standalone 5-stage Dagster 1.13+ asset graph (`DLT -> Physics/BAML -> CocoIndex/LanceDB -> DuckLake/Gaffer -> Bailo/Stroom/@asset_checks` + change-detection sensor). |
| `motherduck/` | **Promoted & Refactored** | `motherduck/{__init__.py,hardware_forensics_dive.py,cocreation_portfolio_dive.py,geospatial_corridor_dive.py}` | Zone-aware DuckLake/MotherDuck router + 3 federated SQL analytical Dives. |
| `sruth/cianchosaint/agents/cianchosaint/{security.py,tools/hmgcc_integrations.py,*_agent.py}` | **Promoted & Expanded** | `agents/{security.py,tools/hmgcc_integrations.py,fleet/{root,xray_forensics,wargaming_audio,smart_assistant,oss_compliance,osint_defence}_agent.py}` | Fail-closed `ClearanceScope` + HITL gates, all 5 UKIC/GCHQ/NCSC OSS adapters (`Bailo`, `Gaffer`, `Stroom`, `CyberChef`, `Device-Security-Guidance`), and 6-agent grounded HMGCC specialist fleet. |
| `bonneagar/` (99 monorepo stacks) + `bonneagar/stacks/{bailo,gaffer,hmgcc-poc}` | **Curated & Expanded to 18 HMGCC `GOLD_STANDARD` Stacks** | `bonneagar/{GOLD_STANDARD.md,iac,pangolin,komodo,locket-shim,stacks/{hmgcc-poc,hmgcc-web,hmgcc-dagster,bailo,gaffer,stroom,cyberchef,lakehouse,litellm,unsloth-serve,docling-serve,crawl4ai,langfuse,infisical,komodo,pangolin,paseo,adk-web}}/` + `scripts/devops/` | Adds **brand-new `stroom`, `cyberchef`, `hmgcc-web`, and `hmgcc-dagster` `GOLD_STANDARD` stacks**, 4-tier self-hosted Pulumi (`file://` / Garage S3), `compose.airgap.yaml` `internal: true` overlays, and `package-airgap-bundle.sh`. |
| `web/` + `notebooks/hmgcc_cocreation_poc_workbench.py` | **Promoted & Expanded** | `web/{packages/ic-ui-theme,hono-api,apps/hmgcc-console}/` + `notebooks/{00_hmgcc_control_panel,01_counterfeit_phone_xray_workbench,02_hmgcc_multi_challenge_atlas}.py` | Full UKIC `ic-ui-kit` React/Vite console + Bombadil `.ltl.ts` UI invariants + Hono AG-UI SSE API + 3 PEP-723 reactive Marimo workbenches. |
| `sruth/cianchosaint/docs/hmgcc-cocreation/` + `sruth/cianchosaint/docs/*` + `openspec/` | **Promoted & Expanded** | `docs/{README.md,bid/,corpus/,adjacent-research/,plans/}` + `openspec/{project.md,AGENTS.md,ACTIVE_ROADMAP.md,specs/*,changes/*}` | 5 corpus syntheses, 6 adjacent-research guides, 6 Jan 14 / Feb 4 bid & TRL docs, **5 Future Best Plans (`PLAN-01..05`)**, and 6 strict-validated OpenSpec v2.3 changes. |
| `sruth/{tuatha,ciancheiltis,ciandlithe,gemini_hackathon}`, BIEP LC school pipelines, political-party campaign scrapers | **Intentionally Excluded** | *(Remain untouched in `/Users/cianmacandeisigh/dev/cianfhoghlaim`)* | Non-HMGCC verticals excluded to keep `/Users/cianmacandeisigh/dev/hmgcc` 100% focused, sovereign, and audit-ready for HMGCC / Dstl / jHub / Cranfield evaluators. |
| `/Users/cianmacandeisigh/dev/stedding/` & `/Users/cianmacandeisigh/dev/leabharlann/` | **Read-Only External Boundary** | Gitignored symlinks `stedding` & `hmgcc_corpus_raw` (`private: true` in Códeolas) | Zero raw vault files, GGUF weights, or generated demo artefacts are ever tracked in Git (`assert_safe_output_dir()` fail-closed). |

---

## 3. Adaptation of the Knowledge-Sync & Verification Gates in `/Users/cianmacandeisigh/dev/hmgcc`

Every engineering change in the standalone repository is gated by seven deterministic offline checks (`mise run verify:all`):

1. **Standalone Import Isolation Gate:** Zero imports referencing `sruth.cianchosaint` or `/Users/cianmacandeisigh/dev/cianfhoghlaim`.
2. **Pytest Functional & Security Gate:** Full offline test suite across `tests/{meaisinfhoghlaim,data_and_agents,workbench_and_web}/` verifying Beer-Lambert monotonicity, 4-class anomaly recall, `.HIF`/`.DCS`/`TIFF`/`BMP`/`JPEG`/`PNG` round-trip, 18-speaker `.odt` wargaming export, `deliverable_to_hmgcc` IP firewall, `PrivacyBoundaryError` H3 guard, and `ClearanceViolationError` zero-egress air-gap enforcement.
3. **BAML, CocoIndex & OSINT Licence Gate:** `baml-cli check --from baml_src`, `scripts/cli/lint_baml_frontmatter.py`, `scripts/cli/cocoindex_api_scan.py`, and `scripts/cli/lint_license.py` (`0` violations).
4. **OpenSpec v2.3 & UKRI TRL Gate:** `openspec validate <change-id> --strict` across all 6 changes + `scripts/cli/trl_assess.py`.
5. **Marimo & End-to-End Demo Gate:** `marimo check notebooks/0*.py` + `scripts/cli/run_hmgcc_poc_demo.py --output-dir /Users/cianmacandeisigh/dev/stedding/hmgcc_repo_poc_artifacts --json`.
6. **18-Stack Bonneagar IaC Gate:** `scripts/devops/stack-doctor.sh --check-grammar --json`, `hmgcc-stack-lint.ts`, `remediate-sidecars.py --check`, `preflight-blueprint.py`, and `docker compose config --quiet` (`0` nested `${A:-${B}}` placeholders, `0` errors, `0` warnings).
7. **Markdown Link & Git Vault Hygiene Gate:** `0` broken relative Markdown links across `docs/`, `openspec/`, `bonneagar/`, and `.agents/`; `0` raw `stedding/` or `leabharlann/` files tracked in `git status`.
