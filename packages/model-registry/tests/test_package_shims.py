"""Unit tests verifying all 8 HMGCC workspace packages and cianfhoghlaim.* compatibility shims."""

from __future__ import annotations

import importlib
import importlib.util
from pathlib import Path

import pytest

PACKAGES_ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize(
    ("pkg_dir", "subpackage"),
    [
        ("model-registry", "model_registry"),
        ("dlt-common", "dlt_common"),
        ("agui-bridge", "agui_bridge"),
        ("observability", "observability"),
        ("theming", "theming"),
        ("fleet", "fleet"),
        ("oss-browser", "oss_browser"),
        ("codeolas", "codeolas"),
    ],
)
def test_hmgcc_platform_and_cianfhoghlaim_shims_match(pkg_dir: str, subpackage: str) -> None:
    canonical = importlib.import_module(f"hmgcc_platform.{subpackage}")
    assert canonical is not None

    # Load the in-repo compatibility shim directly so foreign editable .pth hooks cannot shadow it
    shim_init = PACKAGES_ROOT / pkg_dir / "src" / "cianfhoghlaim" / subpackage / "__init__.py"
    assert shim_init.is_file()
    spec = importlib.util.spec_from_file_location(f"_hmgcc_shim_{subpackage}", shim_init)
    assert spec is not None and spec.loader is not None
    local_shim = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(local_shim)

    for symbol in getattr(canonical, "__all__", []):
        assert getattr(local_shim, symbol) is getattr(canonical, symbol)

    # Also confirm `import cianfhoghlaim.<subpackage>` succeeds seamlessly
    imported_shim = importlib.import_module(f"cianfhoghlaim.{subpackage}")
    assert imported_shim is not None


def test_offline_mode_honours_hmgcc_env_and_zone_b(monkeypatch: pytest.MonkeyPatch) -> None:
    from hmgcc_platform.model_registry import is_offline_mode, is_zone_b_private

    monkeypatch.setenv("HMGCC_OFFLINE_MODE", "false")
    monkeypatch.delenv("CIANFHOGHLAIM_OFFLINE_ONLY", raising=False)
    assert is_offline_mode(None) is False
    assert is_zone_b_private(Path("/Users/cianmacandeisigh/dev/stedding/hmgcc/sample.pdf")) is True
    assert is_zone_b_private("hmgcc_corpus_raw/78b7c162.pdf") is True
    assert is_offline_mode("stedding/hmgcc/sample.pdf") is True

    monkeypatch.setenv("HMGCC_OFFLINE_MODE", "true")
    assert is_offline_mode(None) is True
