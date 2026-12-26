# Design: PLAN-04 Sovereign 4–8 GB VRAM Grounded Analyst Workstation

## Context

Implements every house preference distilled from HMGCC's 114-Q&A clarification corpus (`2df27754` in `docs/corpus/01-OFFICIAL-CHALLENGE-BRIEFS.md` and `docs/plans/PLAN-04-SOVEREIGN-4GB-VRAM-GROUNDED-ANALYST-WORKSTATION.md`).

## Goals / Non-Goals

**Goals:**
- Run full multimodal schematic/manual RAG, OCR/HTR, and grounded chat inside `<= 3.8 GB` peak GPU VRAM on disconnected Ubuntu 24.04 and Windows 11 laptops, with zero-config hot-swapping to an on-premises vSphere `Gemma 4 26B-A4B` OpenAI-compatible endpoint when docked.
- Guarantee `< 1.5%` hallucination rate on adversarial unanswerable queries via deterministic BAML citation entailment and explicit abstention.

**Non-Goals:**
- Autonomous live web scraping during air-gapped researcher operation (all intelligence corpora are pre-staged or dropped locally via wired media).

## Decisions

- **In-Process Embedded `DuckLake 1.0` + `LanceDB v2.2` (Blob V2)**: Eliminates heavyweight JVM/cluster daemons on 16 GB RAM / 4 GB VRAM laptops while retaining ACID investigation memory and 68× random-access multimodal reads.
- **Per-Claim Span Binding (`sha256 + page + bbox`)**: Forces the generator to cite retrieved DuckLake span IDs at token-structuring time rather than post-hoc fuzzy attribution.

## Risks / Trade-offs

- **Dense Multi-Page A0 Wiring Schematics on 4 GB VRAM**: Mitigated by tiling high-DPI schematics into overlapping `1024 × 1024` regions indexed individually in `LanceDB` before VLM reasoning.
