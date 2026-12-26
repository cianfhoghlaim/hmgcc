# Proposal: PLAN-04 — Sovereign 4–8 GB VRAM Grounded Security Researcher & Analyst Workstation

- **Change ID:** `plan-04-sovereign-4gb-vram-analyst-workstation`
- **Flow:** `grounded-workstation` + `lakehouse-agents`
- **Created:** `2026-12-26`
- **Master Plan:** [`../../../docs/plans/PLAN-04-SOVEREIGN-4GB-VRAM-GROUNDED-ANALYST-WORKSTATION.md`](../../../docs/plans/PLAN-04-SOVEREIGN-4GB-VRAM-GROUNDED-ANALYST-WORKSTATION.md)
- **TRL Posture (UKRI / STFC):** `current_trl = 4` → `TRL 6` (12-Week `4b8684bb` Target) → `target_trl = 8` (Accredited Offline Ubuntu/Windows 11 Researcher Laptop Standard Build)

## Why

Across HMGCC Co-Creation brief `4b8684bb` (*Smart personal assistant for security researchers*) and its 40-page, **114-question official Q&A (`2df27754`)**, sponsors specify an air-gapped multimodal research assistant that installs offline from first boot on commodity **Ubuntu LTS or Windows 11 laptops with only `4–8 GB VRAM`** (or optional on-prem vSphere open-weights endpoints — zero macOS target, zero cloud frontier calls), characterizes industrial schematics, handwritten notes, and nested component databases, preserves long-term investigation memory, and **prevents hallucination via self-verification, explicit source citations, and uncertainty abstention**.

## What Changes

1. **Sub-3.8GB VRAM Unsloth Dynamic 2.0 `Gemma 4 E4B` Runtime**: Packages 4-bit quantized Apache-2.0 `Gemma 4 E4B` (`~2.9–3.4 GB` VRAM) + local `embeddinggemma-2` + `meaisinfhoghlaim/ocr/` schematic/HTR extraction inside a single-file Ubuntu 24.04 & Windows 11 offline installer.
2. **Live Drop-Folder CocoIndex 1.4 + DuckLake/LanceDB Hybrid RRF**: Watches local teardown evidence folders (`dlt` nested-JSON/BOM shredder + `CocoIndex 1.4` incremental SHA-256 memoized indexing into `LanceDB v2.2` Blob V2).
3. **BAML Two-Pass Citation Entailment & Abstention Guard (`baml_src/smart_assistant.baml`)**: Strips any assertion lacking verified `sha256 + page + bbox` entailment (`RAGAS` faithfulness `>= 0.94`) and emits structured missing-evidence requests in `hmgcc-console`.

## Capabilities

### New Capabilities

### Modified Capabilities
- `grounded-analyst-workstation`: Adds strict `<= 3.8 GB` peak VRAM budget enforcement on 4 GB laptops, first-boot offline installer verification, and BAML two-pass bbox citation entailment with `< 1.5%` adversarial hallucination ceiling.

## Impact

- Extends `meaisinfhoghlaim/ocr/`, `meaisinfhoghlaim/models/model_registry.py`, `baml_src/smart_assistant.baml`, `cocoindex_flows/hmgcc/flows.py`, `agents/fleet/smart_assistant_agent.py`, and `web/apps/hmgcc-console/`.

## Dependencies

`Blocked by: none`
`Affected repos: hmgcc`
