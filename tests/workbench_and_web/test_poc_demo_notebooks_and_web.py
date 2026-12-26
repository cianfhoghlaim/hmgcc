"""Verification suite for standalone HMGCC PoC CLI, 3 Marimo notebooks, repo linters & UKIC web console."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from agents.tools.hmgcc_integrations import (  # noqa: E402
    validate_bailo_card_v2,
    validate_gaffer_elements,
    validate_stroom_audit_event,
)
from meaisinfhoghlaim.hmgcc_poc import (  # noqa: E402
    ImplantThreatCategory,
    inspect_dicos_metadata,
    load_xray_image,
)
from meaisinfhoghlaim.wargaming_audio import inspect_odt_document  # noqa: E402
from scripts.cli.run_hmgcc_poc_demo import (  # noqa: E402
    assert_safe_output_dir,
    run_condensed_poc_demo,
)
from scripts.cli.run_hmgcc_poc_demo import (  # noqa: E402
    main as demo_cli_main,
)


def test_output_dir_guard_blocks_git_tracked_hmgcc_paths(tmp_path: Path) -> None:
    """Runtime artefacts MUST never be written inside `/Users/cianmacandeisigh/dev/hmgcc`."""
    assert assert_safe_output_dir(tmp_path) == tmp_path.resolve()

    for forbidden in (
        REPO_ROOT,
        REPO_ROOT / "notebooks" / "forbidden_artifacts",
        REPO_ROOT / "web" / "forbidden_artifacts",
    ):
        with pytest.raises(ValueError, match="Refusing to write runtime PoC artefacts"):
            assert_safe_output_dir(forbidden)


def test_standalone_poc_demo_xray_dicos_wargaming_odt_and_oss_bundle(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Run `scripts/cli/run_hmgcc_poc_demo.py --json` into `tmp_path` and verify all outputs."""
    rc = demo_cli_main(
        ["--samples", "2", "--seed", "42", "--output-dir", str(tmp_path), "--json"]
    )
    assert rc == 0
    summary = json.loads(capsys.readouterr().out)

    # 1. X-Ray benchmark assertions
    bench = summary["benchmark"]
    assert bench["total_scans"] == 60
    assert len(bench["supported_models"]) >= 12
    assert len(bench["supported_manufacturers"]) >= 5
    assert bench["make_model_accuracy"] >= 0.95
    assert bench["precision"] >= 0.95
    assert bench["recall"] >= 0.95
    assert bench["f1_score"] >= 0.95
    assert bench["false_positive_rate"] <= 0.05
    assert bench["royalty_free_attestation_passed"] is True
    for cat in ImplantThreatCategory:
        assert bench["per_category_recall"][cat.value] >= 0.90

    # 2. Six-format codec verification including NEMA DICOS (.dcs)
    ip_fmt = summary["ip_and_format_verification"]
    assert ip_fmt["benchmark_only_rejection_verified"] is True
    assert ip_fmt["format_roundtrip_verified"] is True
    assert ip_fmt["dicos_envelope_verified"] is True
    for fmt in ("DCS", "HIF", "JPEG", "TIFF", "BMP", "PNG"):
        p = Path(ip_fmt["exported_sample_formats"][fmt])
        assert p.is_file()
        assert load_xray_image(p).shape == (384, 192)
    dicos_meta = inspect_dicos_metadata(Path(ip_fmt["exported_sample_formats"]["DCS"]))
    assert dicos_meta.has_z_effective_plane is True
    assert dicos_meta.deliverable_to_hmgcc is True

    # 3. Wired Wargaming Audio & OASIS ODF 1.3 (.odt) assertions
    wg = summary["wargaming_audio_verification"]
    assert wg["roster_size"] == 60
    assert wg["distinct_active_speakers"] >= 18
    assert wg["wired_only_verified"] is True
    assert wg["bluetooth_rejected_fail_closed"] is True
    assert wg["odt_valid_odf"] is True
    odt_check = inspect_odt_document(Path(wg["odt_path"]))
    assert odt_check["valid_odf"] is True
    assert odt_check["paragraph_count"] >= 20

    # 4. 4GB-VRAM Smart Assistant grounded & abstention checks
    sa = summary["smart_assistant_verification"]
    assert sa["allow_cloud_egress"] is False
    assert sa["grounded_abstained"] is False
    assert sa["cultural_coverage_banner_emitted"] is True
    assert sa["low_confidence_abstained"] is True

    # 5. Bailo v2, Gaffer, Stroom, CyberChef & NCSC validation
    artifacts = summary["artifacts"]
    for name, fpath in artifacts.items():
        assert Path(fpath).is_file(), f"Missing {name} at {fpath}"

    assert validate_bailo_card_v2(
        json.loads(Path(artifacts["bailo_model_card_v2"]).read_text(encoding="utf-8"))
    ) == []
    assert validate_bailo_card_v2(
        json.loads(Path(artifacts["bailo_data_card_v2"]).read_text(encoding="utf-8"))
    ) == []
    gaffer_doc = json.loads(
        Path(artifacts["gaffer_pcb_topology_elements"]).read_text(encoding="utf-8")
    )
    assert validate_gaffer_elements(gaffer_doc["elements"]) == []
    assert gaffer_doc["summary"]["anomalousImplantEdges"] >= 1

    stroom_lines = (
        Path(artifacts["stroom_official_audit_events"])
        .read_text(encoding="utf-8")
        .strip()
        .splitlines()
    )
    assert len(stroom_lines) == 4
    for line in stroom_lines:
        ev = json.loads(line)
        assert validate_stroom_audit_event(ev) == []
        assert ev["Classification"] == "OFFICIAL"


