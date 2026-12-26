"""Standalone HMGCC Unified Model Registry (`meaisinfhoghlaim.models.model_registry`).

Canonical 3-tier routing architecture for HMGCC Co-Creation deployments:
  - Tier 1 (Zone A Public Dev / Synthesis ONLY): Google AI Ultra (`gemini-4-carbon-aistudio`,
    `gemini-4-neon-aistudio`, `gemini-4-hydrogen-aistudio`)
  - Tier 2 (Zone A Cloud Fallback ONLY): Vertex AI (`gemini-3.5-flash`)
  - Tier 3 (Zone B Air-Gapped On-Premises Runtime): Local Unsloth Studio Gemma 4
    (`gemma-4-26b-a4b`, `gemma-4-12b`, `gemma-4-e4b`, `gemma-4-e2b` on `http://localhost:8888/v1`),
    local `google/embeddinggemma-2` (768-d), local `docling-v2` / `paddleocr-vl` OCR, and
    wired offline `whisper-large-v3-turbo-int8` wargaming ASR.
"""

from __future__ import annotations

import os
from collections.abc import Iterator
from dataclasses import dataclass
from typing import Any, ClassVar, Literal

ModelFamily = Literal[
    "text_llm",
    "ocr_vision",
    "embedder",
    "rerank",
    "voice",
    "image_gen",
]

ModelRole = str
ModelProfile = Literal["ultra", "airgap", "dev", "both"]

GOOGLE_AI_ULTRA_MODELS: tuple[str, ...] = (
    "gemini-4-carbon-aistudio",
    "gemini-4-neon-aistudio",
    "gemini-4-hydrogen-aistudio",
)

LOCAL_AIRGAP_MODELS: tuple[str, ...] = (
    "gemma-4-26b-a4b",
    "gemma-4-12b",
    "gemma-4-e4b",
    "gemma-4-e2b",
    "gemma-4-26b-a4b-vision",
    "gemma-4-e4b-vision",
    "google/embeddinggemma-2",
    "BAAI/bge-m3",
    "whisper-large-v3-turbo-int8",
    "pyannote-diarization-3.1-wired",
)

FALLBACK_CHAIN_TEXT_LLM: tuple[str, ...] = (
    "gemini-4-neon-aistudio",
    "gemini-3.5-flash",
    "gemma-4-26b-a4b",
    "gemma-4-e4b",
)

FALLBACK_CHAIN_VISION_LLM: tuple[str, ...] = (
    "gemini-4-neon-aistudio",
    "gemini-3.5-flash",
    "gemma-4-26b-a4b-vision",
    "gemma-4-e4b-vision",
)

EMBEDDING_GEMMA_2_SPEC: dict[str, Any] = {
    "model_id": "google/embeddinggemma-2",
    "dimensions": 768,
    "matryoshka_dims": (768, 512, 256, 128),
    "dtype": "bfloat16",
    "airgap_ready": True,
    "spdx_license": "Apache-2.0",
}

CLASSICAL_OCR: dict[str, dict[str, Any]] = {
    "docling-v2": {
        "backend": "docling",
        "airgap_ready": True,
        "vram_gb": 2.0,
        "strengths": ("pdf_manuals", "tables", "layout_hierarchy"),
    },
    "paddleocr-vl": {
        "backend": "paddleocr",
        "airgap_ready": True,
        "vram_gb": 2.5,
        "strengths": ("pcb_silkscreen", "schematics", "rotated_labels"),
    },
    "dots-ocr": {
        "backend": "local_vlm",
        "airgap_ready": True,
        "vram_gb": 3.5,
        "strengths": ("dense_datasheets", "multilingual_tables"),
    },
}


@dataclass(frozen=True)
class ModelRegistryEntry:
    """Single model descriptor in `MODEL_REGISTRY`."""

    key: str
    family: ModelFamily
    role: str
    display_name: str
    unsloth_id: str | None
    mlx_id: str | None
    upstream_id: str
    backend: str
    available: bool = True
    airgap_permitted: bool = False
    min_vram_gb: float = 0.0
    spdx_license: str = "Apache-2.0"
    litellm_alias: str | None = None
    env_var: str | None = None
    notes: str = ""
    languages: tuple[str, ...] | None = None
    profile: ModelProfile = "both"
    capabilities: tuple[str, ...] = ()


