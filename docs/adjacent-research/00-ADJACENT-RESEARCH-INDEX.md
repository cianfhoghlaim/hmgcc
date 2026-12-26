# 00 — Adjacent `cianchosaint` Research & Operational Convergence Index

> **Standalone Repository:** `/Users/cianmacandeisigh/dev/hmgcc` · **Lineage Bookmark:** `cianfhoghlaim` branch `hmgcc/tangent-fork-2026-12-26`
>
> **Purpose:** Documents how the defensive OSINT, hardware/acoustic/spatial forensics, British-Isles source-policy governance, embedded multimodal lakehouse, UKIC agentic web console, and sovereign two-mode deployment subsystems developed in `sruth/cianchosaint` converge into a purpose-built, standalone HMGCC Co-Creation & UK national-security engineering repository.

---

## 1. Adjacent Research Suite Map (`docs/adjacent-research/`)

| Guide | Refactored Source Lineage (`sruth/cianchosaint/docs/`) | Core Architectural Capabilities Brought into `/Users/cianmacandeisigh/dev/hmgcc` | Target Standalone Modules |
|:--|:--|:--|:--|
| **[00-ADJACENT-RESEARCH-INDEX.md](./00-ADJACENT-RESEARCH-INDEX.md)** | `architecture.md`, `HOW-BRITISH-ISLES-INTELLIGENCE-DEFENCE-POLICING-ENTITIES-USE-CIANCHOSAINT.md`, `DEMO-PATHS.md`, `PDF-REFERENCE.md` | Cross-domain convergence architecture connecting HMGCC Co-Creation hardware X-ray screening, Defence wargaming audio, 4 GB VRAM grounded analyst workstations, H3 freight-corridor risk, and UKIC OSS governance. | Whole-repository routing & `docs/plans/PLAN-01..05` |
| **[01-HARDWARE-ACOUSTIC-AND-H3-CORRIDOR-FORENSICS.md](./01-HARDWARE-ACOUSTIC-AND-H3-CORRIDOR-FORENSICS.md)** | `ROAD-RISK-ENGINE.md`, `case-study/plate-to-social-media-statutory-chain-uk-ni-roi.md` | Adapts SI-unit physics engines, structural deck/occlusion masking, fail-closed `H3_HEXAGON` zero-PII spatial risk scoring (`PrivacyBoundaryError`), and 7-stage UK/NI/ROI statutory device-seizure & chain-of-custody guardrails (`PACE 1984`, `RIPA 2000`, `IPA 2016`, *Laser Misuse Act 2018*) to customs freight hubs and device interdiction. | `dlt_sources/geospatial_forensics/`, `meaisinfhoghlaim/{hmgcc_poc,wargaming_audio,ocr}/`, `motherduck/geospatial_corridor_dive.py` |
| **[02-UK-DEFENCE-AND-NATIONAL-SECURITY-OSINT-CATALOGUE.md](./02-UK-DEFENCE-AND-NATIONAL-SECURITY-OSINT-CATALOGUE.md)** | `source-catalogue/{01..17}.md`, `source-policy/README.md`, `dlt_sources/cianchosaint/common/osint_allowlist.yaml` | Refactored British-Isles national-security & defence OSINT catalogue (HMGCC, GCHQ, MI5, MI6, DI, MoD, RAF, RN, Army, Dstl, jHub, Cranfield, NCSC, ISC, IPCO, IPT, NAO, HMRC/Border Force, Companies House) + `osint_allowlist.yaml` legal ceiling & `SourcePolicy` contract. | `dlt_sources/{common,hmgcc,defence,cyber_oversight}/`, `scripts/cli/lint_license.py`, `packages/codeolas/catalog/hmgcc_cocreation.yaml` |
| **[03-LAKEHOUSE-COCOINDEX-AND-AGENTIC-WEB-RESEARCH.md](./03-LAKEHOUSE-COCOINDEX-AND-AGENTIC-WEB-RESEARCH.md)** | `research/cocoinsight-v0-research.md`, `research/web-stack-best-practices-v0.md`, `cianchosaint/langfuse-prompt-management.md` | Resolves the CocoIndex v1 embedded-LMDB vs CocoInsight v0 `#1351` server gap, reconciles AG-UI (~34 events) + CopilotKit v1/v2 + TanStack/Vite/Hono streaming, and details the 5-stage Dagster + BAML + DuckLake 1.0 + LanceDB v2.2 + UKIC `ic-ui-kit` architecture. | `cocoindex_flows/`, `orchestration/`, `baml_src/`, `web/`, `notebooks/00..02.py` |
| **[04-PRODUCTION-DEPLOYMENT-AND-AIRGAP-OPERATIONS.md](./04-PRODUCTION-DEPLOYMENT-AND-AIRGAP-OPERATIONS.md)** | `DEPLOYMENT.md`, `LIVE-DEPLOYMENT-PLAN.md`, `configuration-surface.md`, `USAGE-GUIDELINES.md` | Full 18-stack `GOLD_STANDARD` Bonneagar runbook covering Mode A (Pangolin EE 1.28.3 + Komodo v2 + Locket `tmpfs` + 4-tier self-hosted Pulumi) and Mode B (disconnected wired `compose.airgap.yaml` + `package-airgap-bundle.sh`), cold-boot ordering, and 8-layer configuration governance. | `bonneagar/`, `scripts/devops/`, `.infisical.env`, `mise.toml` |
| **[05-TANGENT-FORK-LINEAGE-AND-FEATURE-PARITY-AUDIT.md](./05-TANGENT-FORK-LINEAGE-AND-FEATURE-PARITY-AUDIT.md)** | `TANGENT-FORK-PROMPT-TEMPLATE.md`, `cianfhoghlaim` + `sruth/cianchosaint` monorepo trees | End-to-end 3-generation lineage (`cianfhoghlaim` -> `sruth/cianchosaint` -> `/Users/cianmacandeisigh/dev/hmgcc`), Wholesale-Copy vs Domain-Refactor vs Excluded classification, and complete directory-by-directory parity table. | Root monorepo governance, `.agents/`, `packages/*`, `openspec/`, `tests/` |

