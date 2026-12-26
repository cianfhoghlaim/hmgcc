# HMGCC Sovereign Assurance Platform — Agent Operational Guide (`AGENTS.md`)

> Operational companion to [`GEMINI.md`](GEMINI.md) (kept `< 24 KB` for zero-truncation loading in Google Antigravity and Paseo worktrees).

## 1. Priority Skills & Troubleshooter Subagents

| Skill / Agent | Path | When to load |
| :--- | :--- | :--- |
| **`hmgcc-cocreation` (Master Skill)** | [`.agents/skills/hmgcc-cocreation/SKILL.md`](.agents/skills/hmgcc-cocreation/SKILL.md) | **Load first** for any PHOTON-TOPO X-ray, Wargaming `.odt` audio, 4GB-VRAM Smart Assistant, Bailo/Gaffer/Stroom/CyberChef/IC-UI-Kit/NCSC adapter, TRL/IP firewall, or Five Future Plans task |
| **`centralized-registry`** | [`.agents/skills/centralized-registry/SKILL.md`](.agents/skills/centralized-registry/SKILL.md) | 3-tier `MODEL_REGISTRY` (`hmgcc_platform.model_registry`) + BAML client routing + offline Gemma 4 profiles |
| **`baml` & `cocoindex`** | [`.agents/skills/baml/SKILL.md`](.agents/skills/baml/SKILL.md) · [`.agents/skills/cocoindex/SKILL.md`](.agents/skills/cocoindex/SKILL.md) | Typed BAML schemas (`baml_src/`) and CocoIndex 1.4 incremental hybrid vector/FTS indexing (`cocoindex_flows/`) |
| **`dlt`, `dagster`, `ducklake`, `lancedb`** | [`.agents/skills/dlt/SKILL.md`](.agents/skills/dlt/SKILL.md) · [`.agents/skills/dagster/SKILL.md`](.agents/skills/dagster/SKILL.md) · [`.agents/skills/ducklake/SKILL.md`](.agents/skills/ducklake/SKILL.md) · [`.agents/skills/lancedb/SKILL.md`](.agents/skills/lancedb/SKILL.md) | 5-stage offline-first DLT → Dagster 1.13+ → DuckLake 1.0 / LanceDB v2.2 Blob V2 lakehouse pipelines |
| **`marimo`, `tanstack-start`, `copilotkit`, `bombadil-ui-testing`** | [`.agents/skills/marimo/SKILL.md`](.agents/skills/marimo/SKILL.md) · [`.agents/skills/tanstack-start/SKILL.md`](.agents/skills/tanstack-start/SKILL.md) · [`.agents/skills/copilotkit/SKILL.md`](.agents/skills/copilotkit/SKILL.md) · [`.agents/skills/bombadil-ui-testing/SKILL.md`](.agents/skills/bombadil-ui-testing/SKILL.md) | UKIC `ic-ui-kit` reactive Marimo workbenches, Vite/React Analyst Console, Hono AG-UI 1.0 SSE API, and Bombadil LTL UI invariants |
| **`stacks-sync`, `pangolin`, `komodo`, `garage`, `secrets-management`** | [`.agents/skills/stacks-sync/SKILL.md`](.agents/skills/stacks-sync/SKILL.md) · [`.agents/skills/pangolin/SKILL.md`](.agents/skills/pangolin/SKILL.md) · [`.agents/skills/komodo/SKILL.md`](.agents/skills/komodo/SKILL.md) · [`.agents/skills/garage/SKILL.md`](.agents/skills/garage/SKILL.md) · [`.agents/skills/secrets-management/SKILL.md`](.agents/skills/secrets-management/SKILL.md) | 18-stack 6-file `GOLD_STANDARD` + `compose.airgap.yaml` fleet, Komodo v2, Pangolin EE 1.28.3, Garage S3, and Infisical/Locket `tmpfs` secrets |
| **`openspec`, `codeolas`, `ccc`, `unsloth`, `paseo`** | [`.agents/skills/openspec/SKILL.md`](.agents/skills/openspec/SKILL.md) · [`.agents/skills/codeolas/SKILL.md`](.agents/skills/codeolas/SKILL.md) · [`.agents/skills/ccc/SKILL.md`](.agents/skills/ccc/SKILL.md) · [`.agents/skills/unsloth/SKILL.md`](.agents/skills/unsloth/SKILL.md) · [`.agents/skills/paseo/SKILL.md`](.agents/skills/paseo/SKILL.md) | OpenSpec v2.3 `--strict` governance, Códeolas upstream catalog, semantic code search, Unsloth Gemma 4 `:8888`, and Paseo `agy acp` |
| **Domain Troubleshooters** | [`.agents/agents/data-pipeline-troubleshooter.md`](.agents/agents/data-pipeline-troubleshooter.md) · [`.agents/agents/web-ui-verifier.md`](.agents/agents/web-ui-verifier.md) · [`.agents/agents/infra-pangolin-verifier.md`](.agents/agents/infra-pangolin-verifier.md) | Dedicated diagnostic subagents for 5-stage data pipelines, UKIC UI/Bombadil checks, and Bonneagar/Pangolin air-gap verification |

