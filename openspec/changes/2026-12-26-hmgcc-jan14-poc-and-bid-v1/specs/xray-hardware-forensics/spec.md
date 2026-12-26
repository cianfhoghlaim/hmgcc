# Spec Delta

## ADDED Requirements

### Requirement: Dynamic Zero-Redevelopment Phone Model Onboarding and Twelve-Week Readiness Scorecard

The system SHALL allow operators to register new smartphone ECAD templates dynamically at runtime via `register_phone_template` without modifying verifier code or retraining weights from scratch, and SHALL generate a typed `TwelveWeekReadinessScorecard` mapping Day-0 `TRL 4` empirical metrics to Weeks 1–12 `TRL 6` contract gates.

#### Scenario: Newly registered phone template is immediately classified and scored

- **WHEN** a new `PhoneECADTemplate` carrying `deliverable_to_hmgcc == True` is registered via `register_phone_template` and evaluated by `MacroTopologicalVerifier`
- **THEN** the verifier SHALL identify genuine and mutated scans of the newly onboarded model without code changes
- **AND** `build_twelve_week_readiness_scorecard` SHALL emit a validated scorecard confirming `budget_cap_gbp == 60000`, `stage1_deadline == "2027-01-14"`, and `stage2_deadline == "2027-02-04"`
