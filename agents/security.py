"""Standalone RBAC `ClearanceScope` zero-egress policy & ADK 2.16 HITL confirmation guards.

Enforces sovereign air-gap security across the HMGCC platform:
- `ClearanceScope.PUBLIC`: permits Tier 1-3 model chain (Gemini 4 -> Vertex AI -> local Gemma 4)
- `ClearanceScope.INTERNAL` & `ClearanceScope.RESTRICTED`: fail-closed zero external cloud egress;
  strictly requires local Tier-3 Unsloth Studio Gemma 4 (`http://localhost:8888/v1` or local LAN/vSphere)
- `require_hitl_confirmation` / `wrap_adk_hitl_tool`: human-in-the-loop operator confirmation checkpoint
  before executing CyberChef inspection, Stroom audit queries, or handover actions.
"""
from __future__ import annotations

import contextlib
import contextvars
import functools
import inspect
import ipaddress
import os
import uuid
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass
from datetime import UTC, datetime
from enum import StrEnum
from typing import Any
from urllib.parse import urlparse


class ClearanceScope(StrEnum):
    """Data classification & model-egress clearance scope for HMGCC agents."""

    PUBLIC = "public"
    INTERNAL = "internal"
    RESTRICTED = "restricted"


class ClearanceViolationError(PermissionError):
    """Raised when an internal/restricted workload attempts external cloud egress or unauthorized clearance."""

    def __init__(
        self,
        message: str,
        *,
        additional_data: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message)
        self.additional_data = dict(additional_data or {})


class HITLConfirmationRequiredError(PermissionError):
    """Raised when an unconfirmed HITL-protected tool is invoked with `raise_on_unconfirmed=True`."""


CLEARANCE_RANK: dict[ClearanceScope, int] = {
    ClearanceScope.PUBLIC: 0,
    ClearanceScope.INTERNAL: 1,
    ClearanceScope.RESTRICTED: 2,
}

LOCAL_TIER3_GEMMA4_MODELS: frozenset[str] = frozenset(
    {
        "gemma-4-26b-a4b",
        "gemma-4-12b",
        "gemma-4-e4b",
        "gemma-4-e2b",
        "gemma-4-26B-A4B",
        "gemma-4-12B",
        "gemma-4-E4B",
        "gemma-4-E2B",
        "local/unsloth/gemma-4-26b-a4b",
        "local/unsloth/gemma-4-12b",
        "local/unsloth/gemma-4-e4b",
        "local/unsloth/gemma-4-e2b",
        "local/ocr/gemma-4-26B-A4B-vision",
    }
)

PUBLIC_FALLBACK_CHAIN: tuple[str, ...] = (
    "gemini-4-neon-aistudio",
    "gemini-4-carbon-aistudio",
    "gemini-4-hydrogen-aistudio",
    "gemma-4-26b-a4b",
    "gemma-4-e4b",
)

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

CLEARANCE_SCOPE_VAR: contextvars.ContextVar[ClearanceScope] = contextvars.ContextVar(
    "hmgcc_clearance_scope",
    default=ClearanceScope.PUBLIC,
)
_CLEARANCE_EXPLICIT_VAR: contextvars.ContextVar[bool] = contextvars.ContextVar(
    "hmgcc_clearance_explicit",
    default=False,
)
HITL_CONFIRMED_VAR: contextvars.ContextVar[bool] = contextvars.ContextVar(
    "hmgcc_hitl_confirmed",
    default=False,
)


def normalize_clearance_scope(scope: ClearanceScope | str | None) -> ClearanceScope:
    """Normalize a string or enum into a validated `ClearanceScope`."""
    if scope is None:
        return CLEARANCE_SCOPE_VAR.get()
    if isinstance(scope, ClearanceScope):
        return scope
    try:
        return ClearanceScope(str(scope).strip().lower())
    except ValueError as exc:
        msg = f"Invalid clearance scope {scope!r}; expected one of {[s.value for s in ClearanceScope]}"
        raise ValueError(msg) from exc


