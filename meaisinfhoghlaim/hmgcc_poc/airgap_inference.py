"""Air-Gapped Zone B Forensics Inference Wrapper (`airgap_inference.py`).

Enforces `ClearanceScope` (`INTERNAL` / `RESTRICTED` fail-closed zero cloud egress)
via standalone `agents.security` (with a built-in zero-dependency fallback so
`meaisinfhoghlaim` functions identically even before `agents.security` is loaded).
"""

from __future__ import annotations

import contextlib
import ipaddress
import json
import os
import urllib.error
import urllib.request
from collections.abc import Iterator
from enum import StrEnum
from typing import Any
from urllib.parse import urlparse

from ..models.model_registry import MODEL_REGISTRY
from .models import (
    AirgappedInspectionReport,
    SyntheticXRayScan,
    VerificationArtifacts,
    XRayInspectionVerdict,
)
from .topological_verifier import MacroTopologicalVerifier

# -----------------------------------------------------------------------------
# Standalone `agents.security` Bridge + Inline Fail-Closed Fallback
# -----------------------------------------------------------------------------

_LOCAL_CONTAINER_HOSTS: frozenset[str] = frozenset(
    {
        "localhost",
        "127.0.0.1",
        "::1",
        "host.docker.internal",
        "unsloth",
        "unsloth-studio",
        "unsloth-serve",
        "hmgcc-gemma-unsloth",
        "llama-swap",
    }
)

_PERMITTED_LOCAL_GEMMA4_IDS: frozenset[str] = frozenset(
    {
        "gemma-4-26b-a4b",
        "gemma-4-12b",
        "gemma-4-e4b",
        "gemma-4-e2b",
        "gemma-4-26B-A4B",
        "gemma-4-12B",
        "gemma-4-E4B",
        "gemma-4-E2B",
        "gemma-4-26b-a4b-vision",
        "gemma-4-e4b-vision",
        "local/unsloth/gemma-4-26b-a4b",
        "local/unsloth/gemma-4-12b",
        "local/unsloth/gemma-4-e4b",
        "local/unsloth/gemma-4-e2b",
    }
)


class _FallbackClearanceScope(StrEnum):
    PUBLIC = "public"
    INTERNAL = "internal"
    RESTRICTED = "restricted"


class _FallbackClearanceViolationError(PermissionError):
    """Raised when an internal/restricted workload attempts external cloud egress."""


def _fallback_is_local_unsloth_endpoint(url: str) -> bool:
    if not url:
        return False
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https"):
        return False
    host = (parsed.hostname or "").strip().lower()
    if not host:
        return False
    if host in _LOCAL_CONTAINER_HOSTS or host.endswith((".local", ".internal")):
        return True
    try:
        ip = ipaddress.ip_address(host)
        return ip.is_loopback or ip.is_private or ip.is_link_local
    except ValueError:
        return False


try:
    from agents.security import (  # type: ignore[import-not-found]
        ClearanceScope,
        ClearanceViolationError,
    )
    from agents.security import (  # type: ignore[import-not-found]
        is_local_unsloth_endpoint as _agents_is_local_endpoint,
    )
except ImportError:
    ClearanceScope = _FallbackClearanceScope  # type: ignore[misc,assignment]
    ClearanceViolationError = _FallbackClearanceViolationError  # type: ignore[misc,assignment]
    _agents_is_local_endpoint = None


def is_local_unsloth_endpoint(url: str) -> bool:
    """Return True strictly if `url` resolves to a loopback/local enclave host (zero cloud egress)."""
    if _agents_is_local_endpoint is not None:
        return bool(_agents_is_local_endpoint(url))
    return _fallback_is_local_unsloth_endpoint(url)


def normalize_clearance_scope(scope: Any) -> ClearanceScope:
    """Normalize string or enum into `ClearanceScope`."""
    if scope is None:
        return ClearanceScope.INTERNAL
    if isinstance(scope, ClearanceScope):
        return scope
    return ClearanceScope(str(scope).strip().lower())


