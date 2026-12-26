"""Offline multi-backend OCR & schematic ensemble router."""

from __future__ import annotations

from .ensemble_router import (
    BiasAlertMode,
    DocumentInputKind,
    LanguageCoverageBiasReport,
    OCRBackendKind,
    OCRBlock,
    OCREnsembleResult,
    OfflineOCREnsembleRouter,
    compute_language_coverage_bias,
)

__all__ = [
    "BiasAlertMode",
    "DocumentInputKind",
    "LanguageCoverageBiasReport",
    "OCRBackendKind",
    "OCRBlock",
    "OCREnsembleResult",
    "OfflineOCREnsembleRouter",
    "compute_language_coverage_bias",
]