def clearance_satisfies(
    active_scope: ClearanceScope | str | None,
    required_scope: ClearanceScope | str,
) -> bool:
    """Return True iff `active_scope` meets or exceeds `required_scope` (`public` < `internal` < `restricted`)."""
    active = normalize_clearance_scope(active_scope)
    required = normalize_clearance_scope(required_scope)
    return CLEARANCE_RANK[active] >= CLEARANCE_RANK[required]


def min_clearance_scope(
    first: ClearanceScope | str,
    second: ClearanceScope | str,
) -> ClearanceScope:
    """Return the lower (least-privileged) of two clearance scopes."""
    s1 = normalize_clearance_scope(first)
    s2 = normalize_clearance_scope(second)
    return s1 if CLEARANCE_RANK[s1] <= CLEARANCE_RANK[s2] else s2


def enforce_clearance_scope(
    required_scope: ClearanceScope | str,
    *,
    active_scope: ClearanceScope | str | None = None,
    model_id: str | None = None,
    base_url: str | None = None,
) -> ClearanceScope:
    """Validate active clearance, model ID, and endpoint URL fail-closed."""
    resolved_active = normalize_clearance_scope(active_scope)
    resolved_required = normalize_clearance_scope(required_scope)
    if not clearance_satisfies(resolved_active, resolved_required):
        msg = (
            f"ClearanceScope.{resolved_required.name} required, "
            f"but active scope is ClearanceScope.{resolved_active.name}."
        )
        raise ClearanceViolationError(msg)
    if model_id is not None:
        validate_model_for_clearance(model_id, resolved_active, base_url=base_url)
    elif (
        base_url is not None
        and resolved_active in (ClearanceScope.INTERNAL, ClearanceScope.RESTRICTED)
        and not is_local_unsloth_endpoint(base_url)
    ):
        msg = f"ClearanceScope.{resolved_active.name} forbids external cloud egress to {base_url!r}."
        raise ClearanceViolationError(msg)
    return resolved_active


def enforce_minimum_clearance(
    scope: ClearanceScope | str | None,
    minimum_scope: ClearanceScope | str,
    *,
    persona: str,
) -> ClearanceScope:
    """Validate that a persona agent meets its minimum required `ClearanceScope`."""
    req_min = normalize_clearance_scope(minimum_scope)
    resolved = req_min if scope is None else normalize_clearance_scope(scope)
    if not clearance_satisfies(resolved, req_min):
        msg = (
            f"Persona {persona!r} requires at least ClearanceScope.{req_min.name}; "
            f"downgrade to ClearanceScope.{resolved.name} is forbidden."
        )
        raise ClearanceViolationError(msg)
    return resolved


def resolve_effective_clearance_scope(
    explicit_scope: ClearanceScope | str | None = None,
    *,
    tool_context: Any = None,
    agent_scope: ClearanceScope | str | None = None,
    strict_agent_ceiling: bool = True,
) -> ClearanceScope:
    """Resolve the active clearance scope from call args, ADK ToolContext, ContextVar, and agent ceiling."""
    candidate: ClearanceScope | None = None
    if explicit_scope is not None:
        candidate = normalize_clearance_scope(explicit_scope)
    elif tool_context is not None:
        state = getattr(tool_context, "state", None)
        if isinstance(state, dict) and state.get("clearance_scope") is not None:
            candidate = normalize_clearance_scope(state["clearance_scope"])

    if candidate is None:
        if _CLEARANCE_EXPLICIT_VAR.get():
            candidate = CLEARANCE_SCOPE_VAR.get()
        elif agent_scope is not None:
            candidate = normalize_clearance_scope(agent_scope)
        else:
            candidate = CLEARANCE_SCOPE_VAR.get()

    if strict_agent_ceiling and agent_scope is not None:
        return min_clearance_scope(candidate, agent_scope)
    return candidate