def _default_entries() -> tuple[ModelRegistryEntry, ...]:
    return (
        # --- Tier 1: Google AI Ultra (Zone A public development / synthesis only) ---
        ModelRegistryEntry(
            key="gemini-4-carbon-aistudio",
            family="text_llm",
            role="strong",
            display_name="Gemini 4 Carbon (Zone A Architecture & Reasoning)",
            unsloth_id=None,
            mlx_id=None,
            upstream_id="google/gemini-4-carbon",
            backend="google_ai_ultra",
            airgap_permitted=False,
            spdx_license="Proprietary-Cloud",
            litellm_alias="gemini/gemini-4-carbon-aistudio",
            env_var="GEMINI_STRONG_MODEL",
            notes="Zone A development only; blocked fail-closed in INTERNAL/RESTRICTED air-gap.",
            capabilities=("chat", "reasoning", "architecture"),
        ),
        ModelRegistryEntry(
            key="gemini-4-neon-aistudio",
            family="text_llm",
            role="default",
            display_name="Gemini 4 Neon (Zone A Multimodal & BAML Workhorse)",
            unsloth_id=None,
            mlx_id=None,
            upstream_id="google/gemini-4-neon",
            backend="google_ai_ultra",
            airgap_permitted=False,
            spdx_license="Proprietary-Cloud",
            litellm_alias="gemini/gemini-4-neon-aistudio",
            env_var="GEMINI_PRIMARY_MODEL",
            notes="Zone A default multimodal workhorse; blocked in air-gap mode.",
            capabilities=("chat", "vision", "baml_extraction"),
        ),
        ModelRegistryEntry(
            key="gemini-4-hydrogen-aistudio",
            family="text_llm",
            role="fast",
            display_name="Gemini 4 Hydrogen (Zone A High-Throughput Sweep)",
            unsloth_id=None,
            mlx_id=None,
            upstream_id="google/gemini-4-hydrogen",
            backend="google_ai_ultra",
            airgap_permitted=False,
            spdx_license="Proprietary-Cloud",
            litellm_alias="gemini/gemini-4-hydrogen-aistudio",
            notes="Zone A fast classification; blocked in air-gap mode.",
            capabilities=("chat", "fast_sweep"),
        ),
        # --- Tier 2: Vertex AI (Zone A secondary cloud fallback) ---
        ModelRegistryEntry(
            key="gemini-3.5-flash",
            family="text_llm",
            role="cloud_fallback",
            display_name="Vertex AI Gemini 3.5 Flash (Tier 2 Cloud Fallback)",
            unsloth_id=None,
            mlx_id=None,
            upstream_id="vertex_ai/gemini-3.5-flash",
            backend="vertex_ai",
            airgap_permitted=False,
            spdx_license="Proprietary-Cloud",
            litellm_alias="vertex_ai/gemini-3.5-flash",
            env_var="GEMINI_MODEL",
            capabilities=("chat", "vision"),
        ),
        # --- Tier 3: Local Unsloth Studio Gemma 4 (:8888/v1, Zone B Air-Gap Approved) ---
        ModelRegistryEntry(
            key="gemma-4-26b-a4b",
            family="text_llm",
            role="fallback",
            display_name="Gemma 4 26B-A4B MoE (Unsloth Dynamic 2.0 GGUF :8888)",
            unsloth_id="unsloth/gemma-4-26B-A4B-it-GGUF",
            mlx_id="mlx-community/gemma-4-26B-A4B-it-4bit",
            upstream_id="google/gemma-4-26b-a4b-it",
            backend="unsloth_studio",
            airgap_permitted=True,
            min_vram_gb=16.0,
            spdx_license="Apache-2.0",
            litellm_alias="openai/unsloth/gemma-4-26B-A4B-it-GGUF",
            env_var="UNSLOTH_MODEL",
            notes="Primary on-prem server air-gapped MoE model (4B active params).",
            capabilities=("chat", "vision", "baml_extraction", "airgap"),
        ),
        ModelRegistryEntry(
            key="gemma-4-12b",
            family="text_llm",
            role="fallback_medium",
            display_name="Gemma 4 12B Dense (Unsloth Dynamic 2.0 GGUF :8888)",
            unsloth_id="unsloth/gemma-4-12B-it-GGUF",
            mlx_id="mlx-community/gemma-4-12B-it-4bit",
            upstream_id="google/gemma-4-12b-it",
            backend="unsloth_studio",
            airgap_permitted=True,
            min_vram_gb=8.0,
            spdx_license="Apache-2.0",
            capabilities=("chat", "baml_extraction", "airgap"),
        ),
        ModelRegistryEntry(
            key="gemma-4-e4b",
            family="text_llm",
            role="fallback_light",
            display_name="Gemma 4 E4B Multimodal (4-8 GB VRAM Laptop Air-Gap Default)",
            unsloth_id="unsloth/gemma-4-E4B-it-GGUF",
            mlx_id="mlx-community/gemma-4-E4B-it-4bit",
            upstream_id="google/gemma-4-e4b-it",
            backend="unsloth_studio",
            airgap_permitted=True,
            min_vram_gb=3.4,
            spdx_license="Apache-2.0",
            notes="Fits HMGCC 4-8 GB VRAM Ubuntu/Windows 11 offline reference laptop (2df27754 Q2/Q49).",
            capabilities=("chat", "vision", "audio", "airgap"),
        ),
        ModelRegistryEntry(
            key="gemma-4-e2b",
            family="text_llm",
            role="fallback_edge",
            display_name="Gemma 4 E2B Ultra-Compact Edge (:8888)",
            unsloth_id="unsloth/gemma-4-E2B-it-GGUF",
            mlx_id="mlx-community/gemma-4-E2B-it-4bit",
            upstream_id="google/gemma-4-e2b-it",
            backend="unsloth_studio",
            airgap_permitted=True,
            min_vram_gb=2.0,
            spdx_license="Apache-2.0",
            capabilities=("chat", "edge", "airgap"),
        ),
        # --- OCR & Vision Family ---
        ModelRegistryEntry(
            key="gemma-4-26b-a4b-vision",
            family="ocr_vision",
            role="default",
            display_name="Gemma 4 26B-A4B Vision (On-Prem X-Ray & Schematic VLM)",
            unsloth_id="unsloth/gemma-4-26B-A4B-it-GGUF",
            mlx_id="mlx-community/gemma-4-26B-A4B-it-4bit",
            upstream_id="google/gemma-4-26b-a4b-it",
            backend="unsloth_studio",
            airgap_permitted=True,
            min_vram_gb=16.0,
            spdx_license="Apache-2.0",
            capabilities=("vision", "xray_explanation", "schematic_ocr", "airgap"),
        ),
        ModelRegistryEntry(
            key="gemma-4-e4b-vision",
            family="ocr_vision",
            role="laptop_airgap",
            display_name="Gemma 4 E4B Vision (4-8 GB VRAM Laptop VLM)",
            unsloth_id="unsloth/gemma-4-E4B-it-GGUF",
            mlx_id="mlx-community/gemma-4-E4B-it-4bit",
            upstream_id="google/gemma-4-e4b-it",
            backend="unsloth_studio",
            airgap_permitted=True,
            min_vram_gb=3.6,
            spdx_license="Apache-2.0",
            capabilities=("vision", "xray_explanation", "schematic_ocr", "airgap"),
        ),
        ModelRegistryEntry(
            key="molmo2-8b",
            family="ocr_vision",
            role="diagram",
            display_name="Molmo 2 8B Pointing & Schematic Pinout VLM",
            unsloth_id=None,
            mlx_id=None,
            upstream_id="allenai/Molmo2-8B",
            backend="local",
            airgap_permitted=True,
            min_vram_gb=6.5,
            spdx_license="Apache-2.0",
            capabilities=("diagram", "pointing", "airgap"),
        ),
        # --- Embedders & Rerankers (CocoIndex 1.4 + LanceDB v2.2) ---
        ModelRegistryEntry(
            key="google/embeddinggemma-2",
            family="embedder",
            role="default",
            display_name="EmbeddingGemma 2 (768-d Matryoshka bfloat16)",
            unsloth_id=None,
            mlx_id=None,
            upstream_id="google/embeddinggemma-2",
            backend="local",
            airgap_permitted=True,
            min_vram_gb=0.8,
            spdx_license="Apache-2.0",
            capabilities=("embedding", "matryoshka", "airgap"),
        ),
        ModelRegistryEntry(
            key="BAAI/bge-m3",
            family="embedder",
            role="multilingual",
            display_name="BGE-M3 1024-d Dense+Sparse Multilingual Embedder",
            unsloth_id=None,
            mlx_id=None,
            upstream_id="BAAI/bge-m3",
            backend="local",
            airgap_permitted=True,
            min_vram_gb=1.4,
            spdx_license="MIT",
            languages=("en", "de", "ja", "fr", "zh", "ga", "cy", "gd"),
            capabilities=("embedding", "multilingual", "airgap"),
        ),
        ModelRegistryEntry(
            key="BAAI/bge-reranker-v2-m3",
            family="rerank",
            role="default",
            display_name="BGE Reranker v2 M3 (Local Cross-Encoder)",
            unsloth_id=None,
            mlx_id=None,
            upstream_id="BAAI/bge-reranker-v2-m3",
            backend="local",
            airgap_permitted=True,
            min_vram_gb=1.2,
            spdx_license="Apache-2.0",
            capabilities=("rerank", "airgap"),
        ),
        # --- Voice / Defence Wargaming Audio (`a176bba9`) ---
        ModelRegistryEntry(
            key="whisper-large-v3-turbo-int8",
            family="voice",
            role="default",
            display_name="Faster-Whisper Large-v3-Turbo INT8 (Wired Real-Time Wargaming ASR)",
            unsloth_id=None,
            mlx_id=None,
            upstream_id="openai/whisper-large-v3-turbo",
            backend="local",
            airgap_permitted=True,
            min_vram_gb=2.2,
            spdx_license="MIT",
            notes="Real-time low-latency streaming ASR for >=18 wired channels (a176bba9).",
            capabilities=("asr", "streaming", "airgap"),
        ),
        ModelRegistryEntry(
            key="pyannote-diarization-3.1-wired",
            family="voice",
            role="diarization",
            display_name="Pyannote Speaker Diarization 3.1 (60-Player Roster Embeddings)",
            unsloth_id=None,
            mlx_id=None,
            upstream_id="pyannote/speaker-diarization-3.1",
            backend="local",
            airgap_permitted=True,
            min_vram_gb=1.5,
            spdx_license="MIT",
            capabilities=("diarization", "speaker_embedding", "airgap"),
        ),
    )