## 2. Canonical `mise` & Verification Commands

```bash
# Omnibus & domain verification gates (100% offline-capable)
mise run verify:all               # Full end-to-end verification (core + data + ml + agents + web + devops + trl + openspec + poc:demo)
mise run core                     # Ruff lint + Códeolas catalog validation + full pytest suite
mise run data                     # OSINT licence lint + BAML check + CocoIndex 1.4 scan + 5-layer Dagster Definitions load
mise run ml                       # Physics X-Ray, DICOS+.HIF+raster codecs, 18-speaker Wargaming .odt, OCR & MODEL_REGISTRY tests
mise run agents                   # ClearanceScope RBAC/HITL + Bailo/Gaffer/Stroom/CyberChef/NCSC + specialist agent fleet tests
mise run web                      # marimo check across all 3 UKIC notebooks + Hono/Console/workbench tests
mise run devops                   # stack-doctor.sh + hmgcc-stack-lint.ts + remediate-sidecars.py + preflight-blueprint.py across 18 stacks

# HMGCC Co-Creation PoC, TRL, Licence & OpenSpec entrypoints
mise run poc:demo                 # Run deterministic E2E benchmark -> ../stedding/hmgcc_poc_artifacts/
mise run poc:workbench            # Launch interactive 5-tab UKIC ic-ui-kit Counterfeit Phone Finder Marimo workbench
mise run trl:assess               # Validate UKRI/STFC TRL 4 -> TRL 7 progression & ADR-004 Option C evidence
mise run lint:license             # Enforce osint_allowlist.yaml + deliverable_to_hmgcc dataset provenance firewall
mise run lint:baml                # baml-cli check --from baml_src + frontmatter lint
mise run codeolas:validate        # Validate packages/codeolas/catalog/*.yaml (0 errors)
mise run openspec:validate        # Run `openspec validate <id> --strict` across all 6 changes
mise run airgap:bundle            # Build disconnected HMGCC sponsor handover archive via package-airgap-bundle.sh
```

## 3. Standalone Monorepo Topology

