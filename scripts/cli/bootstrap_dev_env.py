"""Stage 0 — Standalone HMGCC Development Environment & Runtime Doctor (`bootstrap_dev_env.py`).

Verifies that `/Users/cianmacandeisigh/dev/hmgcc` is 100% self-contained:
  1. Standalone `.venv` active with core data/ML/web packages importable.
  2. `baml_client` generated cleanly from `baml_src/`.
  3. `node_modules` installed for `@hmgcc/ic-ui-theme`, `@hmgcc/hono-api`, and `@hmgcc/console`.
  4. Gitignored `stedding/hmgcc_{datasets,lakehouse,poc_artifacts}` directories exist and are writable.
  5. Optional non-blocking probe of local Tier-3 Unsloth Studio Gemma 4 (`http://127.0.0.1:8888/v1/models`)
     and optional `gvxr` (`SimpleGVXR`) 3D X-ray projection binding.
"""
from __future__ import annotations

import argparse
import importlib
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_STEDDING_ROOT = REPO_ROOT.parent / "stedding"

REQUIRED_PYTHON_MODULES: tuple[str, ...] = (
    "numpy",
    "scipy",
    "PIL",
    "duckdb",
    "dlt",
    "lancedb",
    "dagster",
    "marimo",
    "fastapi",
    "uvicorn",
    "pydantic",
    "baml_py",
    "httpx",
    "yaml",
)

OPTIONAL_PYTHON_MODULES: tuple[str, ...] = (
    "gvxr",
    "cocoindex",
    "polars",
    "pyarrow",
)


def _probe_unsloth_local(base_url: str = "http://127.0.0.1:8888/v1") -> dict[str, Any]:
    url = f"{base_url.rstrip('/')}/models"
    try:
        req = urllib.request.Request(url, headers={"Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=1.5) as resp:
            payload = json.loads(resp.read().decode("utf-8", errors="replace"))
            models = [m.get("id", "") for m in payload.get("data", []) if isinstance(m, dict)]
            return {"reachable": True, "url": url, "models": models}
    except (urllib.error.URLError, TimeoutError, OSError, json.JSONDecodeError) as exc:
        return {
            "reachable": False,
            "url": url,
            "models": [],
            "fallback": "deterministic_offline_baml_narrative",
            "reason": str(exc),
        }


def run_environment_doctor(*, create_dirs: bool = True) -> dict[str, Any]:
    stedding_root = Path(os.environ.get("HMGCC_STEDDING_ROOT", str(DEFAULT_STEDDING_ROOT))).resolve()
    datasets_dir = Path(os.environ.get("HMGCC_DATASETS_DIR", str(stedding_root / "hmgcc_datasets"))).resolve()
    lakehouse_dir = Path(os.environ.get("HMGCC_LAKEHOUSE_DIR", str(stedding_root / "hmgcc_lakehouse"))).resolve()
    artifacts_dir = Path(os.environ.get("HMGCC_ARTIFACTS_DIR", str(stedding_root / "hmgcc_poc_artifacts"))).resolve()

    if create_dirs:
        for d in (datasets_dir, lakehouse_dir, lakehouse_dir / "lancedb", artifacts_dir):
            d.mkdir(parents=True, exist_ok=True)

    missing_required: list[str] = []
    present_required: list[str] = []
    for mod in REQUIRED_PYTHON_MODULES:
        try:
            importlib.import_module(mod)
            present_required.append(mod)
        except Exception:
            missing_required.append(mod)

    optional_status: dict[str, bool] = {}
    for mod in OPTIONAL_PYTHON_MODULES:
        try:
            importlib.import_module(mod)
            optional_status[mod] = True
        except Exception:
            optional_status[mod] = False

    venv_dir = REPO_ROOT / ".venv"
    node_modules_dir = REPO_ROOT / "node_modules"
    baml_client_py = REPO_ROOT / "baml_client"
    baml_client_ts = REPO_ROOT / "baml_client_ts"

    unsloth_probe = _probe_unsloth_local(
        os.environ.get("UNSLOTH_BASE_URL", "http://127.0.0.1:8888/v1")
    )

    checks = {
        "standalone_venv_present": venv_dir.is_dir(),
        "node_modules_present": node_modules_dir.is_dir(),
        "baml_client_generated": baml_client_py.is_dir() or baml_client_ts.is_dir(),
        "required_python_modules_ok": len(missing_required) == 0,
        "stedding_dirs_writable": all(
            d.is_dir() and os.access(d, os.W_OK)
            for d in (datasets_dir, lakehouse_dir, artifacts_dir)
        ),
    }

    return {
        "repo_root": str(REPO_ROOT),
        "python_executable": sys.executable,
        "checks": checks,
        "all_required_passed": all(checks.values()),
        "present_required_modules": present_required,
        "missing_required_modules": missing_required,
        "optional_modules": optional_status,
        "storage_paths": {
            "datasets_dir": str(datasets_dir),
            "lakehouse_dir": str(lakehouse_dir),
            "duckdb_path": str(lakehouse_dir / "hmgcc.duckdb"),
            "lancedb_dir": str(lakehouse_dir / "lancedb"),
            "artifacts_dir": str(artifacts_dir),
        },
        "local_unsloth_gemma4": unsloth_probe,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="HMGCC Stage 0 Standalone Dev Environment Doctor")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero if any required check fails.")
    parser.add_argument("--json", action="store_true", help="Output JSON only.")
    args = parser.parse_args(argv)

    report = run_environment_doctor(create_dirs=True)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(json.dumps(report, indent=2))

    if args.strict and not report["all_required_passed"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