@contextlib.contextmanager
def clearance_context(scope: ClearanceScope | str) -> Iterator[ClearanceScope]:
    """Context manager setting the active RBAC `ClearanceScope` for the current execution."""
    normalized = normalize_clearance_scope(scope)
    scope_token = CLEARANCE_SCOPE_VAR.set(normalized)
    explicit_token = _CLEARANCE_EXPLICIT_VAR.set(True)
    try:
        yield normalized
    finally:
        _CLEARANCE_EXPLICIT_VAR.reset(explicit_token)
        CLEARANCE_SCOPE_VAR.reset(scope_token)


@contextlib.contextmanager
def hitl_approved(approved: bool = True) -> Iterator[bool]:
    """Context manager granting explicit human-in-the-loop tool confirmation."""
    token = HITL_CONFIRMED_VAR.set(approved)
    try:
        yield approved
    finally:
        HITL_CONFIRMED_VAR.reset(token)


def is_local_unsloth_endpoint(url: str) -> bool:
    """Return True strictly if `url` resolves to a local / loopback / private-LAN host (zero cloud egress)."""
    if not url:
        return False
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https"):
        return False
    host = (parsed.hostname or "").strip().lower()
    if not host:
        return False
    if host in _LOCAL_CONTAINER_HOSTS or host.endswith(".local") or host.endswith(".internal"):
        return True
    try:
        ip = ipaddress.ip_address(host)
        return ip.is_loopback or ip.is_private or ip.is_link_local
    except ValueError:
        return False


@dataclass(frozen=True)
class ClearancePolicy:
    """Evaluated RBAC model routing policy for a given `ClearanceScope`."""

    scope: ClearanceScope
    allow_cloud_egress: bool
    allowed_models: tuple[str, ...]
    primary_model: str
    base_url: str


def resolve_model_for_clearance(
    scope: ClearanceScope | str | None = None,
    *,
    role: str = "default",
) -> str:
    """Resolve a canonical model key honoring RBAC `ClearanceScope`."""
    resolved_scope = normalize_clearance_scope(scope)
    clean_role = role.strip().lower() if role else "default"

    if resolved_scope == ClearanceScope.PUBLIC:
        if clean_role in {"strong", "pro", "reasoning", "architecture"}:
            return "gemini-4-carbon-aistudio"
        if clean_role in {"fast", "lite", "sweep"}:
            return "gemini-4-hydrogen-aistudio"
        return "gemini-4-neon-aistudio"

    if clean_role in {"fast", "lite", "fallback_light", "gemma-4-e4b", "laptop_4gb"}:
        return "gemma-4-e4b"
    if clean_role in {"edge", "fallback_edge", "gemma-4-e2b"}:
        return "gemma-4-e2b"
    if clean_role in {"medium", "fallback_medium", "gemma-4-12b"}:
        return "gemma-4-12b"
    return "gemma-4-26b-a4b"


def validate_model_for_clearance(
    model_id: str,
    scope: ClearanceScope | str | None = None,
    *,
    base_url: str | None = None,
) -> None:
    """Validate that `model_id` and `base_url` comply with `scope`; raise `ClearanceViolationError` on breach."""
    resolved_scope = normalize_clearance_scope(scope)
    if resolved_scope == ClearanceScope.PUBLIC:
        return

    if model_id not in LOCAL_TIER3_GEMMA4_MODELS:
        msg = (
            f"ClearanceScope.{resolved_scope.name} forbids cloud/non-Gemma4 model {model_id!r}. "
            "Only local Tier 3 Unsloth Studio Gemma 4 models are permitted."
        )
        raise ClearanceViolationError(msg)

    if base_url is not None and not is_local_unsloth_endpoint(base_url):
        msg = f"ClearanceScope.{resolved_scope.name} forbids external cloud egress to {base_url!r}."
        raise ClearanceViolationError(msg)


