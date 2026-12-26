"""Unified Model Registry & 3-tier routing surface for the standalone HMGCC platform."""

from __future__ import annotations

from .model_registry import (
    AUDIO_MODELS,
    CLASSICAL_OCR,
    EMBEDDING_GEMMA_2_SPEC,
    FALLBACK_CHAIN_TEXT_LLM,
    FALLBACK_CHAIN_VISION_LLM,
    GOOGLE_AI_ULTRA_MODELS,
    LOCAL_AIRGAP_MODELS,
    MODEL_REGISTRY,
    TEXT_MODELS,
    VISION_MODELS,
    ModelFamily,
    ModelProfile,
    ModelRegistryEntry,
    ModelRole,
    UnifiedModelRegistry,
    filter_models,
    model_for,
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
