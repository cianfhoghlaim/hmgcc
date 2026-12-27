"""Tests validating ground-truth SVG generation, HTML atlas, Mermaid blocks & Markdown links."""

from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

from scripts.cli.generate_architecture_atlas import generate_atlas

REPO_ROOT = Path(__file__).resolve().parents[2]
ARCH_DIR = REPO_ROOT / "docs" / "architecture"
ALLOWED_MERMAID_TYPES = {
    "flowchart",
    "graph",
    "sequenceDiagram",
    "stateDiagram-v2",
    "stateDiagram",
    "classDiagram",
    "erDiagram",
    "xychart-beta",
}


def test_generate_architecture_atlas_outputs_valid_svgs_and_snapshot(tmp_path: Path) -> None:
    assets_dir = tmp_path / "assets"
    html_path = tmp_path / "atlas.html"
    result = generate_atlas(assets_dir=assets_dir, atlas_html_path=html_path)

    assert len(result["svg_files"]) == 6
    for fname in result["svg_files"]:
        svg_path = assets_dir / fname
        assert svg_path.is_file()
        root = ET.fromstring(svg_path.read_text(encoding="utf-8"))
        assert root.tag.endswith("svg")

    snap = json.loads((assets_dir / "repo_topology_snapshot.json").read_text(encoding="utf-8"))
    assert snap["counts"]["bonneagar_stacks"] == 18
    assert snap["counts"]["workspace_packages"] == 8
    assert snap["counts"]["baml_files"] == 8
    assert snap["counts"]["dagster_assets"] == 18
    assert html_path.is_file()
    assert "UK OFFICIAL" in html_path.read_text(encoding="utf-8")


def test_architecture_docs_have_zero_broken_links_and_valid_mermaid() -> None:
    md_files = sorted(ARCH_DIR.glob("*.md"))
    assert len(md_files) == 8

    link_re = re.compile(r"!?\[[^\]]*\]\(([^)#]+)(?:#[^)]*)?\)")
    mermaid_re = re.compile(r"```mermaid\s*\n([^\n]+)")

    for md in md_files:
        text = md.read_text(encoding="utf-8")
        for target in link_re.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "file://")):
                continue
            resolved = (md.parent / target).resolve()
            assert resolved.exists(), f"Broken link in {md.name}: {target}"
        for first_line in mermaid_re.findall(text):
            diagram_type = first_line.strip().split()[0]
            assert diagram_type in ALLOWED_MERMAID_TYPES, (
                f"Unsupported mermaid diagram type {diagram_type!r} in {md.name}"
            )