**Companion Primary HMGCC Corpus (`../corpus/`):**
- [00-INDEX-AND-CROSS-CHALLENGE-MATRIX.md](../corpus/00-INDEX-AND-CROSS-CHALLENGE-MATRIX.md)
- [01-OFFICIAL-CHALLENGE-BRIEFS.md](../corpus/01-OFFICIAL-CHALLENGE-BRIEFS.md)
- [02-COUNTERFEIT-PHONE-XRAY-AND-INDUSTRIAL-DATA.md](../corpus/02-COUNTERFEIT-PHONE-XRAY-AND-INDUSTRIAL-DATA.md)
- [03-AI-PIPELINE-AND-OPEN-SOURCE-MODELS.md](../corpus/03-AI-PIPELINE-AND-OPEN-SOURCE-MODELS.md)
- [04-HMGCC-OSS-AND-INFRA-TOOLING.md](../corpus/04-HMGCC-OSS-AND-INFRA-TOOLING.md)

---

## 2. How Five `cianchosaint` Engineering Pillars Converge on HMGCC Co-Creation

What distinguishes `/Users/cianmacandeisigh/dev/hmgcc` from a greenfield academic bid prototype is that **every underlying engineering discipline required by HMGCC Co-Creation was already battle-tested across `cianchosaint` and promoted cleanly into standalone packages**:

```mermaid
flowchart TD
  P1["1. Physics & Structural Masking<br/>(Road Physics & Occlusion Masks -> Beer-Lambert X-Ray & Topological Residuals)"]
  P2["2. Zero-PII Spatial & Statutory Guardrails<br/>(H3-Only Risk Scoring + UK/NI/ROI Chain of Custody -> Customs Corridor & Seizure Governance)"]
  P3["3. Allowlisted British-Isles OSINT & Licence Firewall<br/>(osint_allowlist.yaml + lint_license.py -> deliverable_to_hmgcc Royalty-Free Handover Gate)"]
  P4["4. 5-Stage Embedded Multimodal Lakehouse<br/>(dlt Arrow -> BAML -> CocoIndex 1.4 -> DuckLake 1.0 / LanceDB Blob V2 -> Dagster)"]
  P5["5. UKIC Sovereign Air-Gap Workstation & Stacks<br/>(ClearanceScope Zero-Egress Gemma 4 :8888 + ic-ui-kit OFFICIAL + Bailo/Gaffer/Stroom/CyberChef)"]

  P1 --> CORE["/Users/cianmacandeisigh/dev/hmgcc<br/>Unified National-Security Engineering Platform"]
  P2 --> CORE
  P3 --> CORE
  P4 --> CORE
  P5 --> CORE
```

1. **Deterministic Physics Before Probabilistic LLMs:** Just as `cianchosaint`'s geospatial engine computes SI-unit stopping distances, kinetic-energy multipliers, and `DSM - DTM > 3.5 m` elevated deck masks deterministically before invoking an agent, `meaisinfhoghlaim/hmgcc_poc/` computes **polychromatic Beer-Lambert transmission**, **Alvarez-Macovski dual-energy `Z_eff`**, and **multi-scale connected-component topological residuals** deterministically in `~31 ms/scan` on CPU — using local `Gemma 4` strictly for schema-constrained multimodal explanation rather than fragile pixel guessing.
2. **Fail-Closed Legal, Licence & Privacy Boundaries:** Three orthogonal machine-enforced gates run in CI and at runtime:
   - `agents.security.ClearanceScope` (`ClearanceViolationError` blocks any external cloud socket in `INTERNAL` / `RESTRICTED` air-gap mode);
   - `meaisinfhoghlaim.hmgcc_poc.assert_deliverable_to_hmgcc` (`NonDeliverableDatasetError` blocks `CC BY-NC` academic X-ray benchmarks from entering Cranfield/HMGCC handover bundles);
   - `dlt_sources.geospatial_forensics` `assert_h3_only_no_pii` (`PrivacyBoundaryError` rejects raw personal/ANPR identifiers in corridor risk aggregations) + `scripts/cli/lint_license.py` (`osint_allowlist.yaml` domain enforcement).
3. **Multi-Challenge Economies of Scope:** The exact same offline substrate (`DuckLake 1.0` + `LanceDB v2.2` + `CocoIndex 1.4` + `Unsloth Gemma 4` + `Bailo/Gaffer/Stroom/CyberChef` + `ic-ui-kit`) powers:
   - **Active Jan 14 Bid (`78b7c162`):** *Counterfeit phone finder* (`meaisinfhoghlaim/hmgcc_poc/`, `PLAN-01`, `PLAN-02`);
   - **Adjacent HMGCC/jHub Bid (`a176bba9`):** *Automated audio capture & transcription for Defence wargaming* (`meaisinfhoghlaim/wargaming_audio/`, `PLAN-03`);
   - **Adjacent HMGCC Teardown Bid (`4b8684bb` / `2df27754`):** *4–8 GB VRAM Smart personal assistant for security researchers* (`agents/fleet/smart_assistant_agent.py`, `PLAN-04`);
   - **Commercial Dual-Use Vehicle:** *Turnkey Sovereign Enclave Appliance* (`bonneagar/stacks/` + `package-airgap-bundle.sh`, `PLAN-05`).
4. **Zero-Friction UKIC Operator Adoption:** Every analyst surface (`web/apps/hmgcc-console` and `notebooks/00..02.py`) renders native UKIC `ic-ui-kit` `UK OFFICIAL` banners, streams transparent AG-UI tool/citation events with HITL operator confirmation, and exports handover bundles directly consumable by GCHQ **Bailo**, **Gaffer**, **Stroom**, and **CyberChef**.
