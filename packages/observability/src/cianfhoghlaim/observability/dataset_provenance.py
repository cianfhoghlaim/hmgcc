"""Backward-compatible re-export shim for `hmgcc_platform.observability.dataset_provenance`."""
from __future__ import annotations

import importlib as _importlib

_target = _importlib.import_module("hmgcc_platform.observability.dataset_provenance")
__all__ = list(getattr(_target, "__all__", [k for k in vars(_target) if not k.startswith("__")]))
globals().update({k: getattr(_target, k) for k in vars(_target) if not k.startswith("__")})


def __getattr__(name: str) -> object:
    return getattr(_target, name)