def validate_model_for_clearance(
    model_id: str,
    scope: Any,
    *,
    base_url: str | None = None,
) -> None:
    """Fail-closed check ensuring `INTERNAL`/`RESTRICTED` scopes never use cloud models or URLs."""
    resolved = normalize_clearance_scope(scope)
    if resolved.value == "public":
        return

    entry = MODEL_REGISTRY.get(model_id)
    is_permitted = model_id in _PERMITTED_LOCAL_GEMMA4_IDS or (
        entry is not None and entry.available and entry.airgap_permitted and "gemma-4" in entry.key.lower()
    )
    if not is_permitted:
        msg = (
            f"ClearanceScope.{resolved.name} forbids cloud/non-Gemma4 model {model_id!r}. "
            "Only local Tier-3 Unsloth Studio Gemma 4 models are permitted."
        )
        raise ClearanceViolationError(msg)

    if base_url is not None and not is_local_unsloth_endpoint(base_url):
        msg = f"ClearanceScope.{resolved.name} forbids external cloud egress to {base_url!r}."
        raise ClearanceViolationError(msg)


@contextlib.contextmanager
def _active_clearance_guard(scope: ClearanceScope) -> Iterator[ClearanceScope]:
    try:
        from agents.security import clearance_context  # type: ignore[import-not-found]

        with clearance_context(scope):
            yield scope
            return
    except ImportError:
        pass
    yield scope


DEFAULT_LOCAL_UNSLOTH_URL = "http://localhost:8888/v1"
DEFAULT_LOCAL_GEMMA4_MODEL = "gemma-4-e4b"


def synthesize_deterministic_forensic_narrative(verdict: XRayInspectionVerdict) -> str:
    """Synthesize a grounded, non-hallucinating operator report from topological telemetry."""
    lines: list[str] = [
        f"[OFFICIAL // AIR-GAPPED INSPECTION REPORT] Scan ID: {verdict.scan_id}",
        (
            f"1. Make/Model Identification: Predicted '{verdict.predicted_make_model}' "
            f"({verdict.predicted_manufacturer}) at {verdict.make_model_confidence:.1%} confidence "
            f"(Declared Manifest: '{verdict.declared_make_model}', Match={verdict.make_model_match})."
        ),
        (
            f"2. Screening Disposition: {verdict.disposition.value} "
            f"(Overall Confidence={verdict.overall_confidence:.1%}, "
            f"Anomaly Score={verdict.anomaly_score:.3f}, "
            f"Graph Edit Distance={verdict.topological_graph_edit_distance})."
        ),
    ]
    if not verdict.findings and verdict.make_model_match:
        lines.append(
            "3. Physical & Topological Verification: Dual-energy Beer-Lambert attenuation and "
            "Z-effective spatial profiles across battery pouch, BMS IC, main PCB, RF shield can, "
            "security silicon, and camera module conform to golden OEM ECAD baseline. Clear to release."
        )
    else:
        if not verdict.make_model_match:
            lines.append(
                "3. Manifest Spoofing Alert: Internal PCB, battery, and camera macro-topology "
                f"contradict declared '{verdict.declared_make_model}' manifest — consistent with "
                "counterfeit housing / ODM board substitution."
            )
        for idx, finding in enumerate(verdict.findings, start=1):
            b = finding.bbox
            lines.append(
                f"   Finding {idx} [{finding.severity} / {finding.category.value}]: "
                f"bbox=({b.x_min},{b.y_min})-({b.x_max},{b.y_max}), "
                f"confidence={finding.confidence:.1%}, "
                f"delta_tau={finding.mean_residual_attenuation:+.3f}, "
                f"peak_delta_Z={finding.peak_z_effective_delta:+.1f}. {finding.rationale}"
            )
        lines.append(
            "4. Operator Action: Hold parcel for physical secondary inspection; review crimson "
            "bounding-box heatmap overlay and log event to Stroom OFFICIAL audit trail."
        )
    lines.append(
        f"5. Provenance & Governance: tier={verdict.provenance.license_tier.value}, "
        f"deliverable_to_hmgcc={verdict.provenance.deliverable_to_hmgcc}, "
        f"scope={verdict.clearance_scope}."
    )
    return "\n".join(lines)


