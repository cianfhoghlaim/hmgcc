"""Standalone HMGCC Co-Creation AI, Hardware Forensics, OCR & Wargaming Audio Substrate.

Subpackages:
  - `meaisinfhoghlaim.hmgcc_poc`: Beer-Lambert dual-energy X-ray synthesizer, 4-class
    procedural threat mutator, Macro-Topological Verifier, NEMA DICOS `.dcs` / HIF /
    TIFF / BMP / JPEG / PNG codecs, and fail-closed `ClearanceScope` air-gap wrapper.
  - `meaisinfhoghlaim.wargaming_audio`: Wired-only 18+-speaker / 60-player streaming
    diarizer, MoD acronym normalizer, deterministic PII redactor, BM25 transcript
    search, and OASIS ODF 1.3 `.odt` exporter (`a176bba9`).
  - `meaisinfhoghlaim.models`: Unified 3-tier `MODEL_REGISTRY` (Zone A Gemini 4 ->
    Vertex AI -> Zone B local Unsloth Gemma 4 `:8888`).
  - `meaisinfhoghlaim.ocr`: Offline multi-backend schematic & manual OCR ensemble
    with UK RTAU language-coverage bias alerting and calibrated abstention (`4b8684bb`).
  - `meaisinfhoghlaim.evaluation`: Precision/recall/F1, ECE calibration, bbox IoU,
    and offline RAGAS-equivalent groundedness & abstention metrics.
"""

from __future__ import annotations

from . import evaluation, hmgcc_poc, models, ocr, wargaming_audio

__all__ = [
    "evaluation",
    "hmgcc_poc",
    "models",
    "ocr",
    "wargaming_audio",
]
