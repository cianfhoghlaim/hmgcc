"""Offline-Capable Multi-Backend Document, Schematic & Datasheet OCR Ensemble Router.

Designed for HMGCC Co-Creation air-gapped workflows:
  - Counterfeit Phone Finder (`78b7c162`): OEM self-service repair manual PDFs,
    Fairphone PCB schematics, and FCC `KDB 726920` internal teardown sheets.
  - Smart Personal Assistant for Security Researchers (`4b8684bb` / `2df27754`):
    multimodal machine manuals, wiring diagrams, pinout datasheets, handwritten
    lab notes, UK RTAU cultural/linguistic document coverage bias detection (Q15/Q114),
    and explicit low-confidence abstention flagging (Q83).
"""

from __future__ import annotations

import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from enum import StrEnum

from ..models.model_registry import CLASSICAL_OCR, MODEL_REGISTRY


class OCRBackendKind(StrEnum):
    """Local offline-safe OCR / VLM backends."""

    DOCLING_LOCAL = "docling-v2"
    PADDLE_SCHEMATIC = "paddleocr-vl"
    DOTS_DATASHEET = "dots-ocr"
    GEMMA4_VISION_LOCAL = "gemma-4-e4b-vision"
    DETERMINISTIC_TEXT_LAYER = "deterministic-text-layer"


class DocumentInputKind(StrEnum):
    """Supported technical document modalities."""

    PDF_MANUAL = "pdf_manual"
    PCB_SCHEMATIC = "pcb_schematic"
    DATASHEET_TABLE = "datasheet_table"
    HANDWRITTEN_ANNOTATION = "handwritten_annotation"
    TEARDOWN_PHOTO = "teardown_photo"


class BiasAlertMode(StrEnum):
    """HMGCC `2df27754` Q114 RTAU bias alerting posture."""

    PRO_ACTIVE = "Pro-active"
    SUGGESTIVE = "Suggestive"
    OFF = "OFF"


@dataclass(frozen=True)
class OCRBlock:
    """Single extracted text/schematic block with spatial provenance."""

    block_id: str
    page_number: int
    block_type: str
    text: str
    confidence: float
    detected_designators: tuple[str, ...]
    detected_interfaces: tuple[str, ...]


@dataclass(frozen=True)
class LanguageCoverageBiasReport:
    """UK RTAU linguistic & origin coverage report (`2df27754` Q15 / Q114)."""

    manufacturer_country: str
    expected_primary_language: str
    language_distribution: dict[str, float]
    alert_mode: BiasAlertMode
    bias_alert_triggered: bool
    summary_message: str


@dataclass(frozen=True)
class OCREnsembleResult:
    """Consensus extraction output from `OfflineOCREnsembleRouter`."""

    document_id: str
    input_kind: DocumentInputKind
    selected_backends: tuple[OCRBackendKind, ...]
    selected_vlm_key: str
    airgap_enforced: bool
    blocks: tuple[OCRBlock, ...]
    hardware_designators: tuple[str, ...]
    hardware_interfaces: tuple[str, ...]
    consensus_confidence: float
    requires_more_source_data: bool
    abstention_reason: str | None


_DESIGNATOR_RE = re.compile(r"\b(?:U|IC|CN|J|SW|LED|TP|L|C|R|Q|BGA|BMS)\d{1,4}[A-Z]?\b")
_INTERFACE_RE = re.compile(
    r"\b(?:JTAG|SWD|UART|SPI|I2C|I3C|USB-C|MIPI|PCIE|CAN|MODBUS|ETHERNET|RS-485|GPIO|QSPI)\b",
    re.IGNORECASE,
)

_COUNTRY_TO_LANG: dict[str, str] = {
    "NL": "nl",
    "NETHERLANDS": "nl",
    "DE": "de",
    "GERMANY": "de",
    "JP": "ja",
    "JAPAN": "ja",
    "FR": "fr",
    "FRANCE": "fr",
    "CN": "zh",
    "CHINA": "zh",
    "TW": "zh",
    "KR": "ko",
    "GB": "en",
    "UK": "en",
    "IE": "en",
    "US": "en",
}


def compute_language_coverage_bias(
    *,
    manufacturer_country: str,
    doc_language_counts: Mapping[str, int],
    alert_mode: BiasAlertMode | str = BiasAlertMode.PRO_ACTIVE,
) -> LanguageCoverageBiasReport:
    """Detect missing native-language OEM documentation per HMGCC `2df27754` Q15 & Q114."""
    mode = alert_mode if isinstance(alert_mode, BiasAlertMode) else BiasAlertMode(str(alert_mode))
    country_norm = manufacturer_country.strip().upper()
    expected_lang = _COUNTRY_TO_LANG.get(country_norm, "en")

    total = max(sum(max(0, v) for v in doc_language_counts.values()), 1)
    dist = {
        lang.lower(): round(max(0, count) / float(total), 4)
        for lang, count in sorted(doc_language_counts.items())
    }
    native_share = dist.get(expected_lang, 0.0)

    if mode == BiasAlertMode.OFF:
        triggered = False
    elif expected_lang != "en" and native_share < 0.15:
        triggered = True
    else:
        triggered = False

    if triggered:
        coverage_str = " / ".join(f"{k.upper()} {v:.0%}" for k, v in dist.items()) or "NONE"
        msg = (
            f"[{mode.value} RTAU Bias Alert] Manufacturer origin={country_norm} expects "
            f"primary language '{expected_lang}', but loaded corpus coverage is [{coverage_str}] "
            f"({expected_lang.upper()} {native_share:.0%}). Local vendor errata or schematics may be omitted."
        )
    else:
        msg = f"Corpus language distribution aligned with manufacturer origin ({country_norm})."

    return LanguageCoverageBiasReport(
        manufacturer_country=country_norm,
        expected_primary_language=expected_lang,
        language_distribution=dist,
        alert_mode=mode,
        bias_alert_triggered=triggered,
        summary_message=msg,
    )


