---
name: hmgcc-cocreation
description: Master engineering, governance, and architecture skill for the standalone HMGCC Co-Creation Sovereign Assurance Platform (`/Users/cianmacandeisigh/dev/hmgcc`). Load whenever working on Counterfeit Phone Finder (PHOTON-TOPO Beer-Lambert X-ray synthesis, 4-class implant threat-mutator, Macro-Topological X-Ray Verifier, `.HIF` / NEMA `DICOS .dcs` / raster codecs), Wired-Only 18-Speaker Defence Wargaming Audio & `.odt` AAR export (`a176bba9`), Zero-Egress 4-8 GB VRAM Grounded Security Researcher Workstation (`4b8684bb` / `2df27754`), UKIC/GCHQ/NCSC OSS adapters (Bailo v2, Gaffer v2.3, Stroom OFFICIAL v4.2, CyberChef HITL, IC UI Kit, Device Security Guidance), ADR-004 Option C `Apache-2.0` + `deliverable_to_hmgcc` IP firewall, UKRI/STFC TRL 1-9 assessment, 18-stack air-gapped Bonneagar enclaves, or the Five Future Best Plans (`PLAN-01`..`PLAN-05`).
---

# HMGCC Co-Creation Sovereign Assurance Platform — Master Skill

## 1. Mission & Challenge Portfolio

This standalone monorepo (`/Users/cianmacandeisigh/dev/hmgcc`) powers our **His Majesty's Government Communications Centre (HMGCC) + Dstl Co-Creation** engineering submissions (contracted via **Cranfield University**) and our dual-use sovereign hardware/AI assurance product line:

1. **Primary Jan 14 / Feb 4 Bid — *Challenge: Counterfeit phone finder* (`78b7c162`, `UK OFFICIAL`)**:
   - **Stage 1 Deadline**: Thursday **14 January 2027** (`<= 1 page OR 1 slide`, Desirability rubric) — [`docs/bid/STAGE1-JAN14-PITCH.md`](../../../docs/bid/STAGE1-JAN14-PITCH.md).
   - **Stage 2 Deadline**: Thursday **4 February 2027** (`<= 6 pages OR 6 slides`, `£60,000 ex-VAT` firm-price 12-week delivery starting **19 March 2027**) — [`docs/bid/STAGE2-12-WEEK-SPECIFICATION.md`](../../../docs/bid/STAGE2-12-WEEK-SPECIFICATION.md).
   - **Core Engine (`PHOTON-TOPO`)**: `meaisinfhoghlaim/hmgcc_poc/` — polychromatic Beer-Lambert forward X-ray projection (`I = I0 * exp(-sum(mu(E, Z) * t))`), 4-class procedural implant & counterfeit mutator (miniature RF BLE/Wi-Fi tap, optical LED/laser emitter, counterfeit BMS/downgraded security silicon, reworked BGA interposer shim), Macro-Topological X-Ray Verifier, and multi-manufacturer scanner codecs (`.dcs` NEMA DICOS, `.hif` Smiths, `.tiff`, `.bmp`, `.jpg`, `.png`).
2. **Adjacent Challenge `a176bba9` — *Defence wargaming audio capture & diarization***:
   - Wired-only offline multi-speaker diarization (`>= 18` concurrent speakers / `60`-player roster), MoD acronym normalizer, PII redactor, natural-language AAR query, and OpenDocument Text (`.odt` ZIP/XML) exporter in `meaisinfhoghlaim/wargaming_audio/`.
3. **Adjacent Challenge `4b8684bb` / `2df27754` (114 Q&A) — *Smart personal assistant for security researchers***:
   - Zero-egress `4–8 GB VRAM` local Unsloth Gemma 4 E4B workstation with CocoIndex 1.4 incremental local folder indexing into DuckLake 1.0 + LanceDB v2.2 hybrid RRF and calibrated uncertainty abstention (`agents/fleet/smart_assistant_agent.py`).
4. **Five Future Best Plans (`2027–2028`)**:
   - Full technical, commercial, and TRL 4 → TRL 8 roadmaps in [`docs/plans/00-FIVE-FUTURE-BEST-PLANS-MASTER-STRATEGY.md`](../../../docs/plans/00-FIVE-FUTURE-BEST-PLANS-MASTER-STRATEGY.md) (`PLAN-01` 3D CBCT Border Pilot through `PLAN-05` Sovereign Enclave Appliance).

---

## 2. Six UKIC / GCHQ / MI6 / NCSC Open-Source Integrations

Every PoC execution and 5-stage Dagster run produces standards-compliant UKIC handover artefacts via `agents/tools/hmgcc_integrations.py` and dedicated Bonneagar stacks under `bonneagar/stacks/`:

| UKIC Upstream Project | Licence | Adapter & Stack Surface | Contract Output |
| :--- | :--- | :--- | :--- |
| **GCHQ `Bailo`** (`gchq/Bailo`) | `Apache-2.0` | `agents/tools/hmgcc_integrations.py` · `bonneagar/stacks/bailo/` | Bailo v2 Model Card & Data Card JSON + SHA-256 compliance bundle |
| **GCHQ `Gaffer`** (`gchq/Gaffer`) | `Apache-2.0` | `agents/tools/hmgcc_integrations.py` · `bonneagar/stacks/gaffer/` | `uk.gov.gchq.gaffer.data.element.{Entity,Edge}` PCB & supply-chain topology JSON |
| **GCHQ `Stroom`** (`gchq/stroom`) | `Apache-2.0` | `agents/tools/hmgcc_integrations.py` · `bonneagar/stacks/stroom/` | `event-logging:v4.2` JSONL with `Classification="OFFICIAL"` & HITL audit checkpoints |
| **GCHQ `CyberChef`** (`gchq/CyberChef`) | `Apache-2.0` | `agents/tools/hmgcc_integrations.py` · `bonneagar/stacks/cyberchef/` | Deterministic offline TLV/EDID/hex/entropy recipes gated by `requires_hitl_confirmation=True` |
| **MI6 / UKIC `ic-ui-kit`** (`mi6/ic-ui-kit`) | `MIT` / `OGL-3.0` | `web/packages/ic-ui-theme/` · `web/apps/hmgcc-console/` · `notebooks/` | Accessible `UK OFFICIAL` protective marking banners (`#2b71c7`) & high-contrast status tokens |
| **NCSC `Device-Security-Guidance`** | `Apache-2.0` | `agents/tools/hmgcc_integrations.py` · `compose.airgap.yaml` | 8-control air-gapped & wired-only workstation compliance scorecard (`complianceScore=1.0`) |

---

## 3. Non-Negotiable Governance & Safety Invariants

1. **Zero Cloud Egress (`ClearanceScope`)**:
   - In `internal` or `restricted` clearance mode (`HMGCC_OFFLINE_MODE=true`), all cloud URLs raise `ClearanceViolationError` fail-closed.
   - Local VLM/LLM calls target `UNSLOTH_BASE_URL=http://localhost:8888/v1` (Unsloth Studio Gemma 4 `E4B` / `26B-A4B`, `Apache-2.0`) and fall back deterministically when `:8888` is offline.
2. **ADR-004 Option C & Dataset Provenance Firewall (`deliverable_to_hmgcc`)**:
   - Zone 1 deliverable software is `Apache-2.0` + perpetual non-exclusive royalty-free UK Crown / Cranfield University grant ([`LICENSE.md`](../../../LICENSE.md)).
   - Zone 2 deliverable datasets MUST satisfy `deliverable_to_hmgcc == True` (`NonDeliverableDatasetError` blocks `CC BY-NC` / academic-only sets such as `HiXray`, `PIDray`, `PIXray`, `SIXray`, `LDXray`, `ALERT CT`, `Glimpse Battery CT`).
   - All OSINT ingestion URLs in `dlt_sources/` MUST pass `scripts/cli/lint_license.py` against `osint_allowlist.yaml`.
3. **Zero-PII H3 Geospatial Forensics**:
   - Corridor/freight spatial risk pipelines (`dlt_sources/geospatial_forensics/`) aggregate strictly at Uber H3 hex resolution and raise `PrivacyBoundaryError` on any raw coordinate, plate, or personal identifier.
4. **Repository Output & Stedding Hygiene**:
   - `./stedding` and `./hmgcc_corpus_raw` are gitignored symlinks. Never modify, commit, or upload raw `stedding/` files.
   - Runtime demo artefacts write strictly outside the repository to `/Users/cianmacandeisigh/dev/stedding/hmgcc_poc_artifacts/` (enforced by `assert_safe_output_dir()`).

---

## 4. Verification Checklist Before Completing Any Change

```bash
mise run core:test          # All pytest suites across tests/ and packages/
mise run data               # lint_license.py + baml-cli check + cocoindex_api_scan.py + Dagster Definitions
mise run trl:assess         # UKRI/STFC TRL 4 -> TRL 7 & ADR-004 Option C audit
mise run web                # marimo check on all 3 UKIC workbenches + web/workbench tests
mise run devops             # 18-stack stack-doctor.sh + hmgcc-stack-lint.ts + sidecars + preflight-blueprint.py
mise run codeolas:validate  # packages/codeolas/catalog/*.yaml (0 errors)
mise run openspec:validate  # openspec validate <id> --strict across all 6 changes
mise run poc:demo           # Deterministic offline E2E benchmark & OSS bundle export
```
