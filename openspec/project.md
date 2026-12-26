# HMGCC Sovereign Co-Creation Platform — Project Conventions

## 1. Mission & Origin

`/Users/cianmacandeisigh/dev/hmgcc` is the standalone sovereign engineering repository forked from `cianfhoghlaim` / `sruth/cianchosaint` to execute UK national-security R&D challenges under **HMGCC Co-Creation** (the HMGCC + Dstl partnership contracted via **Cranfield University** and co-led on defence workflows with **jHub**) alongside dual-use commercial spin-outs.

The platform unites:
1. **Physics-Guided X-Ray & Hardware Forensics (`meaisinfhoghlaim/hmgcc_poc/`)**: Polychromatic Beer-Lambert / `gVirtualXRay` (`BSD-3-Clause`) synthesis, `.DCS` (NEMA DICOS 3D CT) + `.HIF` (Smiths 12-bit dual-energy $Z_{\text{eff}}$) + `.TIFF`/`.BMP`/`.PNG`/`.JPEG` codecs, 4-class procedural threat mutation, and macro-topological graph verification.
2. **Wired-Only Defence Wargaming Audio (`meaisinfhoghlaim/wargaming_audio/`)**: `>= 18` simultaneous speakers (`60`-player exercise roster), MoD JSP/JDP acronym normalization, dual confidence scoring, UK GDPR PII redaction, and valid OASIS `.ODT` generation.
3. **5-Stage Multimodal Lakehouse & Grounded Agent Fleet (`dlt_sources/`, `baml_src/`, `cocoindex_flows/`, `orchestration/`, `motherduck/`, `agents/`)**: DLT ingestion with `osint_allowlist.yaml` & `deliverable_to_hmgcc` dataset IP firewalls, typed BAML schemas, CocoIndex 1.4 incremental `LanceDB v2.2` (Blob V2) hybrid RRF, 5-layer Dagster 1.13+ `Definitions`, DuckLake 1.0 / DuckDB 1.5 analytics, and local **Apache-2.0 Gemma 4** (`127.0.0.1:8888/v1`) zero-egress agents.
4. **Six-Pillar HMGCC / GCHQ / UKIC Open-Source Ecosystem (`agents/tools/hmgcc_integrations.py`, `web/`, `notebooks/`)**: **Bailo v2**, **Gaffer v2.3.2**, **Stroom** (`OFFICIAL` `event-logging:v4.2`), **CyberChef** (`HITL=True`), **NCSC Device-Security-Guidance**, and **UKIC `ic-ui-kit`**.
5. **18-Stack Sovereign & Air-Gapped Bonneagar Fleet (`bonneagar/stacks/`)**: 6-file `GOLD_STANDARD` Komodo v2 + Pangolin EE 1.28.3 + Locket `tmpfs` stacks + `compose.airgap.yaml` (`internal: true` zero-egress wired appliance).

## 2. Non-Negotiable Architectural & Legal Guardrails

- **100% Standalone Import Graph**: Top-level Python root is `/Users/cianmacandeisigh/dev/hmgcc`; zero imports from external `cianfhoghlaim` or `sruth.*` namespaces.
- **Fail-Closed Air-Gap Zero Cloud Egress**: Under `ClearanceScope.INTERNAL` and `ClearanceScope.RESTRICTED`, all runtime cloud endpoints are blocked fail-closed (`ClearanceViolationError`).
- **ADR-004 Option C IP & Dataset Firewall**: HMGCC Co-Creation software deliverables ship under `Apache-2.0` + perpetual non-exclusive royalty-free UK Crown internal-use licence (retaining Supplier foreground IP), and training datasets enforce `deliverable_to_hmgcc == True` (`NonDeliverableDatasetError` blocks all `CC BY-NC` academic baggage benchmarks).
- **Zero Tracked Vault or Runtime Artefacts**: `stedding/`, `hmgcc_corpus_raw`, `*.gguf`, `*.duckdb*`, `*.lance`, and generated demo artefacts remain strictly gitignored.

## 3. Canonical Documentation Links

- Master Documentation Hub: [`../docs/README.md`](../docs/README.md)
- Jan 14 / Feb 4 Bid Package: [`../docs/bid/README.md`](../docs/bid/README.md)
- Five Future Best Plans (`2027–2028`): [`../docs/plans/00-FIVE-FUTURE-BEST-PLANS-MASTER-STRATEGY.md`](../docs/plans/00-FIVE-FUTURE-BEST-PLANS-MASTER-STRATEGY.md)
- Corpus Ground-Truth Synthesis: [`../docs/corpus/00-INDEX-AND-CROSS-CHALLENGE-MATRIX.md`](../docs/corpus/00-INDEX-AND-CROSS-CHALLENGE-MATRIX.md)