class UnifiedModelRegistry:
    """Centralized, air-gap-aware model registry for the HMGCC Co-Creation platform."""

    _ROLE_ALIASES: ClassVar[dict[tuple[str, str], str]] = {
        ("text_llm", "default"): "gemini-4-neon-aistudio",
        ("text_llm", "strong"): "gemini-4-carbon-aistudio",
        ("text_llm", "reasoning"): "gemini-4-carbon-aistudio",
        ("text_llm", "long_context"): "gemini-4-carbon-aistudio",
        ("text_llm", "fast"): "gemini-4-hydrogen-aistudio",
        ("text_llm", "lite"): "gemini-4-hydrogen-aistudio",
        ("text_llm", "airgap_default"): "gemma-4-e4b",
        ("text_llm", "airgap_strong"): "gemma-4-26b-a4b",
        ("ocr_vision", "tier1_heavy"): "gemma-4-26b-a4b-vision",
        ("ocr_vision", "airgap_default"): "gemma-4-e4b-vision",
        ("voice", "asr"): "whisper-large-v3-turbo-int8",
    }

    def __init__(self, entries: tuple[ModelRegistryEntry, ...] | None = None) -> None:
        raw = entries if entries is not None else _default_entries()
        self._entries: dict[str, ModelRegistryEntry] = {e.key: e for e in raw}

    def __contains__(self, key: object) -> bool:
        return isinstance(key, str) and key in self._entries

    def __getitem__(self, key: str) -> ModelRegistryEntry:
        return self._entries[key]

    def __len__(self) -> int:
        return len(self._entries)

    def __iter__(self) -> Iterator[str]:
        return iter(self._entries)

    def get(self, key: str, default: ModelRegistryEntry | None = None) -> ModelRegistryEntry | None:
        return self._entries.get(key, default)

    def keys(self) -> tuple[str, ...]:
        return tuple(self._entries.keys())

    def values(self) -> tuple[ModelRegistryEntry, ...]:
        return tuple(self._entries.values())

    def items(self) -> tuple[tuple[str, ModelRegistryEntry], ...]:
        return tuple(self._entries.items())

    def filter(
        self,
        family: ModelFamily | None = None,
        *,
        role: str | None = None,
        available: bool | None = None,
        airgap_permitted: bool | None = None,
        max_vram_gb: float | None = None,
        profile: ModelProfile | None = None,
    ) -> list[ModelRegistryEntry]:
        """Filter models by family, role, availability, air-gap safety, and VRAM budget."""
        active_profile = profile or os.environ.get("MODEL_PROFILE", "ultra")
        results: list[ModelRegistryEntry] = []
        for entry in self._entries.values():
            if family is not None and entry.family != family:
                continue
            if role is not None and entry.role != role:
                continue
            if available is not None and entry.available != available:
                continue
            if airgap_permitted is not None and entry.airgap_permitted != airgap_permitted:
                continue
            if max_vram_gb is not None and entry.min_vram_gb > max_vram_gb:
                continue
            if entry.profile != "both" and entry.profile != active_profile:
                continue
            results.append(entry)
        return sorted(results, key=lambda e: (e.family, e.role, e.key))

    def airgap_safe_models(self, *, max_vram_gb: float | None = None) -> list[ModelRegistryEntry]:
        """Return all active models approved for disconnected Zone B on-premises execution."""
        return self.filter(available=True, airgap_permitted=True, max_vram_gb=max_vram_gb)

    def resolve(
        self,
        family: ModelFamily,
        role: str = "default",
        *,
        airgap_only: bool = False,
        max_vram_gb: float | None = None,
    ) -> str:
        """Resolve a canonical model key for `(family, role)`."""
        if airgap_only:
            if family == "text_llm":
                if max_vram_gb is not None and max_vram_gb <= 8.0:
                    return "gemma-4-e4b" if max_vram_gb >= 3.4 else "gemma-4-e2b"
                if role in ("fast", "lite", "fallback_light", "airgap_default"):
                    return "gemma-4-e4b"
                if role in ("edge", "fallback_edge"):
                    return "gemma-4-e2b"
                if role in ("medium", "fallback_medium"):
                    return "gemma-4-12b"
                return "gemma-4-26b-a4b"
            if family == "ocr_vision":
                if max_vram_gb is not None and max_vram_gb <= 8.0:
                    return "gemma-4-e4b-vision"
                if role == "diagram":
                    return "molmo2-8b"
                return "gemma-4-26b-a4b-vision"

        alias = self._ROLE_ALIASES.get((family, role))
        if alias is not None and alias in self._entries and self._entries[alias].available:
            entry = self._entries[alias]
            if not airgap_only or entry.airgap_permitted:
                return entry.key

        for entry in self._entries.values():
            if not entry.available or entry.family != family or entry.role != role:
                continue
            if airgap_only and not entry.airgap_permitted:
                continue
            if max_vram_gb is not None and entry.min_vram_gb > max_vram_gb:
                continue
            return entry.key

        msg = f"No active model in MODEL_REGISTRY for family={family!r}, role={role!r}, airgap_only={airgap_only}"
        raise KeyError(msg)

    def summary(self) -> dict[str, Any]:
        """Return dashboard summary counts by family and air-gap readiness."""
        by_family: dict[str, int] = {}
        for entry in self._entries.values():
            by_family[entry.family] = by_family.get(entry.family, 0) + 1
        return {
            "total": len(self._entries),
            "by_family": by_family,
            "available": sum(1 for e in self._entries.values() if e.available),
            "airgap_permitted": sum(1 for e in self._entries.values() if e.airgap_permitted),
        }


