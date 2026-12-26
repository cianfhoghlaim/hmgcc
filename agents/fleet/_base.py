"""Grounded-provenance & calibrated-abstention specialist agent base for HMGCC Co-Creation.

Directly implements the HMGCC `2df27754` 114-Q&A operational house invariants:
- Q12/Q27/Q28: Explicit source citations + calibrated confidence scoring + HITL validation flags
- Q15: Cultural/language corpus-gap detection banner (e.g., Dutch/German/Chinese OEM vs 100% English docs)
- Q53: Surfaces multiple plausible hypotheses when evidence is ambiguous
- Q54/Q56: Explicit abstention ("Not enough grounded evidence") instead of ungrounded hallucination
- Q43/Q45: Fail-closed zero external cloud egress for `INTERNAL` and `RESTRICTED` clearance scopes
"""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import asdict, dataclass, field
from typing import Any

from ..security import (
    ClearanceScope,
    enforce_minimum_clearance,
    get_clearance_policy,
    normalize_clearance_scope,
)


@dataclass(frozen=True)
class CitedEvidence:
    """Grounded evidence snippet passed to an HMGCC specialist agent."""

    source_id: str
    title: str
    snippet: str
    confidence: float = 0.90
    language: str = "en"
    manufacturer_origin_country: str = "GB"
    source_url: str = "https://www.hmgcc.gov.uk/"


@dataclass(frozen=True)
class GroundedAgentResponse:
    """Deterministic, auditable response from an HMGCC specialist agent."""

    agent_name: str
    domain: str
    clearance_scope: str
    model_id: str
    allow_cloud_egress: bool
    abstained: bool
    confidence: float
    answer: str
    plausible_hypotheses: tuple[str, ...]
    citations: tuple[dict[str, Any], ...]
    recommended_next_steps: tuple[str, ...]
    cultural_coverage_banner: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


COUNTRY_LANGUAGE_MAP: dict[str, tuple[str, str]] = {
    "NL": ("nl", "Dutch"),
    "DE": ("de", "German"),
    "CN": ("zh", "Chinese"),
    "TW": ("zh", "Traditional Chinese"),
    "KR": ("ko", "Korean"),
    "JP": ("ja", "Japanese"),
    "FR": ("fr", "French"),
}


def compute_cultural_coverage_banner(
    evidence_items: Sequence[CitedEvidence],
) -> str | None:
    """Emit HMGCC Q15 cultural/language coverage alert when non-Anglophone OEM has 100% English docs."""
    if not evidence_items:
        return None
    langs = {e.language.lower() for e in evidence_items}
    non_en_origins = {
        e.manufacturer_origin_country.upper()
        for e in evidence_items
        if e.manufacturer_origin_country.upper() in COUNTRY_LANGUAGE_MAP
    }
    if non_en_origins and langs == {"en"}:
        origin = sorted(non_en_origins)[0]
        lang_code, lang_name = COUNTRY_LANGUAGE_MAP[origin]
        return (
            f"Coverage Alert: 100% English corpus loaded for {origin}-origin hardware; "
            f"0% {lang_name} ({lang_code}) vendor advisories/datasheets present. "
            f"Consider ingesting native {lang_name} CERT/OEM bulletins."
        )
    return None


