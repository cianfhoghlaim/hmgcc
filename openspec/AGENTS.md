# OpenSpec Instructions for HMGCC Sovereign Platform (`/Users/cianmacandeisigh/dev/hmgcc`)

## 1. Quick Reference (`OpenSpec v2.3.0`, `spec-driven` Schema)

```bash
openspec list --specs                    # list all 6 canonical capability specs
openspec list                            # list all 6 active changes (Jan 14 bid + Plan 01..05)
openspec status <change-id>              # verify 4/4 artifact completion (proposal, specs, design, tasks)
openspec validate <change-id> --strict   # validate a single change strictly (MUST exit 0)
openspec validate --all --strict         # CI gate across all canonical specs and active changes
```

## 2. Canonical Capabilities (`openspec/specs/`)

| Capability Spec | Governing Scope |
| :--- | :--- |
| [`xray-hardware-forensics`](./specs/xray-hardware-forensics/spec.md) | Polychromatic Beer-Lambert / `gVirtualXRay` X-ray synthesis, `.DCS`/`.HIF`/raster codecs, 4-class threat mutation, macro-topological graph verification, and `deliverable_to_hmgcc` dataset IP firewall. |
| [`hmgcc-oss-governance`](./specs/hmgcc-oss-governance/spec.md) | Six-pillar HMGCC/GCHQ/UKIC OSS compliance layer: Bailo v2 Model/Data Cards, Gaffer Entity/Edge topology graphs, Stroom `OFFICIAL` `event-logging` JSONL, CyberChef HITL recipes, NCSC Device Security checks, and UKIC `ic-ui-kit` UI invariants. |
| [`airgap-sovereign-enclave`](./specs/airgap-sovereign-enclave/spec.md) | 18-stack 6-file `GOLD_STANDARD` Bonneagar fleet, self-hosted 4-tier Pulumi IaC, Komodo v2 + Pangolin EE 1.28.3 + Locket `tmpfs`, `compose.airgap.yaml` (`internal: true`), and `ClearanceScope` zero-cloud-egress enforcement. |
| [`five-stage-lakehouse-pipeline`](./specs/five-stage-lakehouse-pipeline/spec.md) | 5-layer Dagster 1.13+ orchestration (`dlt_sources/` → `baml_src/` → `cocoindex_flows/` → `motherduck/`/DuckLake 1.0/`LanceDB v2.2` → `agents/`), `osint_allowlist.yaml`, and H3 zero-PII corridor guardrails. |
| [`wargaming-audio-capture`](./specs/wargaming-audio-capture/spec.md) | Wired-only (`0` Bluetooth/Wi-Fi) `>= 18`-speaker / `60`-player Defence wargaming audio diarization, MoD acronym normalization, dual confidence scoring, UK GDPR PII redaction, and OASIS `.ODT` generation (`a176bba9`). |
| [`grounded-analyst-workstation`](./specs/grounded-analyst-workstation/spec.md) | `4–8 GB VRAM` offline security-researcher workstation (`4b8684bb` / `2df27754` 114-Q&A): Unsloth Dynamic 2.0 `Gemma 4 E4B`, schematic/HTR OCR, live CocoIndex folder indexing, and two-pass citation entailment + abstention. |

## 3. Authoring & Validation Rules

1. **Strict Modal Verbs**: Every `### Requirement:` body MUST use `SHALL` or `MUST` (never weak modals).
2. **Executable Scenarios**: Every Requirement MUST define `>= 1` `#### Scenario:` block structured with `- **WHEN**`, `- **THEN**`, and `- **AND**`.
3. **UKRI / STFC TRL Discipline**: Every `proposal.md` MUST declare its UKRI/STFC `current_trl` and `target_trl` (`target_trl - current_trl >= 2`) per [`../docs/bid/TRL-COMPLIANCE.md`](../docs/bid/TRL-COMPLIANCE.md).
4. **Canonical Spec Protection**: Never edit `openspec/specs/<capability>/spec.md` ad-hoc without a corresponding delta under `openspec/changes/<change-id>/specs/<capability>/spec.md` passing `openspec validate --strict`.
