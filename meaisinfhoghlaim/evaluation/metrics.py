"""Offline-capable evaluation helpers for X-ray detection, bounding-box IoU, calibration, and grounded RAG.

Supports both HMGCC Counterfeit Phone Finder (`78b7c162`) vision/topological metrics
and HMGCC Smart Personal Assistant (`4b8684bb` / `2df27754` Q83) groundedness,
citation faithfulness, and calibrated abstention-over-hallucination scoring.
"""

from __future__ import annotations

import re
from collections.abc import Sequence
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class BinaryClassificationMetrics:
    """Precision, recall, F1, specificity, false-positive rate, and accuracy."""

    true_positives: int
    true_negatives: int
    false_positives: int
    false_negatives: int
    precision: float
    recall: float
    f1_score: float
    specificity: float
    false_positive_rate: float
    accuracy: float


@dataclass(frozen=True)
class GroundedEvalResult:
    """Offline RAGAS-equivalent groundedness & calibrated abstention score."""

    answer_faithfulness: float
    context_precision: float
    citation_coverage: float
    abstained_appropriately: bool
    hallucination_flagged: bool
    overall_quality_score: float


def compute_binary_classification_metrics(
    y_true: Sequence[bool],
    y_pred: Sequence[bool],
) -> BinaryClassificationMetrics:
    """Compute deterministic binary detection metrics."""
    if len(y_true) != len(y_pred):
        msg = f"Length mismatch: len(y_true)={len(y_true)} != len(y_pred)={len(y_pred)}"
        raise ValueError(msg)
    tp = sum(1 for t, p in zip(y_true, y_pred, strict=True) if t and p)
    tn = sum(1 for t, p in zip(y_true, y_pred, strict=True) if (not t) and (not p))
    fp = sum(1 for t, p in zip(y_true, y_pred, strict=True) if (not t) and p)
    fn = sum(1 for t, p in zip(y_true, y_pred, strict=True) if t and (not p))

    precision = tp / max(tp + fp, 1)
    recall = tp / max(tp + fn, 1)
    f1 = (2.0 * precision * recall) / max(precision + recall, 1e-9)
    specificity = tn / max(tn + fp, 1)
    fpr = fp / max(fp + tn, 1)
    acc = (tp + tn) / max(len(y_true), 1)

    return BinaryClassificationMetrics(
        true_positives=tp,
        true_negatives=tn,
        false_positives=fp,
        false_negatives=fn,
        precision=round(precision, 4),
        recall=round(recall, 4),
        f1_score=round(f1, 4),
        specificity=round(specificity, 4),
        false_positive_rate=round(fpr, 4),
        accuracy=round(acc, 4),
    )


def compute_expected_calibration_error(
    confidences: Sequence[float],
    correctness: Sequence[bool],
    *,
    num_bins: int = 10,
) -> float:
    """Compute Expected Calibration Error (ECE) in `[0.0, 1.0]` across `num_bins`."""
    if not confidences:
        return 0.0
    if len(confidences) != len(correctness):
        msg = "confidences and correctness sequences must have equal length."
        raise ValueError(msg)

    confs = np.clip(np.asarray(confidences, dtype=np.float64), 0.0, 1.0)
    corr = np.asarray(correctness, dtype=np.float64)
    edges = np.linspace(0.0, 1.0, num_bins + 1)
    ece = 0.0
    n = float(len(confs))
    for b_idx in range(num_bins):
        lo, hi = edges[b_idx], edges[b_idx + 1]
        mask = (confs >= lo) & (confs <= hi if b_idx == num_bins - 1 else confs < hi)
        count = int(np.count_nonzero(mask))
        if count == 0:
            continue
        avg_conf = float(np.mean(confs[mask]))
        avg_acc = float(np.mean(corr[mask]))
        ece += (count / n) * abs(avg_acc - avg_conf)
    return round(float(ece), 4)