class HmgccSpecialistAgent:
    """Base class for RBAC-enforced, grounded-provenance HMGCC specialist agents."""

    def __init__(
        self,
        *,
        name: str,
        domain: str,
        minimum_clearance: ClearanceScope = ClearanceScope.INTERNAL,
        model_role: str = "laptop_4gb",
        abstention_threshold: float = 0.55,
    ) -> None:
        self.name = name
        self.domain = domain
        self.minimum_clearance = minimum_clearance
        self.model_role = model_role
        self.abstention_threshold = abstention_threshold

    def _normalize_evidence(
        self,
        evidence: Sequence[CitedEvidence | Mapping[str, Any]] | None,
    ) -> list[CitedEvidence]:
        items: list[CitedEvidence] = []
        for raw in evidence or ():
            if isinstance(raw, CitedEvidence):
                items.append(raw)
            else:
                items.append(
                    CitedEvidence(
                        source_id=str(raw.get("source_id") or raw.get("id") or f"doc_{len(items)}"),
                        title=str(raw.get("title") or "Untitled Evidence"),
                        snippet=str(raw.get("snippet") or raw.get("text") or ""),
                        confidence=float(raw.get("confidence", 0.85)),
                        language=str(raw.get("language", "en")),
                        manufacturer_origin_country=str(raw.get("manufacturer_origin_country", "GB")),
                        source_url=str(raw.get("source_url", "https://www.hmgcc.gov.uk/")),
                    )
                )
        return items

    def run(
        self,
        query: str,
        *,
        evidence: Sequence[CitedEvidence | Mapping[str, Any]] | None = None,
        clearance_scope: ClearanceScope | str | None = None,
        unsloth_base_url: str | None = None,
        extra_context: Mapping[str, Any] | None = None,
    ) -> GroundedAgentResponse:
        effective_scope = enforce_minimum_clearance(
            normalize_clearance_scope(clearance_scope) if clearance_scope is not None else self.minimum_clearance,
            self.minimum_clearance,
            persona=self.name,
        )
        policy = get_clearance_policy(
            effective_scope,
            role=self.model_role,
            unsloth_base_url=unsloth_base_url,
        )
        parsed_evidence = self._normalize_evidence(evidence)
        banner = compute_cultural_coverage_banner(parsed_evidence)

        if not parsed_evidence:
            return GroundedAgentResponse(
                agent_name=self.name,
                domain=self.domain,
                clearance_scope=effective_scope.value,
                model_id=policy.primary_model,
                allow_cloud_egress=policy.allow_cloud_egress,
                abstained=True,
                confidence=0.0,
                answer=(
                    "Not enough grounded information in the local corpus to answer confidently. "
                    "Deferring rather than guessing."
                ),
                plausible_hypotheses=(),
                citations=(),
                recommended_next_steps=(
                    f"Load domain artefacts for '{self.domain}' into the offline index and re-run query.",
                ),
                cultural_coverage_banner=banner,
                metadata=dict(extra_context or {}),
            )

        mean_conf = round(sum(e.confidence for e in parsed_evidence) / len(parsed_evidence), 4)
        citations = tuple(
            {
                "source_id": e.source_id,
                "title": e.title,
                "confidence": e.confidence,
                "language": e.language,
                "source_url": e.source_url,
            }
            for e in parsed_evidence
        )

        if mean_conf < self.abstention_threshold:
            hypotheses = tuple(
                f"Hypothesis {idx + 1} ({e.source_id}, conf={e.confidence:.2f}): {e.snippet[:140]}"
                for idx, e in enumerate(parsed_evidence[:3])
            )
            return GroundedAgentResponse(
                agent_name=self.name,
                domain=self.domain,
                clearance_scope=effective_scope.value,
                model_id=policy.primary_model,
                allow_cloud_egress=policy.allow_cloud_egress,
                abstained=True,
                confidence=mean_conf,
                answer=(
                    f"Evidence confidence ({mean_conf:.2f}) is below abstention threshold "
                    f"({self.abstention_threshold:.2f}); surfacing plausible hypotheses for analyst review."
                ),
                plausible_hypotheses=hypotheses,
                citations=citations,
                recommended_next_steps=(
                    "Acquire higher-resolution X-ray / schematic / OEM datasheet evidence to disambiguate hypotheses.",
                ),
                cultural_coverage_banner=banner,
                metadata=dict(extra_context or {}),
            )

        answer, hypotheses, next_steps = self.synthesize_domain_answer(
            query,
            parsed_evidence,
            extra_context=extra_context,
        )
        return GroundedAgentResponse(
            agent_name=self.name,
            domain=self.domain,
            clearance_scope=effective_scope.value,
            model_id=policy.primary_model,
            allow_cloud_egress=policy.allow_cloud_egress,
            abstained=False,
            confidence=mean_conf,
            answer=answer,
            plausible_hypotheses=tuple(hypotheses),
            citations=citations,
            recommended_next_steps=tuple(next_steps),
            cultural_coverage_banner=banner,
            metadata=dict(extra_context or {}),
        )

    def synthesize_domain_answer(
        self,
        query: str,
        evidence: Sequence[CitedEvidence],
        *,
        extra_context: Mapping[str, Any] | None = None,
    ) -> tuple[str, Sequence[str], Sequence[str]]:
        top = evidence[0]
        summary = f"[{self.name}] Grounded synthesis for '{query}': {top.snippet} (cited: {top.source_id})."
        hypotheses = [f"Primary grounded finding ({e.source_id}): {e.title}" for e in evidence[:3]]
        steps = ["Verify cited evidence with operator HITL checkpoint before operational export."]
        return summary, hypotheses, steps


__all__ = [
    "COUNTRY_LANGUAGE_MAP",
    "CitedEvidence",
    "GroundedAgentResponse",
    "HmgccSpecialistAgent",
    "compute_cultural_coverage_banner",
]