class OfflineOCREnsembleRouter:
    """Selects air-gap-safe OCR/VLM backends and extracts structured hardware blocks."""

    def __init__(
        self,
        *,
        airgap_only: bool = True,
        max_vram_gb: float = 8.0,
        abstention_confidence_floor: float = 0.60,
    ) -> None:
        self.airgap_only = airgap_only
        self.max_vram_gb = max_vram_gb
        self.abstention_confidence_floor = abstention_confidence_floor

    def select_backends(
        self,
        input_kind: DocumentInputKind | str,
    ) -> tuple[tuple[OCRBackendKind, ...], str]:
        """Choose classical + VLM backends fitting `max_vram_gb` and `airgap_only`."""
        kind = (
            input_kind
            if isinstance(input_kind, DocumentInputKind)
            else DocumentInputKind(str(input_kind))
        )
        vlm_role = "diagram" if kind == DocumentInputKind.PCB_SCHEMATIC else "default"
        vlm_key = MODEL_REGISTRY.resolve(
            "ocr_vision",
            vlm_role,
            airgap_only=self.airgap_only,
            max_vram_gb=self.max_vram_gb,
        )

        if kind == DocumentInputKind.PCB_SCHEMATIC:
            backends = (OCRBackendKind.PADDLE_SCHEMATIC, OCRBackendKind.GEMMA4_VISION_LOCAL)
        elif kind == DocumentInputKind.DATASHEET_TABLE:
            backends = (OCRBackendKind.DOCLING_LOCAL, OCRBackendKind.DOTS_DATASHEET)
        elif kind in (DocumentInputKind.HANDWRITTEN_ANNOTATION, DocumentInputKind.TEARDOWN_PHOTO):
            backends = (OCRBackendKind.GEMMA4_VISION_LOCAL, OCRBackendKind.PADDLE_SCHEMATIC)
        else:
            backends = (OCRBackendKind.DOCLING_LOCAL, OCRBackendKind.DETERMINISTIC_TEXT_LAYER)

        # Verify all classical backends respect airgap constraint
        for b in backends:
            spec = CLASSICAL_OCR.get(b.value)
            if self.airgap_only and spec is not None and not spec.get("airgap_ready", False):
                msg = f"OCR backend {b.value} is not approved for air-gapped operation."
                raise PermissionError(msg)

        return (backends, vlm_key)

    def extract_from_text_pages(
        self,
        document_id: str,
        pages: Sequence[str],
        *,
        input_kind: DocumentInputKind | str = DocumentInputKind.PDF_MANUAL,
        simulated_scan_quality: float = 0.92,
    ) -> OCREnsembleResult:
        """Run deterministic offline extraction across pre-extracted or OCR'd document pages."""
        kind = (
            input_kind
            if isinstance(input_kind, DocumentInputKind)
            else DocumentInputKind(str(input_kind))
        )
        backends, vlm_key = self.select_backends(kind)

        blocks: list[OCRBlock] = []
        all_designators: set[str] = set()
        all_interfaces: set[str] = set()

        for page_idx, raw_page in enumerate(pages, start=1):
            cleaned = raw_page.strip()
            if not cleaned:
                continue
            designators = tuple(sorted(set(_DESIGNATOR_RE.findall(cleaned))))
            interfaces = tuple(sorted({m.upper() for m in _INTERFACE_RE.findall(cleaned)}))
            all_designators.update(designators)
            all_interfaces.update(interfaces)

            density_factor = min(1.0, len(cleaned) / 40.0)
            block_conf = round(float(max(0.1, min(0.99, simulated_scan_quality * density_factor))), 4)
            blocks.append(
                OCRBlock(
                    block_id=f"{document_id}_p{page_idx:03d}_b01",
                    page_number=page_idx,
                    block_type="schematic_netlist" if designators else "prose_or_table",
                    text=cleaned,
                    confidence=block_conf,
                    detected_designators=designators,
                    detected_interfaces=interfaces,
                )
            )

        if not blocks:
            return OCREnsembleResult(
                document_id=document_id,
                input_kind=kind,
                selected_backends=backends,
                selected_vlm_key=vlm_key,
                airgap_enforced=self.airgap_only,
                blocks=(),
                hardware_designators=(),
                hardware_interfaces=(),
                consensus_confidence=0.0,
                requires_more_source_data=True,
                abstention_reason="Not enough information: document contains zero readable OCR blocks.",
            )

        mean_conf = round(sum(b.confidence for b in blocks) / len(blocks), 4)
        needs_more = mean_conf < self.abstention_confidence_floor
        reason = (
            f"Not enough information: OCR consensus confidence {mean_conf:.2f} below "
            f"threshold {self.abstention_confidence_floor:.2f}; request higher-DPI scan or schematic."
            if needs_more
            else None
        )

        return OCREnsembleResult(
            document_id=document_id,
            input_kind=kind,
            selected_backends=backends,
            selected_vlm_key=vlm_key,
            airgap_enforced=self.airgap_only,
            blocks=tuple(blocks),
            hardware_designators=tuple(sorted(all_designators)),
            hardware_interfaces=tuple(sorted(all_interfaces)),
            consensus_confidence=mean_conf,
            requires_more_source_data=needs_more,
            abstention_reason=reason,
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