| Surface | Path | Governing Contract |
| :--- | :--- | :--- |
| **Bid, Five Future Plans, Corpus & Adjacent Research** | [`docs/`](docs/README.md) (`docs/{bid,plans,corpus,adjacent-research}/`) | Jan 14 Stage 1 pitch, Feb 4 Stage 2 12-week spec, 5 Future Best Plans (`PLAN-01`..`PLAN-05`), 18-artefact corpus synthesis, parity audit |
| **OpenSpec v2.3 Specs & 6 Validated Changes** | [`openspec/`](openspec/ACTIVE_ROADMAP.md) (`openspec/{specs,changes}/`) | `openspec validate <id> --strict` must exit `0` with zero weak modal verbs |
| **Shared Python Workspace Packages (`hmgcc_platform.*` + `cianfhoghlaim.*` shims)** | `packages/{model-registry,dlt-common,agui-bridge,observability,theming,fleet,oss-browser,codeolas}/` | PEP 420 namespace packages; `codeolas` tracks UKIC/GCHQ OSS & AI/Infra catalogs |
| **Condensed PoC Engines (X-Ray + Wargaming Audio + OCR + Models)** | `meaisinfhoghlaim/{hmgcc_poc,wargaming_audio,ocr,evaluation,models}/` | `Apache-2.0` Zone 1 deliverable; `< 5 s` deterministic offline execution; zero cloud egress |
| **Typed BAML v0.226+ Extraction & Assessment Schemas** | `baml_src/` | Validated via `baml-cli check --from baml_src` using canonical `client Primary` |
| **5-Stage Data Lakehouse (`dlt` + CocoIndex 1.4 + Dagster 1.13+ + MotherDuck)** | `{dlt_sources,cocoindex_flows,orchestration,motherduck}/` | `USE_LOCAL_SCRAPES=true`; `deliverable_to_hmgcc` firewall; H3-only `PrivacyBoundaryError` |
| **Security Guards, UKIC/GCHQ OSS Adapters & Specialist Agent Fleet** | `agents/{security.py,tools/hmgcc_integrations.py,fleet/}` | Fail-closed `ClearanceScope`, HITL CyberChef/Stroom gating, calibrated abstention |
| **UKIC Web Console, Hono AG-UI API & 3 Reactive Marimo Workbenches** | `web/{packages/ic-ui-theme,hono-api,apps/hmgcc-console}/` · `notebooks/` | `UK OFFICIAL` banners (`#2b71c7`), `@ukic/react` tokens, Bombadil LTL specs |
| **18-Stack Bonneagar Enclave & Air-Gap Packager** | `bonneagar/{iac,stacks,komodo,pangolin,locket-shim}/` · `scripts/devops/` | 6-file `GOLD_STANDARD` + `compose.airgap.yaml` (`internal: true`); self-hosted Pulumi state |
| **Verification Suites & Standalone Linters** | `tests/{meaisinfhoghlaim,data_and_agents,workbench_and_web}/` · `scripts/cli/` | 100% standalone `pytest` suite (`[tool.pytest.ini_options] pythonpath`) |
| **Gitignored Local State & Raw HMGCC Vault Symlinks** | `./stedding` · `./hmgcc_corpus_raw` | Explicitly blocked in [`.gitignore`](.gitignore); **never** tracked or sent to cloud APIs |

## 4. Non-Negotiable Safety & Security Invariants

1. **Zero Cloud Egress in Air-Gap Mode**: When `CLEARANCE_SCOPE` is `internal` or `restricted` (the default), external HTTP/HTTPS LLM endpoints raise `ClearanceViolationError` fail-closed. Only local `:8888` Unsloth Gemma 4 or deterministic offline verifiers execute.
2. **Dataset IP Firewall (`deliverable_to_hmgcc`)**: `NonDeliverableDatasetError` blocks any `CC BY-NC` / research-only dataset (`HiXray`, `PIDray`, `PIXray`, `SIXray`, `LDXray`, `ALERT CT`, `Glimpse`) from training exports or Bailo Data Card v2 handover bundles.
3. **Repo Output Hygiene**: `assert_safe_output_dir()` refuses to write generated scans, `.odt` transcripts, or JSON bundles inside `/Users/cianmacandeisigh/dev/hmgcc`; always target `/Users/cianmacandeisigh/dev/stedding/hmgcc_poc_artifacts/` or `pytest` `tmp_path`.
4. **Zero Nested Interpolation in Bonneagar**: Never write nested `${A:-${B}}` in `pangolin.yaml`, `blueprint.yaml`, or `compose*.yaml`; use flat `${PANGOLIN_OCI_SITE_NICE_ID}` / `${PANGOLIN_SITE_NICE_ID}` variables.
