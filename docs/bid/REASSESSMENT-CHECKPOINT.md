# Reassessment Checkpoint Scorecard — Stages 0–4 Complete (`78b7c162`)

> **Decision Gate:** Before expanding into heavy 3D cone-beam CT (`SimpleGVXR` C++/OpenGL), multi-challenge demos (Wargaming Audio / Smart Assistant), or deploying the full 18-stack Bonneagar Docker fleet, review these verified empirical results from Stages 0–4 inside `/Users/cianmacandeisigh/dev/hmgcc`.

---

## 1. Verified Empirical Results Across Stages 0–4

| Capability Stage | Verification Command | Verified Result | Status |
| :--- | :--- | :--- | :---: |
| **Stage 0 — Standalone Dev Env** | `mise run bootstrap` (`bootstrap_dev_env.py --strict`) | Standalone `.venv` (`293` pkgs), `node_modules` (`444` pkgs), Python + TS `baml_client` generated (`28` files), `stedding/` dirs writable | **PASS** |
| **Stage 1 — Royalty-Free Dataset Sourcing** | `fetch_royalty_free_datasets.py --profile curated` + `lint_license.py` | `28` SHA-256 verified `deliverable_to_hmgcc=True` artifacts (`0` `CC BY-NC` contamination), `10` ready-to-upload `.dcs`/`.hif`/`.tiff`/`.bmp`/`.jpg`/`.png` files, `0` allowlist violations | **PASS** |
| **Stage 2 — Persistent Lakehouse Hydration** | `hydrate_lakehouse.py --verify` | Persisted `stedding/hmgcc_lakehouse/hmgcc.duckdb` (`10.2 MB`, `14` tables, `166` rows, `0` failed DLT jobs) + persisted LanceDB (`xray_reference_signatures` `12` + `hmgcc_knowledge_chunks` `32` + BM25 FTS) | **PASS** |
| **Stage 3 — Blind Sim2Real Holdout & 15th-Model Onboarding** | `run_holdout_evaluation.py --assert-gates` | `36`-scan cluttered holdout (`12` models / `5` OEMs): **`100.0%` make/model accuracy** (`>80%` HMGCC desirable), **`92.3%` precision**, **`100.0%` recall**, **`F1 = 0.960`** (`TP=24, TN=10, FP=2, FN=0`), **`33.3 ms/scan`**, **6/6 upload formats** matched, **Q83 occlusion deferral** passed, **`oneplus_nord_4_odm` 15th model onboarded & verified in `75.6 ms`** | **PASS** |
| **Stage 4 — Live File-Upload Web & API Stack** | `pytest tests/workbench_and_web/test_live_api_and_hydration.py` + `vite build` | Live FastAPI (`:8789`) + Hono AG-UI (`:8788`) + UKIC React Console (`:3088`, built in `334 ms`) with real multipart `.dcs`/`.hif`/raster uploads, 4-panel base64 PNG overlays, Gaffer graph, Stroom `OFFICIAL` JSONL, and live zero-code 15th-model button | **PASS** |

---

## 2. Honest Engineering Gaps Identified at Checkpoint (What to Reassess Next)

1. **Clutter False-Positive Rate (`FP = 2 / 12 = 16.7%`)**: Calibration is now tightened (`ECE = 0.0161 < 0.02`, 6-format upload confidence `93.1%–93.2%`), while 2 of 12 cluttered genuine scans still trigger when simulated clutter wires overlap the interior chassis. Adding a multi-scale dual-energy wire-clutter suppressor will push cluttered FPR below `5%`.
2. **Real Physical X-Ray Images (`COMPASS-XP` Full Zip & `FICS-PCB` Real Radiographs)**: Curated mode acquired Zenodo record metadata + calibrated clutter tiles without downloading the `5.9 GB` raw `COMPASS-XP` zip yet. Running `fetch_royalty_free_datasets.py --profile full` (or downloading a single `COMPASS-XP` dual-energy subset zip) will give real scanner PNGs directly inside the UI sample gallery.
3. **Live Local Unsloth Gemma 4 (`:8888`) Narrative Demo**: Currently `:8888` is stopped on this machine, so `server.py` cleanly uses the deterministic offline BAML narrative fallback. Starting Unsloth Studio Gemma 4 (`gemma-4-e4b`) locally will immediately light up live local VLM explanations with zero code changes.
4. **Submission Polish**: Export `docs/bid/STAGE1-JAN14-PITCH.md` (Variant A 1-page PDF or Variant B 1-slide PDF) + 1-page excluded Technical Capability Profile with a live screenshot from `http://127.0.0.1:3088`, and send the pre-5-January clarification email in [`SOLO-APPLICANT-PRE-BID-PLAYBOOK.md`](SOLO-APPLICANT-PRE-BID-PLAYBOOK.md).

---

## 3. Next-Phase Options (Choose After Reassessment)

- **Option A — Tighten Sim2Real Precision (`FPR < 5%`, `ECE < 0.05`) + Full `COMPASS-XP` Raw Scan Ingestion** (highest technical ROI for Stage 2 & Pitch Day).
- **Option B — Capture Live Demo Screenshots & Export Submission-Ready 1-Page / 1-Slide Stage 1 PDF** (highest immediate ROI for the **14 January 2027** portal upload).
- **Option C — Install Optional `SimpleGVXR` (`gVirtualXRay`) & Build 3D `.STL` Cone-Beam Projections** (for Sprint 1 / 3D CT differentiation).
- **Option D — Package Disconnected Ubuntu Air-Gap Container Tarball (`mise run airgap:bundle`)** (for live sponsor handover verification).
