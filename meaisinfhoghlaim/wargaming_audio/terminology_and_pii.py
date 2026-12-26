"""Military / MoD Acronym Normalizer & Deterministic GDPR / MoD PII Redactor (`a176bba9`)."""

from __future__ import annotations

import re

# Phonetic / spoken ASR variants -> canonical UK MoD / NATO acronyms
_DEFAULT_MOD_ACRONYM_PATTERNS: list[tuple[str, str]] = [
    (r"\b(?:eye\s*star|i[\s.-]*s[\s.-]*t[\s.-]*a[\s.-]*r)\b", "ISTAR"),
    (r"\b(?:cas\s*evac(?:k)?|casualty\s+evac(?:uation)?)\b", "CASEVAC"),
    (r"\b(?:med\s*evac(?:k)?)\b", "MEDEVAC"),
    (r"\b(?:frag\s*o|frag\s+order|f[\s.-]*r[\s.-]*a[\s.-]*g[\s.-]*o)\b", "FRAGO"),
    (r"\b(?:sit\s*rep|situation\s+report)\b", "SITREP"),
    (r"\b(?:con\s*ops|concept\s+of\s+operations)\b", "CONOPS"),
    (r"\b(?:op\s*for|opposing\s+force)\b", "OPFOR"),
    (r"\b(?:c\s*two|c-2|command\s+and\s+control)\b", "C2"),
    (r"\b(?:jay\s*two|j-2)\b", "J2"),
    (r"\b(?:jay\s*three|j-3)\b", "J3"),
    (r"\b(?:jay\s*six|j-6)\b", "J6"),
    (r"\b(?:ee\s*double\s*u|electronic\s+warfare|\be\.w\.)\b", "EW"),
    (r"\b(?:r\s*pas|r\.p\.a\.s\.|remotely\s+piloted\s+air\s+system)\b", "RPAS"),
    (r"\b(?:sho\s*rad|short\s+range\s+air\s+defence)\b", "SHORAD"),
    (r"\b(?:c[\s.-]*b[\s.-]*r[\s.-]*n)\b", "CBRN"),
    (r"\b(?:q[\s.-]*r[\s.-]*f|quick\s+reaction\s+force)\b", "QRF"),
    (r"\b(?:b[\s.-]*d[\s.-]*a|battle\s+damage\s+assessment)\b", "BDA"),
    (r"\b(?:h[\s.-]*v[\s.-]*t|high\s+value\s+target)\b", "HVT"),
]


class MilitaryTerminologyNormalizer:
    """Normalizes spoken military acronyms and supports live admin glossary updates."""

    def __init__(self) -> None:
        self._rules: list[tuple[re.Pattern[str], str]] = [
            (re.compile(pat, re.IGNORECASE), canonical)
            for pat, canonical in _DEFAULT_MOD_ACRONYM_PATTERNS
        ]

    def register_custom_term(self, spoken_phrase: str, canonical_acronym: str) -> None:
        """Dynamically teach a new exercise-specific acronym without ASR model retraining."""
        escaped = re.escape(spoken_phrase.strip()).replace(r"\ ", r"\s+")
        pattern = re.compile(rf"\b{escaped}\b", re.IGNORECASE)
        # Prepend custom rules so live admin overrides take priority
        self._rules.insert(0, (pattern, canonical_acronym.strip()))

    def normalize(self, text: str) -> tuple[str, tuple[str, ...]]:
        """Return `(normalized_text, sorted_matched_canonical_acronyms)`."""
        out = text
        matched: set[str] = set()
        for regex, canonical in self._rules:
            out, count = regex.subn(canonical, out)
            if count > 0:
                matched.add(canonical)
        return (out, tuple(sorted(matched)))


# Deterministic GDPR / MoD personal data redaction patterns
_PII_PATTERNS: tuple[tuple[str, re.Pattern[str], str], ...] = (
    (
        "MOD_SERVICE_NUMBER",
        re.compile(r"\b(?:SVC|MOD|ARMY|RN|RAF)[-\s]?\d{6,8}[A-Z]?\b", re.IGNORECASE),
        "[REDACTED_MOD_SVC_NO]",
    ),
    (
        "UK_NI_NUMBER",
        re.compile(r"\b[A-CEGHJ-PR-TW-Z]{2}\s?\d{2}\s?\d{2}\s?\d{2}\s?[A-D]\b", re.IGNORECASE),
        "[REDACTED_NI_NO]",
    ),
    (
        "EMAIL_ADDRESS",
        re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
        "[REDACTED_EMAIL]",
    ),
    (
        "UK_PHONE_NUMBER",
        re.compile(r"(?:\+44\s?7\d{3}|\b07\d{3})\s?\d{3}\s?\d{3}\b"),
        "[REDACTED_PHONE]",
    ),
    (
        "UK_POSTCODE",
        re.compile(r"\b[A-Z]{1,2}\d[A-Z\d]?\s+\d[A-Z]{2}\b"),
        "[REDACTED_POSTCODE]",
    ),
)


def redact_wargaming_pii(text: str) -> tuple[str, tuple[str, ...]]:
    """Deterministically redact UK/MoD PII tokens while preserving tactical role titles."""
    out = text
    triggered: list[str] = []
    for label, pattern, replacement in _PII_PATTERNS:
        out, count = pattern.subn(replacement, out)
        if count > 0:
            triggered.append(label)
    return (out, tuple(triggered))
