# 07 — Design Choices, Trade-Offs & ADR Decision Matrix

> **Vector Schematic:** [`./assets/06-software-feature-and-plan-matrix.svg`](./assets/06-software-feature-and-plan-matrix.svg) · **Back to:** [`00-INDEX.md`](./00-INDEX.md)

![Five Future Best Plans & Shared Platform Reuse Matrix](./assets/06-software-feature-and-plan-matrix.svg)

---

## 1. Ten Core Architectural Decisions (Why We Chose X Over Y)

| ADR | Chosen Approach | Rejected Alternative | Why We Chose It & Trade-Off |
| :--- | :--- | :--- | :--- |
| **ADR-01** | **Beer-Lambert Physics + CAD Topological Graph Diff** | Pure 2D CNN / YOLO detector | Eliminates manual warehouse curation, handles `<2h` new-phone onboarding (`76 ms` in PoC), and explains anomalies spatially via graph edit distance. Trade-off: requires CAD/FCC dimensional priors (solved via public specs). |
| **ADR-02** | **Strict Royalty-Free Dataset Firewall (`CC BY-4.0`/`BSD-3`/`CC0`)** | Academic baggage datasets (`HiXray`, `PIDray`, `SIXray`) | Cranfield/HMGCC handover mandates a royalty-free internal-use training dataset licence. `NonDeliverableDatasetError` guarantees zero `CC BY-NC` contamination. |
| **ADR-03** | **Persisted DuckDB 1.5 + LanceDB v2.2 (with optional Garage S3)** | Mandatory cloud warehouse or heavy JVM cluster | Single-file ACID crash resilience on air-gapped laptops (Q63) while scaling transparently to S3/Iceberg in Mode A. |
| **ADR-04** | **Option C Surgical `Apache-2.0` Deliverable Carve-Out** | Full relicensing or closed-source lock-in | Grants UK Crown perpetual royalty-free internal-use rights on deliverables while protecting dual-use commercial foreground IP (`PLAN-05`). |
| **ADR-05** | **8 Typed `.baml` Schemas + Local Unsloth Gemma 4 (`:8888`)** | Raw JSON prompts or runtime cloud frontier LLMs | HMGCC Q43 bans public cloud LLMs at runtime; BAML enforces deterministic typed schemas and local Gemma 4 runs air-gapped with zero-dependency fallback. |
| **ADR-06** | **Q83 Heavy-Occlusion Abstention (`OCCLUDED_DEFER_MANUAL_SCAN`)** | Forced top-1 argmax guess on unreadable scans | Directly matches HMGCC Q83: better to request a secondary angle than issue a confident false clearance. |
| **ADR-07** | **CocoIndex 1.4 Provenance-Hashed Incremental Indexing** | Full nightly batch re-embeddings | Only changed records or upgraded schema versions re-embed, enabling fast updates on offline workstations. |
| **ADR-08** | **UKIC `ic-ui-kit` Design System (`#2b71c7` `UK OFFICIAL`)** | Generic consumer SaaS UI kit | Instant analyst familiarity across HMGCC/GCHQ/MI5/MI6 with accessible protective marking headers/footers. |
| **ADR-09** | **Komodo v2 + Pangolin EE + Locket `tmpfs` + Self-Hosted Pulumi** | Portainer/Coolify + Pulumi Cloud + plaintext `.env` | Zero-disk RAM secrets, outbound-only WireGuard ZTNA, declarative GitOps, and zero SaaS state dependency. |
| **ADR-10** | **18-Stack `compose.airgap.yaml` (`internal: true`) + Offline Bundler** | Internet-dependent container pulls on first boot | Meets HMGCC Q72 self-contained first-boot requirement on Ubuntu, Windows 11, or vSphere hosts. |

---

## 2. Software Features vs. HMGCC Challenge Coverage Matrix

| Software Feature | Module Path | `78b7c162` (Phone Finder) | `a176bba9` (Wargaming) | `4b8684bb` (Assistant) | Future Plans |
| :--- | :--- | :---: | :---: | :---: | :---: |
| Dual-Energy X-Ray + $Z_{\text{eff}}$ + 6-Format Codecs | `meaisinfhoghlaim/hmgcc_poc/` | **Primary** | — | — | `PLAN-01`, `PLAN-02` |
| Clutter Debiasing, Graph Diff & Q83 Deferral | `topological_verifier.py` | **Primary** | — | Pattern | `PLAN-01`, `PLAN-04` |
| Live Upload API & Zero-Code Onboarding | `server.py` + `XRayForensicsView.tsx` | **Primary** | — | — | `PLAN-01`, `PLAN-05` |
| 18-Speaker Wired Audio & `.ODT` Exporter | `meaisinfhoghlaim/wargaming_audio/` | — | **Primary** | — | `PLAN-03` |
| 5-Stage Dagster + DuckDB + LanceDB FTS | `orchestration/` + `dlt_sources/` | **Core** | Core | **Primary** | `PLAN-01`..`05` |
| Bailo / Gaffer / Stroom / CyberChef / NCSC | `agents/tools/hmgcc_integrations.py` | **Core** | Core | Core | `PLAN-02`, `PLAN-05` |
| 18 `GOLD_STANDARD` + Air-Gap Stacks | `bonneagar/stacks/*` | **Core** | Core | Core | `PLAN-05` |