def compute_bbox_iou(
    box_a: tuple[int, int, int, int],
    box_b: tuple[int, int, int, int],
) -> float:
    """Compute 2D Intersection-over-Union (IoU) between `(x_min, y_min, x_max, y_max)` boxes."""
    ax0, ay0, ax1, ay1 = box_a
    bx0, by0, bx1, by1 = box_b
    ix0, iy0 = max(ax0, bx0), max(ay0, by0)
    ix1, iy1 = min(ax1, bx1), min(ay1, by1)
    inter = max(0, ix1 - ix0) * max(0, iy1 - iy0)
    if inter == 0:
        return 0.0
    area_a = max(0, ax1 - ax0) * max(0, ay1 - ay0)
    area_b = max(0, bx1 - bx0) * max(0, by1 - by0)
    return round(float(inter) / float(max(area_a + area_b - inter, 1)), 4)


_TOKEN_RE = re.compile(r"[A-Za-z0-9_.-]{3,}")
_ABSTENTION_MARKERS: tuple[str, ...] = (
    "not enough information",
    "insufficient source",
    "insufficient evidence",
    "require additional",
    "cannot verify",
    "abstain",
)


def evaluate_grounded_rag_response(
    *,
    answer_text: str,
    retrieved_contexts: Sequence[str],
    cited_source_ids: Sequence[str],
    available_source_ids: Sequence[str],
    insufficient_evidence_expected: bool = False,
) -> GroundedEvalResult:
    """Deterministic offline RAGAS-style faithfulness, context precision & Q83 abstention check."""
    lower_ans = answer_text.lower()
    abstained = any(marker in lower_ans for marker in _ABSTENTION_MARKERS)

    if insufficient_evidence_expected:
        abstained_ok = abstained
        faithfulness = 1.0 if abstained else 0.15
        return GroundedEvalResult(
            answer_faithfulness=faithfulness,
            context_precision=1.0 if not retrieved_contexts else 0.5,
            citation_coverage=1.0 if abstained else 0.0,
            abstained_appropriately=abstained_ok,
            hallucination_flagged=not abstained_ok,
            overall_quality_score=round(faithfulness, 4),
        )

    ctx_tokens = {
        tok.lower()
        for ctx in retrieved_contexts
        for tok in _TOKEN_RE.findall(ctx)
    }
    ans_tokens = [tok.lower() for tok in _TOKEN_RE.findall(answer_text)]
    stop = {
        "the",
        "and",
        "for",
        "with",
        "that",
        "this",
        "from",
        "are",
        "was",
        "were",
        "have",
        "has",
        "into",
        "over",
    }
    content_tokens = [t for t in ans_tokens if t not in stop]
    if not content_tokens:
        faithfulness = 0.0
    else:
        supported = sum(1 for t in content_tokens if t in ctx_tokens)
        faithfulness = round(supported / len(content_tokens), 4)

    avail_set = set(available_source_ids)
    valid_citations = [cid for cid in cited_source_ids if cid in avail_set]
    citation_cov = (
        round(len(valid_citations) / max(len(cited_source_ids), 1), 4)
        if cited_source_ids
        else 0.0
    )

    if retrieved_contexts:
        relevant_ctx = sum(
            1
            for ctx in retrieved_contexts
            if len({t.lower() for t in _TOKEN_RE.findall(ctx)} & set(content_tokens)) >= 2
        )
        ctx_prec = round(relevant_ctx / len(retrieved_contexts), 4)
    else:
        ctx_prec = 0.0

    hallucination = (faithfulness < 0.45) or (bool(cited_source_ids) and citation_cov < 1.0)
    overall = round(0.50 * faithfulness + 0.25 * ctx_prec + 0.25 * citation_cov, 4)

    return GroundedEvalResult(
        answer_faithfulness=faithfulness,
        context_precision=ctx_prec,
        citation_coverage=citation_cov,
        abstained_appropriately=not abstained,
        hallucination_flagged=hallucination,
        overall_quality_score=overall,
    )


__all__ = [
    "BinaryClassificationMetrics",
    "GroundedEvalResult",
    "compute_bbox_iou",
    "compute_binary_classification_metrics",
    "compute_expected_calibration_error",
    "evaluate_grounded_rag_response",
]