MODEL_REGISTRY = UnifiedModelRegistry()

TEXT_MODELS: dict[str, ModelRegistryEntry] = {
    e.key: e for e in MODEL_REGISTRY.filter(family="text_llm")
}
VISION_MODELS: dict[str, ModelRegistryEntry] = {
    e.key: e for e in MODEL_REGISTRY.filter(family="ocr_vision")
}
AUDIO_MODELS: dict[str, ModelRegistryEntry] = {
    e.key: e for e in MODEL_REGISTRY.filter(family="voice")
}


def model_for(
    family: ModelFamily,
    role: str = "default",
    *,
    airgap_only: bool = False,
    max_vram_gb: float | None = None,
) -> str:
    """Resolve a canonical model key for `(family, role)`."""
    return MODEL_REGISTRY.resolve(
        family, role, airgap_only=airgap_only, max_vram_gb=max_vram_gb
    )


def filter_models(
    family: ModelFamily | None = None,
    *,
    role: str | None = None,
    available: bool | None = None,
    airgap_permitted: bool | None = None,
    max_vram_gb: float | None = None,
) -> list[ModelRegistryEntry]:
    """Filter `MODEL_REGISTRY` entries."""
    return MODEL_REGISTRY.filter(
        family,
        role=role,
        available=available,
        airgap_permitted=airgap_permitted,
        max_vram_gb=max_vram_gb,
    )


__all__ = [
    "AUDIO_MODELS",
    "CLASSICAL_OCR",
    "EMBEDDING_GEMMA_2_SPEC",
    "FALLBACK_CHAIN_TEXT_LLM",
    "FALLBACK_CHAIN_VISION_LLM",
    "GOOGLE_AI_ULTRA_MODELS",
    "LOCAL_AIRGAP_MODELS",
    "MODEL_REGISTRY",
    "TEXT_MODELS",
    "VISION_MODELS",
    "ModelFamily",
    "ModelProfile",
    "ModelRegistryEntry",
    "ModelRole",
    "UnifiedModelRegistry",
    "filter_models",
    "model_for",
]
