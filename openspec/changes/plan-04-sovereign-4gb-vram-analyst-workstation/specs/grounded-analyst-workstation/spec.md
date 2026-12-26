# Spec Delta

## ADDED Requirements

### Requirement: Sub-3.8GB Peak VRAM Footprint and Adversarial Hallucination Ceiling Below 1.5 Percent

On constrained laptop profiles (`4–8 GB VRAM`, Ubuntu LTS or Windows 11 with physical network disconnected from first boot), the workstation SHALL cap combined quantized VLM and embedding GPU memory at `<= 3.8 GB VRAM` and SHALL maintain an ungrounded claim rate below `1.5%` on adversarial unanswerable teardown queries.

#### Scenario: Disconnected 4GB VRAM profile answers grounded schematic queries and abstains on traps

- **WHEN** the workstation runs with all network interfaces disabled under the `4GB_VRAM_EDGE` profile against a mixed benchmark of grounded ICS schematic questions and unanswerable trap questions
- **THEN** peak GPU VRAM consumption SHALL remain `<= 3.8 GB` while answered queries achieve `RAGAS` faithfulness `>= 0.94` with clickable `page + bbox` citations
- **AND** at least `98.5%` of unanswerable trap queries SHALL return an explicit `insufficient_evidence` abstention prompt without fabricated specifications
