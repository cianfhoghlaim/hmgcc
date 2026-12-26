"""Bridge re-export & standalone fallback for the HMGCC 3-tier MODEL_REGISTRY.

Canonical 3-tier Google AI Ultra -> Vertex AI -> Unsloth Studio Gemma 4 (:8888) chain:
  1. Tier 1 (Public OSINT / Dev only): ``gemini-4-carbon-aistudio``, ``gemini-4-neon-aistudio``, ``gemini-4-hydrogen-aistudio``
  2. Tier 2 (Enterprise Cloud Fallback): ``gemini-3.5-flash`` (Vertex AI ``europe-west2``)
  3. Tier 3 (Zone B Air-Gapped Primary & Zero-Egress Local Inference):
     ``unsloth/gemma-4-26B-A4B-it-GGUF:UD-Q4_K_XL`` & ``unsloth/gemma-4-E4B-it-GGUF:UD-Q4_K_XL``
  Default local embedder: ``google/embeddinggemma-2`` (768-d Matryoshka, bfloat16).
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from typing import Any

from hmgcc_platform.model_registry.google_ai_primitives import (
    DEFAULT_DECISIONS_MODEL,
    DEFAULT_DEEP_RESEARCH_AGENT,
    BatchExtractionManifest,
    DecisionScore,
    DeepResearchRunResult,
    GeminiCorpusContextCache,
    GeminiDecisionsClassifier,
    InteractionsDeepResearchClient,
)
from hmgcc_platform.model_registry.offline_registry import (
    OFFLINE_TEXT_CLIENTS,
    OFFLINE_VISION_CLIENTS,
    ZONE_B_MARKERS,
    build_baml_client_registry,
    is_offline_mode,
    is_zone_b_private,
)


class _FallbackModelFamily(StrEnum):
    TEXT_LLM = "text_llm"
    VISION_LLM = "vision_llm"
    OCR_VISION = "ocr_vision"
    EMBEDDING = "embedding"
    AUDIO_ASR = "audio_asr"


class _FallbackModelRole(StrEnum):
    DEFAULT = "default"
    STRONG = "strong"
    FAST = "fast"
    AIRGAP = "airgap"


class _FallbackModelProfile(StrEnum):
    AIRGAP_LOCAL = "airgap_local"
    CLOUD_DEV = "cloud_dev"


@dataclass(frozen=True)
class _FallbackModelRegistryEntry:
    key: str
    family: str
    role: str
    upstream_id: str
    provider: str
    tier: int
    airgap_safe: bool = False
    vram_gb: float = 4.0
    license: str = "Apache-2.0"


_DEFAULT_ENTRIES: dict[str, _FallbackModelRegistryEntry] = {
    "gemma-4-e4b-airgap": _FallbackModelRegistryEntry(
        key="gemma-4-e4b-airgap",
        family="vision_llm",
        role="airgap",
        upstream_id="unsloth/gemma-4-E4B-it-GGUF:UD-Q4_K_XL",
        provider="unsloth_local",
        tier=3,
        airgap_safe=True,
        vram_gb=4.0,
    ),
    "gemma-4-26b-a4b-airgap": _FallbackModelRegistryEntry(
        key="gemma-4-26b-a4b-airgap",
        family="text_llm",
        role="airgap",
        upstream_id="unsloth/gemma-4-26B-A4B-it-GGUF:UD-Q4_K_XL",
        provider="unsloth_local",
        tier=3,
        airgap_safe=True,
        vram_gb=16.0,
    ),
    "gemini-4-carbon-aistudio": _FallbackModelRegistryEntry(
        key="gemini-4-carbon-aistudio",
        family="text_llm",
        role="strong",
        upstream_id="gemini-4-carbon-aistudio",
        provider="google_aistudio",
        tier=1,
        airgap_safe=False,
        vram_gb=0.0,
        license="Proprietary-Cloud",
    ),
    "gemini-4-neon-aistudio": _FallbackModelRegistryEntry(
        key="gemini-4-neon-aistudio",
        family="vision_llm",
        role="default",
        upstream_id="gemini-4-neon-aistudio",
        provider="google_aistudio",
        tier=1,
        airgap_safe=False,
        vram_gb=0.0,
        license="Proprietary-Cloud",
    ),
    "gemini-4-hydrogen-aistudio": _FallbackModelRegistryEntry(
        key="gemini-4-hydrogen-aistudio",
        family="text_llm",
        role="fast",
        upstream_id="gemini-4-hydrogen-aistudio",
        provider="google_aistudio",
        tier=1,
        airgap_safe=False,
        vram_gb=0.0,
        license="Proprietary-Cloud",
    ),
}


def _fallback_filter_models(*, family: str | None = None, airgap_only: bool = False) -> list[Any]:
    out: list[Any] = []
    for entry in _DEFAULT_ENTRIES.values():
        if family is not None and entry.family != family:
            continue
        if airgap_only and not entry.airgap_safe:
            continue
        out.append(entry)
    return out


def _fallback_model_for(family: str = "text_llm", role: str = "airgap") -> Any:
    for entry in _DEFAULT_ENTRIES.values():
        if entry.family == family and entry.role == role:
            return entry
    return _DEFAULT_ENTRIES["gemma-4-e4b-airgap"]


try:
    import meaisinfhoghlaim.models.model_registry as _mr
except Exception:
    _mr = None  # type: ignore[assignment]

MODEL_REGISTRY: Any = getattr(_mr, "MODEL_REGISTRY", _DEFAULT_ENTRIES)
ModelFamily: Any = getattr(_mr, "ModelFamily", _FallbackModelFamily)
ModelRole: Any = getattr(_mr, "ModelRole", _FallbackModelRole)
ModelProfile: Any = getattr(_mr, "ModelProfile", _FallbackModelProfile)
ModelRegistryEntry: Any = getattr(_mr, "ModelRegistryEntry", _FallbackModelRegistryEntry)
CLASSICAL_OCR: Any = getattr(_mr, "CLASSICAL_OCR", ("docling", "pymupdf", "pdfplumber"))
EMBEDDING_GEMMA_2_SPEC: Any = getattr(
    _mr,
    "EMBEDDING_GEMMA_2_SPEC",
    {"model_id": "google/embeddinggemma-2", "dimensions": 768, "license": "Apache-2.0"},
)
FALLBACK_CHAIN_TEXT_LLM: Any = getattr(
    _mr,
    "FALLBACK_CHAIN_TEXT_LLM",
    ("gemini-4-carbon-aistudio", "gemini-4-neon-aistudio", "gemma-4-26b-a4b-airgap"),
)
FALLBACK_CHAIN_VISION_LLM: Any = getattr(
    _mr,
    "FALLBACK_CHAIN_VISION_LLM",
    ("gemini-4-neon-aistudio", "gemma-4-e4b-airgap"),
)
GOOGLE_AI_ULTRA_MODELS: Any = getattr(
    _mr,
    "GOOGLE_AI_ULTRA_MODELS",
    ("gemini-4-carbon-aistudio", "gemini-4-neon-aistudio", "gemini-4-hydrogen-aistudio"),
)
TEANGA_VERNACULAR_MODELS: Any = getattr(_mr, "TEANGA_VERNACULAR_MODELS", ())
TEXT_MODELS: Any = getattr(_mr, "TEXT_MODELS", ("gemma-4-26b-a4b-airgap", "gemini-4-carbon-aistudio"))
VISION_MODELS: Any = getattr(_mr, "VISION_MODELS", ("gemma-4-e4b-airgap", "gemini-4-neon-aistudio"))
filter_models: Any = getattr(_mr, "filter_models", _fallback_filter_models)
model_for: Any = getattr(_mr, "model_for", _fallback_model_for)

__all__ = [
    "CLASSICAL_OCR",
    "DEFAULT_DECISIONS_MODEL",
    "DEFAULT_DEEP_RESEARCH_AGENT",
    "EMBEDDING_GEMMA_2_SPEC",
    "FALLBACK_CHAIN_TEXT_LLM",
    "FALLBACK_CHAIN_VISION_LLM",
    "GOOGLE_AI_ULTRA_MODELS",
    "MODEL_REGISTRY",
    "OFFLINE_TEXT_CLIENTS",
    "OFFLINE_VISION_CLIENTS",
    "TEANGA_VERNACULAR_MODELS",
    "TEXT_MODELS",
    "VISION_MODELS",
    "ZONE_B_MARKERS",
    "BatchExtractionManifest",
    "DecisionScore",
    "DeepResearchRunResult",
    "GeminiCorpusContextCache",
    "GeminiDecisionsClassifier",
    "InteractionsDeepResearchClient",
    "ModelFamily",
    "ModelProfile",
    "ModelRegistryEntry",
    "ModelRole",
    "build_baml_client_registry",
    "filter_models",
    "is_offline_mode",
    "is_zone_b_private",
    "model_for",
]
