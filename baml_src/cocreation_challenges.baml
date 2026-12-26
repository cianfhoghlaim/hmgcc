// HMGCC Co-Creation Challenge Portfolio & Bid Rubric Evaluation Schemas

enum ChallengePriorityTier {
  ACTIVE_PRIMARY_BID @description("Active Stage 1/2 submission target (e.g. Counterfeit phone finder, 14 Jan 2027)")
  ADJACENT_TURNKEY_REUSE @description("Historical or adjacent HMGCC/jHub challenge directly served by shared sovereign enclave modules")
  FUTURE_SPINOUT_HORIZON @description("Phase 2 operational pilot or dual-use commercial expansion")
}

class ChallengeRequirementItem {
  requirement_id string @description("Stable clause identifier, e.g. ESS-01 or DES-02")
  is_essential bool @description("True for mandatory Essential requirements; false for Desirable requirements")
  clause_text string @description("Requirement summary aligned with official HMGCC brief")
  satisfying_module string @description("Standalone /dev/hmgcc module satisfying this requirement")
  verified_in_poc bool @description("True when empirically verified in automated pytest / demo suite")
}

class HmgccChallengeBrief {
  challenge_code string @description("Official HMGCC PDF identifier or slug, e.g. 78b7c162, 4b8684bb, a176bba9")
  title string @description("Official HMGCC Co-Creation challenge title")
  sponsors string[] @description("Sponsoring & contracting bodies, e.g. HMGCC, Dstl, jHub, Cranfield University")
  priority_tier ChallengePriorityTier @description("Strategic priority tier in our HMGCC portfolio")
  budget_cap_gbp int @description("Maximum fixed firm-price budget excluding VAT")
  duration_weeks int @description("Funded prototype delivery duration in weeks")
  minimum_target_trl int @description("Minimum UKRI/STFC TRL required at Week 12")
  stage1_page_limit int @description("Stage 1 strict page/slide ceiling")
  stage2_page_limit int @description("Stage 2 strict page/slide ceiling")
  airgap_or_offline_mandate string @description("On-premises, wired-only, or offline execution constraint")
  requirements ChallengeRequirementItem[] @description("Structured Essential and Desirable requirements")
}

class BidScoringAssessment {
  challenge_code string @description("Evaluated HMGCC challenge code")
  stage_label string @description("Stage 1 (Desirability) or Stage 2 (Feasibility, Desirability, Viability, Budget)")
  desirability_score int @description("1-5 rubric score for challenge alignment, dual-use benefit, and ambition")
  feasibility_score int @description("1-5 rubric score for MVP technical credibility and TRL progression")
  viability_score int @description("1-5 rubric score for post-Stage-1 exploitation, VfM, and Agile sprint plan")
  within_budget_cap bool @description("True when total firm price <= £60,000 ex-VAT")
  within_page_limit bool @description("True when submission strictly obeys 1-page (Stage 1) or 6-page (Stage 2) cap")
  strengths string[] @description("Concrete empirical strengths backed by Condensed PoC metrics")
  residual_risks string[] @description("Technical or operational risks requiring mitigation during Weeks 1-12")
}

function ExtractHmgccChallengeBrief(
  brief_markdown_text: string
) -> HmgccChallengeBrief {
  client Primary
  prompt #"
    {{ _.role("user") }}
    Extract the structured `HmgccChallengeBrief` metadata, budget cap, TRL floor, page limits, air-gap constraints, and requirement mappings from the provided HMGCC Co-Creation challenge brief text.

    {{ ctx.output_format }}

    CHALLENGE BRIEF TEXT:
    {{ brief_markdown_text }}
  "#
}

function EvaluateBidAgainstRubric(
  bid_draft_text: string,
  challenge_code: string
) -> BidScoringAssessment {
  client PrimaryStrong
  prompt #"
    {{ _.role("user") }}
    Score the following HMGCC Co-Creation bid draft for challenge `{{ challenge_code }}` strictly against the official Desirability, Feasibility, Viability, Budget (£60,000 ex-VAT), and strict page-cap rubric.

    {{ ctx.output_format }}

    BID DRAFT:
    {{ bid_draft_text }}
  "#
}
