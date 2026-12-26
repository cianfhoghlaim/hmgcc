"""Backward-compatible re-export shim for `hmgcc_platform.model_registry.google_ai_primitives`."""
from __future__ import annotations

import importlib as _importlib

_target = _importlib.import_module("hmgcc_platform.model_registry.google_ai_primitives")
__all__ = list(getattr(_target, "__all__", [k for k in vars(_target) if not k.startswith("__")]))
globals().update({k: getattr(_target, k) for k in vars(_target) if not k.startswith("__")})


def __getattr__(name: str) -> object:
    return getattr(_target, name)