class AirgappedForensicsInterpreter:
    """Zone-B air-gapped inspection engine enforcing `ClearanceScope` zero cloud egress."""

    def __init__(
        self,
        *,
        clearance_scope: Any = None,
        base_url: str | None = None,
        model_id: str = DEFAULT_LOCAL_GEMMA4_MODEL,
        verifier: MacroTopologicalVerifier | None = None,
        probe_timeout_seconds: float = 0.12,
    ) -> None:
        self.clearance_scope = normalize_clearance_scope(
            ClearanceScope.INTERNAL if clearance_scope is None else clearance_scope
        )
        self.base_url = base_url or os.getenv("UNSLOTH_BASE_URL", DEFAULT_LOCAL_UNSLOTH_URL)
        self.model_id = model_id
        self.verifier = verifier or MacroTopologicalVerifier()
        self.probe_timeout_seconds = probe_timeout_seconds

        self._enforce_egress_guard(
            scope=self.clearance_scope,
            target_url=self.base_url,
            target_model=self.model_id,
        )

    @staticmethod
    def _enforce_egress_guard(
        *,
        scope: Any,
        target_url: str,
        target_model: str,
    ) -> None:
        """Raise `ClearanceViolationError` fail-closed if scope is INTERNAL/RESTRICTED and target is non-local."""
        resolved = normalize_clearance_scope(scope)
        # Re-import agents.security dynamically if it became available after module import
        active_exc_cls: type[Exception] = ClearanceViolationError
        try:
            from agents.security import (  # type: ignore[import-not-found]
                ClearanceViolationError as _LiveExc,
            )

            active_exc_cls = _LiveExc
        except ImportError:
            pass

        if resolved.value in ("internal", "restricted"):
            if not is_local_unsloth_endpoint(target_url):
                msg = (
                    f"ClearanceScope.{resolved.name} strictly forbids external cloud egress to {target_url!r}. "
                    "Air-gapped HMGCC hardware forensics must target local Tier-3 Unsloth Studio Gemma 4 (:8888)."
                )
                raise active_exc_cls(msg)
            try:
                validate_model_for_clearance(target_model, resolved, base_url=target_url)
            except PermissionError as exc:
                if not isinstance(exc, active_exc_cls):
                    raise active_exc_cls(str(exc)) from exc
                raise

    def _query_local_gemma4(
        self,
        verdict: XRayInspectionVerdict,
    ) -> tuple[str | None, str | None]:
        """Query local Unsloth Studio Gemma 4 on `:8888/v1/chat/completions` if reachable."""
        self._enforce_egress_guard(
            scope=self.clearance_scope,
            target_url=self.base_url,
            target_model=self.model_id,
        )
        endpoint = self.base_url.rstrip("/") + "/chat/completions"
        self._enforce_egress_guard(
            scope=self.clearance_scope,
            target_url=endpoint,
            target_model=self.model_id,
        )
        payload = {
            "model": self.model_id,
            "temperature": 0.1,
            "max_tokens": 280,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are an air-gapped OFFICIAL UK customs & hardware forensics assistant. "
                        "Summarize the structured X-ray inspection telemetry factually in 4 concise bullet points "
                        "without inventing unmeasured micro-component details."
                    ),
                },
                {
                    "role": "user",
                    "content": json.dumps(verdict.model_dump(mode="json"), indent=2),
                },
            ],
        }
        req = urllib.request.Request(
            endpoint,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {os.getenv('UNSLOTH_API_KEY', 'local-unsloth')}",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=max(0.12, self.probe_timeout_seconds)) as resp:
                body = json.loads(resp.read().decode("utf-8"))
                choices = body.get("choices") or []
                if choices:
                    content = (choices[0].get("message") or {}).get("content")
                    if isinstance(content, str) and content.strip():
                        return (content.strip(), None)
                return (None, "Local Unsloth Studio returned empty completion; used deterministic fallback.")
        except (OSError, urllib.error.URLError, ValueError) as exc:
            return (None, f"Local Unsloth Studio request failed ({exc}); used deterministic fallback.")

    def inspect_scan(
        self,
        scan: SyntheticXRayScan,
        *,
        declared_model_id: str | None = None,
        attempt_local_llm: bool = True,
        override_scope: Any = None,
        override_base_url: str | None = None,
        override_model_id: str | None = None,
    ) -> tuple[AirgappedInspectionReport, VerificationArtifacts]:
        """Run full air-gapped topological verification + optional local Gemma 4 narrative synthesis."""
        active_scope = (
            normalize_clearance_scope(override_scope)
            if override_scope is not None
            else self.clearance_scope
        )
        target_url = override_base_url if override_base_url is not None else self.base_url
        target_model = override_model_id if override_model_id is not None else self.model_id

        self._enforce_egress_guard(
            scope=active_scope,
            target_url=target_url,
            target_model=target_model,
        )

        allow_egress = active_scope.value == "public"
        allowed_models = (
            [e.key for e in MODEL_REGISTRY.filter(family="text_llm")]
            if allow_egress
            else ["gemma-4-26b-a4b", "gemma-4-12b", "gemma-4-e4b", "gemma-4-e2b"]
        )

        with _active_clearance_guard(active_scope):
            artifacts = self.verifier.verify_scan(
                scan,
                declared_model_id=declared_model_id,
                clearance_scope=active_scope.value,
            )
            verdict = artifacts.verdict

            used_live_llm = False
            fallback_reason: str | None = None
            narrative: str | None = None

            if attempt_local_llm:
                temp_interpreter = (
                    self
                    if (
                        active_scope == self.clearance_scope
                        and target_url == self.base_url
                        and target_model == self.model_id
                    )
                    else AirgappedForensicsInterpreter(
                        clearance_scope=active_scope,
                        base_url=target_url,
                        model_id=target_model,
                        verifier=self.verifier,
                        probe_timeout_seconds=self.probe_timeout_seconds,
                    )
                )
                narrative, fallback_reason = temp_interpreter._query_local_gemma4(verdict)
                if narrative is not None:
                    used_live_llm = True
                    verdict = verdict.model_copy(
                        update={"inference_backend": f"local_unsloth_{target_model}"}
                    )
                    artifacts = VerificationArtifacts(
                        verdict=verdict,
                        residual_heatmap=artifacts.residual_heatmap,
                        z_effective_delta_map=artifacts.z_effective_delta_map,
                        anomaly_saliency_map=artifacts.anomaly_saliency_map,
                        annotated_overlay_rgb=artifacts.annotated_overlay_rgb,
                        observed_components=artifacts.observed_components,
                        observed_edges=artifacts.observed_edges,
                    )
            else:
                fallback_reason = "attempt_local_llm=False (pure deterministic offline mode)."

            if narrative is None:
                narrative = synthesize_deterministic_forensic_narrative(verdict)

            report = AirgappedInspectionReport(
                verdict=verdict,
                analyst_narrative=narrative,
                clearance_scope=active_scope.value,
                allow_cloud_egress=allow_egress,
                target_endpoint=target_url,
                selected_model=target_model,
                used_live_local_gemma4=used_live_llm,
                fallback_reason=fallback_reason,
                metadata={
                    "policy_allowed_models": allowed_models,
                    "zero_cloud_egress_enforced": not allow_egress,
                },
            )
            return (report, artifacts)


def run_airgapped_inspection(
    scan: SyntheticXRayScan,
    *,
    declared_model_id: str | None = None,
    clearance_scope: Any = None,
    base_url: str | None = None,
    model_id: str = DEFAULT_LOCAL_GEMMA4_MODEL,
    attempt_local_llm: bool = True,
    **kwargs: Any,
) -> tuple[AirgappedInspectionReport, VerificationArtifacts]:
    """Convenience entrypoint for single-call air-gapped X-ray verification."""
    interpreter = AirgappedForensicsInterpreter(
        clearance_scope=clearance_scope,
        base_url=base_url,
        model_id=model_id,
        **kwargs,
    )
    return interpreter.inspect_scan(
        scan,
        declared_model_id=declared_model_id,
        attempt_local_llm=attempt_local_llm,
    )
