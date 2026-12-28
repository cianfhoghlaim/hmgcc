"""Tests verifying structured HMGCC specification-to-pipeline traceability extraction."""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from pathlib import Path

import duckdb

from scripts.cli.extract_spec_traceability import extract_traceability


def test_extract_traceability_strict_and_duckdb_persistence(tmp_path: Path) -> None:
    assets_dir = tmp_path / "assets"
    doc_path = tmp_path / "08-SPEC-TO-PIPELINE-TRACEABILITY.md"
    duck_path = tmp_path / "trace_test.duckdb"

    matrix, errors = extract_traceability(
        assets_dir=assets_dir,
        doc_path=doc_path,
        persist_duckdb=True,
        duckdb_path=duck_path,
        strict=True,
    )

    assert errors == []
    assert matrix["all_links_verified_on_disk"] is True
    assert matrix["total_clauses"] >= 25

    clause_ids = {c["clause_id"] for c in matrix["clauses"]}
    for required in (
        "78b7c162-M1",
        "78b7c162-M2",
        "78b7c162-M3",
        "78b7c162-E1",
        "78b7c162-E2",
        "78b7c162-E3",
        "78b7c162-E4",
        "78b7c162-E5",
        "78b7c162-E6",
        "78b7c162-D1",
        "78b7c162-D2",
        "78b7c162-D3",
        "78b7c162-C1",
        "78b7c162-X1",
        "78b7c162-X2",
        "78b7c162-X3",
    ):
        assert required in clause_ids

    svg_path = assets_dir / "07-spec-to-pipeline-traceability.svg"
    assert ET.fromstring(svg_path.read_text(encoding="utf-8")).tag.endswith("svg")
    assert json.loads((assets_dir / "spec_to_pipeline_traceability.json").read_text(encoding="utf-8"))["total_clauses"] == matrix["total_clauses"]
    assert doc_path.is_file()

    with duckdb.connect(str(duck_path), read_only=True) as conn:
        c_cnt = conn.execute("SELECT COUNT(*) FROM hmgcc_core.spec_requirement_clauses").fetchone()
        l_cnt = conn.execute("SELECT COUNT(*) FROM hmgcc_core.spec_pipeline_trace_links").fetchone()
        assert c_cnt and c_cnt[0] == matrix["total_clauses"]
        assert l_cnt and l_cnt[0] > matrix["total_clauses"]
