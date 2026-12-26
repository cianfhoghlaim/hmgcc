"""Ensure standalone `/Users/cianmacandeisigh/dev/hmgcc` root takes precedence during pytest collection."""

from __future__ import annotations

import sys
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parents[2]
_TESTS_DIR = Path(__file__).resolve().parents[1]

# Remove `tests/` from `sys.path[0]` if pytest prepend-mode inserted it, so `tests/meaisinfhoghlaim`
# never shadows the top-level `meaisinfhoghlaim` package.
sys.path[:] = [p for p in sys.path if Path(p or ".").resolve() != _TESTS_DIR]
if str(_REPO_ROOT) in sys.path:
    sys.path.remove(str(_REPO_ROOT))
sys.path.insert(0, str(_REPO_ROOT))

_existing = sys.modules.get("meaisinfhoghlaim")
if _existing is not None:
    _mod_file = Path(getattr(_existing, "__file__", "") or "").resolve()
    if not str(_mod_file).startswith(str(_REPO_ROOT / "meaisinfhoghlaim")):
        for _k in [k for k in sys.modules if k == "meaisinfhoghlaim" or k.startswith("meaisinfhoghlaim.")]:
            sys.modules.pop(_k, None)