def test_poc_demo_seed_determinism(tmp_path: Path) -> None:
    """Identical seeds produce identical benchmark metrics and Bailo SHA-256 bundle digests."""
    res_a = run_condensed_poc_demo(samples_per_model=1, seed=99, output_dir=tmp_path / "a")
    res_b = run_condensed_poc_demo(samples_per_model=1, seed=99, output_dir=tmp_path / "b")
    assert res_a["benchmark"]["f1_score"] == res_b["benchmark"]["f1_score"]
    assert (
        res_a["oss_handover_validation"]["bailo_sha256_digest"]
        == res_b["oss_handover_validation"]["bailo_sha256_digest"]
    )


@pytest.mark.parametrize(
    "notebook_name",
    [
        "00_hmgcc_control_panel.py",
        "01_counterfeit_phone_xray_workbench.py",
        "02_hmgcc_multi_challenge_atlas.py",
    ],
)
def test_all_three_marimo_notebooks_pass_check_and_headless_run(notebook_name: str) -> None:
    """Every Marimo notebook in `notebooks/` passes `marimo check` and executes cleanly headless."""
    nb_path = REPO_ROOT / "notebooks" / notebook_name
    assert nb_path.is_file()
    src = nb_path.read_text(encoding="utf-8")
    assert "# /// script" in src
    assert "The protective marking of this page is:" in src

    chk = subprocess.run(
        [sys.executable, "-m", "marimo", "check", str(nb_path)],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=False,
    )
    assert chk.returncode == 0, f"marimo check failed for {notebook_name}:\n{chk.stdout}\n{chk.stderr}"

    run_proc = subprocess.run(
        [sys.executable, str(nb_path)],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=False,
    )
    assert run_proc.returncode == 0, (
        f"Headless execution failed for {notebook_name}:\n{run_proc.stdout}\n{run_proc.stderr}"
    )


def test_web_console_hono_agui_and_standalone_isolation() -> None:
    """Verify UKIC theme, Hono AG-UI SSE routes, 5-view React console, Bombadil LTL, and zero legacy imports."""
    required_web_files = (
        REPO_ROOT / "web/packages/ic-ui-theme/src/tokens.ts",
        REPO_ROOT / "web/packages/ic-ui-theme/src/official-banner.tsx",
        REPO_ROOT / "web/hono-api/src/index.ts",
        REPO_ROOT / "web/hono-api/src/routes/health.ts",
        REPO_ROOT / "web/hono-api/src/routes/inspection.ts",
        REPO_ROOT / "web/hono-api/src/routes/oss_governance.ts",
        REPO_ROOT / "web/hono-api/src/routes/challenges.ts",
        REPO_ROOT / "web/hono-api/src/routes/plans.ts",
        REPO_ROOT / "web/apps/hmgcc-console/src/App.tsx",
        REPO_ROOT / "web/apps/hmgcc-console/src/views/XRayForensicsView.tsx",
        REPO_ROOT / "web/apps/hmgcc-console/src/views/GafferTopologyView.tsx",
        REPO_ROOT / "web/apps/hmgcc-console/src/views/OssGovernanceView.tsx",
        REPO_ROOT / "web/apps/hmgcc-console/src/views/WargamingAudioView.tsx",
        REPO_ROOT / "web/apps/hmgcc-console/src/views/FiveFuturePlansView.tsx",
        REPO_ROOT / "web/apps/hmgcc-console/bombadil/hmgcc_console.ltl.ts",
    )
    for wf in required_web_files:
        assert wf.is_file(), f"Missing web file: {wf}"

    sse_src = (REPO_ROOT / "web/hono-api/src/routes/inspection.ts").read_text(encoding="utf-8")
    for agui_evt in ("RUN_STARTED", "STATE_SNAPSHOT", "CUSTOM", "TEXT_MESSAGE_CONTENT", "RUN_FINISHED"):
        assert agui_evt in sse_src

    bombadil_src = (
        REPO_ROOT / "web/apps/hmgcc-console/bombadil/hmgcc_console.ltl.ts"
    ).read_text(encoding="utf-8")
    assert "@antithesishq/bombadil" in bombadil_src
    assert 'aria-label="Protective marking"' in bombadil_src

    # Enforce 100% standalone isolation across our owned directories
    forbidden_substrings = ("sruth" + ".cianchosaint", "/dev/" + "cianfhoghlaim")
    for folder in ("web", "notebooks", "scripts/cli", "tests/workbench_and_web"):
        for path in (REPO_ROOT / folder).rglob("*"):
            if path.is_file() and path.suffix in {".py", ".ts", ".tsx", ".json", ".html"}:
                txt = path.read_text(encoding="utf-8")
                for bad in forbidden_substrings:
                    assert bad not in txt, f"Forbidden legacy reference {bad!r} in {path}"