def get_clearance_policy(
    scope: ClearanceScope | str | None = None,
    *,
    role: str = "default",
    unsloth_base_url: str | None = None,
) -> ClearancePolicy:
    """Compute the canonical RBAC `ClearancePolicy` for `scope`."""
    resolved_scope = normalize_clearance_scope(scope)
    local_url = unsloth_base_url or os.getenv("UNSLOTH_BASE_URL", "http://localhost:8888/v1")

    if resolved_scope == ClearanceScope.PUBLIC:
        primary = resolve_model_for_clearance(resolved_scope, role=role)
        return ClearancePolicy(
            scope=resolved_scope,
            allow_cloud_egress=True,
            allowed_models=tuple(dict.fromkeys((*PUBLIC_FALLBACK_CHAIN, primary))),
            primary_model=primary,
            base_url=os.getenv("LITELLM_BASE_URL", local_url),
        )

    if not is_local_unsloth_endpoint(local_url):
        msg = (
            f"ClearanceScope.{resolved_scope.name} forbids external cloud endpoint {local_url!r}; "
            "UNSLOTH_BASE_URL must target a local Unsloth Studio host (e.g. http://localhost:8888/v1)."
        )
        raise ClearanceViolationError(msg)

    primary = resolve_model_for_clearance(resolved_scope, role=role)
    return ClearancePolicy(
        scope=resolved_scope,
        allow_cloud_egress=False,
        allowed_models=("gemma-4-26b-a4b", "gemma-4-12b", "gemma-4-e4b", "gemma-4-e2b"),
        primary_model=primary,
        base_url=local_url,
    )


def _is_tool_context_confirmed(tool_name: str, tool_context: Any) -> bool:
    if tool_context is None:
        return False
    confirmation = getattr(tool_context, "tool_confirmation", None)
    if confirmation is not None:
        if getattr(confirmation, "confirmed", False) is True:
            return True
        if isinstance(confirmation, dict) and confirmation.get("confirmed") is True:
            return True
    state = getattr(tool_context, "state", None)
    if isinstance(state, dict):
        if state.get("hitl_confirmed") is True:
            return True
        approvals = state.get("hitl_approvals")
        if isinstance(approvals, dict) and approvals.get(tool_name) is True:
            return True
    return False


def _build_hitl_checkpoint_payload(
    tool_name: str,
    *,
    reason: str,
    action_label: str,
    tool_context: Any = None,
) -> dict[str, Any]:
    checkpoint_id = f"hitl_{uuid.uuid4().hex[:12]}"
    if tool_context is not None and callable(getattr(tool_context, "request_confirmation", None)):
        with contextlib.suppress(Exception):
            tool_context.request_confirmation(
                hint=reason,
                payload={"tool": tool_name, "checkpoint_id": checkpoint_id, "action_label": action_label},
            )
    return {
        "status": "hitl_confirmation_required",
        "confirmed": False,
        "tool": tool_name,
        "action_label": action_label,
        "reason": reason,
        "checkpoint_id": checkpoint_id,
        "requested_at": datetime.now(UTC).isoformat(),
    }


def _copy_security_metadata(source: Any, target: Any) -> None:
    for attr in (
        "__required_clearance_scope__",
        "__hitl_confirmation_required__",
        "__hitl_reason__",
        "__hitl_action_label__",
        "requires_hitl_confirmation",
    ):
        val = getattr(source, attr, None)
        if val is not None and getattr(target, attr, None) is None:
            setattr(target, attr, val)


