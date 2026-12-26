# Spec Delta

## ADDED Requirements

### Requirement: Fail-Closed Output Directory Hygiene and SHA-256 Attested Bailo Handover Bundle

The demo and benchmark runner SHALL refuse to write generated radiographs, JSON cards, or audit logs inside any git-tracked directory of `/Users/cianmacandeisigh/dev/hmgcc` and SHALL compute a deterministic SHA-256 digest over exported Bailo v2 Model and Data Card bundles.

#### Scenario: Benchmark CLI rejects repo-internal output paths and signs external handover bundle

- **WHEN** `run_hmgcc_poc_demo.py` is invoked with an `--output-dir` inside `/Users/cianmacandeisigh/dev/hmgcc` versus an external gitignored directory
- **THEN** `assert_safe_output_dir` SHALL reject the repo-internal path fail-closed before creating any files
- **AND** runs targeting external `stedding/` or `tmp_path` directories SHALL write a complete `bailo_compliance_bundle_v2.json` with a verifiable `sha256Digest` and `deliverable_to_hmgcc == True`
