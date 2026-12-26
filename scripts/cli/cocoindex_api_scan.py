#!/usr/bin/env python3
"""scripts/cli/cocoindex_api_scan.py — Standalone CocoIndex v1.4 AST conformance scanner for HMGCC."""

from __future__ import annotations

import ast
import importlib
import inspect
import sys
from pathlib import Path

import cocoindex
from cocoindex.connectors import localfs

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_ROOTS = ("cocoindex_flows", "packages", "agents", "orchestration", "scripts")
SKIP_PARTS = {".venv", "node_modules", "docs", "__pycache__", "target", "stedding", "hmgcc_corpus_raw"}
COCO_ALIASES = {"coco", "cocoindex", "_coco"}

WALK_DIR_KW = set(inspect.signature(localfs.walk_dir).parameters)
FN_KW = set(inspect.signature(cocoindex.fn).parameters) - {"fn"}
FN_ASYNC_ONLY = {"batching", "max_batch_size", "runner"}
COCO_ATTRS = set(dir(cocoindex)) | {"fn"}

_MISSING = object()
_EXTRA_MISSING = object()


def _is_coco(node: ast.AST) -> bool:
    return isinstance(node, ast.Name) and node.id in COCO_ALIASES


def _import_map(tree: ast.AST) -> dict[str, tuple[object, str]]:
    out: dict[str, tuple[object, str]] = {}
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.ImportFrom)
            and node.module
            and node.module.split(".")[0] == "cocoindex"
        ):
            try:
                mod = importlib.import_module(node.module)
            except ImportError:
                continue
            for a in node.names:
                obj: object = getattr(mod, a.name, None)
                if obj is None:
                    sub = f"{node.module}.{a.name}"
                    try:
                        obj = importlib.import_module(sub)
                    except ModuleNotFoundError as exc:
                        obj = (
                            _EXTRA_MISSING
                            if (exc.name or "").split(".")[0] != "cocoindex"
                            else _MISSING
                        )
                    except ImportError:
                        obj = _EXTRA_MISSING
                out[a.asname or a.name] = (obj, f"{node.module}.{a.name}")
    return out


def _check_sig(target: object, kws: set[str]) -> list[str]:
    try:
        sig = inspect.signature(target)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return []
    params = sig.parameters.values()
    if any(p.kind is inspect.Parameter.VAR_KEYWORD for p in params):
        return []
    return sorted(kws - set(sig.parameters))


def scan_file(path: Path) -> list[str]:
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except (SyntaxError, UnicodeDecodeError):
        return []

    out: list[str] = []
    imports = _import_map(tree)
    for alias, (obj, full) in list(imports.items()):
        if obj is _MISSING:
            out.append(f"{path}: import {full} does not exist in cocoindex {cocoindex.__version__}")
        elif obj is _EXTRA_MISSING:
            imports[alias] = (None, full)

    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Attribute)
            and _is_coco(node.value)
            and node.attr not in COCO_ATTRS
        ):
            out.append(
                f"{path}:{node.lineno}: coco.{node.attr} does not exist in cocoindex {cocoindex.__version__}"
            )
        if not isinstance(node, ast.Call):
            continue
        f = node.func
        kws = {k.arg for k in node.keywords if k.arg}
        name = f.attr if isinstance(f, ast.Attribute) else (f.id if isinstance(f, ast.Name) else "")
        if name == "walk_dir":
            for k in sorted(kws - WALK_DIR_KW):
                out.append(f"{path}:{node.lineno}: walk_dir() has no keyword {k!r}")
        if isinstance(f, ast.Attribute) and f.attr == "fn" and _is_coco(f.value):
            for k in sorted(kws & FN_ASYNC_ONLY):
                out.append(f"{path}:{node.lineno}: coco.fn({k}=) must be coco.fn.as_async({k}=)")
            for k in sorted(kws - FN_KW):
                out.append(f"{path}:{node.lineno}: coco.fn() has no keyword {k!r}")
        if isinstance(f, ast.Attribute) and f.attr == "App" and _is_coco(f.value):
            for k in sorted(kws & {"refresh_interval", "name"}):
                out.append(
                    f"{path}:{node.lineno}: coco.App() has no keyword {k!r} "
                    "(use coco.App(coco.AppConfig(name=...), main))"
                )

        target: object = None
        label = ""
        if isinstance(f, ast.Name) and f.id in imports and inspect.isclass(imports[f.id][0]):
            target, label = imports[f.id][0], imports[f.id][1]
        elif (
            isinstance(f, ast.Attribute)
            and isinstance(f.value, ast.Name)
            and f.value.id in imports
            and inspect.ismodule(imports[f.value.id][0])
        ):
            mod, full = imports[f.value.id]
            target = getattr(mod, f.attr, _MISSING)
            label = f"{full}.{f.attr}"
            if target is _MISSING:
                out.append(
                    f"{path}:{node.lineno}: {label} does not exist in cocoindex {cocoindex.__version__}"
                )
                target = None
        if target is not None and name != "walk_dir":
            for k in _check_sig(target, kws):
                out.append(f"{path}:{node.lineno}: {label}() has no keyword {k!r}")
    return out


def iter_files(args: list[str]) -> list[Path]:
    roots = (
        [Path(a) for a in args]
        if args
        else [REPO_ROOT / r for r in DEFAULT_ROOTS if (REPO_ROOT / r).exists()]
    )
    files: list[Path] = []
    for r in roots:
        if not r.exists():
            continue
        cands = [r] if r.is_file() else list(r.rglob("*.py"))
        files.extend(p for p in cands if not (set(p.parts) & SKIP_PARTS))
    return sorted(files)


def main(argv: list[str] | None = None) -> int:
    cli_args = sys.argv[1:] if argv is None else argv
    findings = [f for p in iter_files(cli_args) for f in scan_file(p)]
    for f in findings:
        print(f)
    print(f"cocoindex {cocoindex.__version__}: {len(findings)} finding(s)", file=sys.stderr)
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