def require_clearance_scope(
    required_scope: ClearanceScope | str,
) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Decorator enforcing `ClearanceScope` RBAC before a sensitive tool or helper executes."""
    normalized_required = normalize_clearance_scope(required_scope)

    def _decorator(target: Callable[..., Any]) -> Callable[..., Any]:
        tool_name = target.__name__
        sig = inspect.signature(target)
        accepts_scope = "clearance_scope" in sig.parameters
        accepts_ctx = "tool_context" in sig.parameters
        accepts_var_kw = any(
            p.kind == inspect.Parameter.VAR_KEYWORD for p in sig.parameters.values()
        )

        def _prepare(args: tuple[Any, ...], kwargs: dict[str, Any]) -> tuple[ClearanceScope, dict[str, Any]]:
            call_kwargs = dict(kwargs)
            explicit_scope = call_kwargs.get("clearance_scope")
            if not accepts_scope and not accepts_var_kw:
                call_kwargs.pop("clearance_scope", None)
            tool_ctx = call_kwargs.get("tool_context")
            if not accepts_ctx and not accepts_var_kw:
                call_kwargs.pop("tool_context", None)

            active_scope = resolve_effective_clearance_scope(explicit_scope, tool_context=tool_ctx)
            if not clearance_satisfies(active_scope, normalized_required):
                msg = (
                    f"Tool {tool_name!r} requires ClearanceScope.{normalized_required.name} "
                    f"but active scope is ClearanceScope.{active_scope.name}."
                )
                raise ClearanceViolationError(msg)
            return active_scope, call_kwargs

        if inspect.iscoroutinefunction(target):
            @functools.wraps(target)
            async def _async_wrapper(*args: Any, **kwargs: Any) -> Any:
                active_scope, call_kwargs = _prepare(args, kwargs)
                with clearance_context(active_scope):
                    return await target(*args, **call_kwargs)

            _async_wrapper.__required_clearance_scope__ = normalized_required  # type: ignore[attr-defined]
            _copy_security_metadata(target, _async_wrapper)
            return _async_wrapper

        @functools.wraps(target)
        def _sync_wrapper(*args: Any, **kwargs: Any) -> Any:
            active_scope, call_kwargs = _prepare(args, kwargs)
            with clearance_context(active_scope):
                return target(*args, **call_kwargs)

        _sync_wrapper.__required_clearance_scope__ = normalized_required  # type: ignore[attr-defined]
        _copy_security_metadata(target, _sync_wrapper)
        return _sync_wrapper

    return _decorator


def require_hitl_confirmation(
    *,
    action_label: str | None = None,
    reason: str | None = None,
    raise_on_unconfirmed: bool = False,
) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Decorator enforcing ADK 2.16 human-in-the-loop confirmation before execution."""

    def _decorator(target: Callable[..., Any]) -> Callable[..., Any]:
        tool_name = target.__name__
        label = action_label or tool_name
        prompt_reason = reason or f"Operator confirmation required before executing {tool_name!r}."
        sig = inspect.signature(target)
        accepts_hitl = "hitl_confirmed" in sig.parameters
        accepts_ctx = "tool_context" in sig.parameters
        accepts_var_kw = any(
            p.kind == inspect.Parameter.VAR_KEYWORD for p in sig.parameters.values()
        )

        def _check(kwargs: dict[str, Any]) -> tuple[bool, Any, dict[str, Any]]:
            call_kwargs = dict(kwargs)
            explicit_confirmed = call_kwargs.get("hitl_confirmed") is True
            if not accepts_hitl and not accepts_var_kw:
                call_kwargs.pop("hitl_confirmed", None)
            tool_ctx = call_kwargs.get("tool_context")
            if not accepts_ctx and not accepts_var_kw:
                call_kwargs.pop("tool_context", None)

            confirmed = (
                explicit_confirmed
                or HITL_CONFIRMED_VAR.get() is True
                or _is_tool_context_confirmed(tool_name, tool_ctx)
            )
            return confirmed, tool_ctx, call_kwargs

        if inspect.iscoroutinefunction(target):
            @functools.wraps(target)
            async def _async_wrapper(*args: Any, **kwargs: Any) -> Any:
                confirmed, tool_ctx, call_kwargs = _check(kwargs)
                if not confirmed:
                    if raise_on_unconfirmed:
                        raise HITLConfirmationRequiredError(prompt_reason)
                    return _build_hitl_checkpoint_payload(
                        tool_name,
                        reason=prompt_reason,
                        action_label=label,
                        tool_context=tool_ctx,
                    )
                with hitl_approved(True):
                    return await target(*args, **call_kwargs)

            _async_wrapper.__hitl_confirmation_required__ = True  # type: ignore[attr-defined]
            _async_wrapper.__hitl_reason__ = prompt_reason  # type: ignore[attr-defined]
            _async_wrapper.__hitl_action_label__ = label  # type: ignore[attr-defined]
            _async_wrapper.requires_hitl_confirmation = True  # type: ignore[attr-defined]
            _copy_security_metadata(target, _async_wrapper)
            return _async_wrapper

        @functools.wraps(target)
        def _sync_wrapper(*args: Any, **kwargs: Any) -> Any:
            confirmed, tool_ctx, call_kwargs = _check(kwargs)
            if not confirmed:
                if raise_on_unconfirmed:
                    raise HITLConfirmationRequiredError(prompt_reason)
                return _build_hitl_checkpoint_payload(
                    tool_name,
                    reason=prompt_reason,
                    action_label=label,
                    tool_context=tool_ctx,
                )
            with hitl_approved(True):
                return target(*args, **call_kwargs)

        _sync_wrapper.__hitl_confirmation_required__ = True  # type: ignore[attr-defined]
        _sync_wrapper.__hitl_reason__ = prompt_reason  # type: ignore[attr-defined]
        _sync_wrapper.__hitl_action_label__ = label  # type: ignore[attr-defined]
        _sync_wrapper.requires_hitl_confirmation = True  # type: ignore[attr-defined]
        _copy_security_metadata(target, _sync_wrapper)
        return _sync_wrapper

    return _decorator


def wrap_adk_hitl_tool(
    func: Callable[..., Any],
    *,
    clearance_scope: ClearanceScope | str = ClearanceScope.INTERNAL,
) -> Any:
    """Wrap `func` in `google.adk.tools.FunctionTool` when available, preserving security attributes."""
    resolved_scope = normalize_clearance_scope(clearance_scope)
    try:
        from google.adk.tools import FunctionTool

        tool = FunctionTool(func=func)
    except Exception:
        tool = func
    with contextlib.suppress(Exception):
        tool.__required_clearance_scope__ = resolved_scope  # type: ignore[attr-defined]
        _copy_security_metadata(func, tool)
    return tool


def select_tools_for_clearance(
    scope: ClearanceScope | str | None,
    *,
    public_tools: Iterable[Any] = (),
    internal_tools: Iterable[Any] = (),
    restricted_tools: Iterable[Any] = (),
) -> list[Any]:
    """Return tools permitted for `scope` (`public` <= `internal` <= `restricted`)."""
    resolved = normalize_clearance_scope(scope)
    selected: list[Any] = [*public_tools]
    if clearance_satisfies(resolved, ClearanceScope.INTERNAL):
        selected.extend(internal_tools)
    if clearance_satisfies(resolved, ClearanceScope.RESTRICTED):
        selected.extend(restricted_tools)
    seen: set[int] = set()
    unique: list[Any] = []
    for t in selected:
        if id(t) not in seen:
            seen.add(id(t))
            unique.append(t)
    return unique


__all__ = [
    "CLEARANCE_RANK",
    "CLEARANCE_SCOPE_VAR",
    "HITL_CONFIRMED_VAR",
    "LOCAL_TIER3_GEMMA4_MODELS",
    "PUBLIC_FALLBACK_CHAIN",
    "ClearancePolicy",
    "ClearanceScope",
    "ClearanceViolationError",
    "HITLConfirmationRequiredError",
    "clearance_context",
    "clearance_satisfies",
    "enforce_clearance_scope",
    "enforce_minimum_clearance",
    "get_clearance_policy",
    "hitl_approved",
    "is_local_unsloth_endpoint",
    "min_clearance_scope",
    "normalize_clearance_scope",
    "require_clearance_scope",
    "require_hitl_confirmation",
    "resolve_effective_clearance_scope",
    "resolve_model_for_clearance",
    "select_tools_for_clearance",
    "validate_model_for_clearance",
    "wrap_adk_hitl_tool",
]
