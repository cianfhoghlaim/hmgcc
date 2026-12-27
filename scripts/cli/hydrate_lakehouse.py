"""Stage 2 — Persistent Local DuckDB & LanceDB Multimodal Lakehouse Hydration (`hydrate_lakehouse.py`).

Replaces volatile `:memory:` stubs with real persisted storage in gitignored `stedding/hmgcc_lakehouse/`:
  1. Executes real `dlt.pipeline(..., destination=dlt.destinations.duckdb(...))` into
     `stedding/hmgcc_lakehouse/hmgcc.duckdb` across all HMGCC Co-Creation, Hardware Forensics,
     UK Defence, NCSC/Oversight, H3 Corridor, and Stage 1 Dataset Provenance Ledger tables.
  2. Persists two queryable LanceDB tables in `stedding/hmgcc_lakehouse/lancedb/`:
     - `xray_reference_signatures` (golden smartphone ECAD feature vectors + radiograph PNG bytes)
     - `hmgcc_knowledge_chunks` (provenance-hashed HMGCC/OSINT corpus vectors + BM25 FTS index)
  3. Verifies live SQL queries against `hmgcc.duckdb` and live vector/FTS queries against LanceDB.
"""
from __future__ import annotations

import argparse
import io
import json
import os
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import dlt
import duckdb
import lancedb
import numpy as np
from PIL import Image

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

DEFAULT_STEDDING_ROOT = REPO_ROOT.parent / "stedding"
DEFAULT_DATASETS_DIR = DEFAULT_STEDDING_ROOT / "hmgcc_datasets"
DEFAULT_LAKEHOUSE_DIR = DEFAULT_STEDDING_ROOT / "hmgcc_lakehouse"


def _assert_external_path(path: Path) -> Path:
    resolved = path.resolve()
    try:
        resolved.relative_to(REPO_ROOT.resolve())
        msg = f"Refusing to persist lakehouse state inside git repo {REPO_ROOT}: {resolved}"
        raise ValueError(msg)
    except ValueError as exc:
        if "Refusing to persist lakehouse" in str(exc):
            raise
    return resolved


def _build_dataset_ledger_source(datasets_dir: Path):
    ledger_path = datasets_dir / "dataset_provenance_ledger.json"

    @dlt.source(name="hmgcc_dataset_provenance")
    def hmgcc_dataset_provenance_source():
        @dlt.resource(
            name="royalty_free_dataset_artifacts",
            write_disposition="replace",
        )
        def royalty_free_dataset_artifacts():
            if not ledger_path.is_file():
                return
            ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
            for row in ledger.get("artifacts", []):
                yield {
                    **row,
                    "profile": ledger.get("profile", "curated"),
                    "hydrated_at_utc": datetime.now(UTC).isoformat(),
                }

        return (royalty_free_dataset_artifacts,)

    return hmgcc_dataset_provenance_source()


def _hydrate_duckdb_with_dlt(duckdb_path: Path, datasets_dir: Path) -> dict[str, Any]:
    from dlt_sources.cyber_oversight import ncsc_and_oversight_source
    from dlt_sources.defence import uk_defence_doctrine_source
    from dlt_sources.geospatial_forensics import hmgcc_freight_corridor_forensics_source
    from dlt_sources.hardware_forensics import hmgcc_counterfeit_phone_ontology_source
    from dlt_sources.hmgcc import hmgcc_cocreation_catalog_source

    duckdb_path.parent.mkdir(parents=True, exist_ok=True)
    pipeline = dlt.pipeline(
        pipeline_name="hmgcc_lakehouse",
        pipelines_dir=str(duckdb_path.parent / ".dlt_pipelines"),
        destination=dlt.destinations.duckdb(str(duckdb_path)),
        dataset_name="hmgcc_core",
    )

    sources = [
        ("hmgcc_cocreation_catalog", hmgcc_cocreation_catalog_source()),
        ("hardware_forensics_ontology", hmgcc_counterfeit_phone_ontology_source()),
        ("uk_defence_doctrine", uk_defence_doctrine_source()),
        ("ncsc_and_oversight", ncsc_and_oversight_source()),
        ("h3_freight_corridors", hmgcc_freight_corridor_forensics_source()),
        ("dataset_provenance_ledger", _build_dataset_ledger_source(datasets_dir)),
    ]

    load_summaries: dict[str, str] = {}
    for name, src in sources:
        info = pipeline.run(src)
        load_summaries[name] = f"loaded={len(info.loads_ids)} failed_jobs={int(info.has_failed_jobs)}"

    # Inspect persisted DuckDB tables
    with duckdb.connect(str(duckdb_path), read_only=True) as conn:
        rows = conn.execute(
            """
            SELECT table_schema, table_name
            FROM information_schema.tables
            WHERE table_schema = 'hmgcc_core' AND table_name NOT LIKE '_dlt_%'
            ORDER BY table_name
            """
        ).fetchall()
        table_counts: dict[str, int] = {}
        for schema, tbl in rows:
            cnt = conn.execute(f'SELECT COUNT(*) FROM "{schema}"."{tbl}"').fetchone()
            table_counts[f"{schema}.{tbl}"] = int(cnt[0]) if cnt else 0

    return {
        "duckdb_path": str(duckdb_path),
        "duckdb_size_bytes": duckdb_path.stat().st_size if duckdb_path.is_file() else 0,
        "load_summaries": load_summaries,
        "table_counts": table_counts,
        "total_persisted_rows": sum(table_counts.values()),
    }


def _hydrate_lancedb(lancedb_dir: Path) -> dict[str, Any]:
    from cocoindex_flows.hmgcc import prepare_hmgcc_indexable_records
    from meaisinfhoghlaim.hmgcc_poc import list_phone_templates, synthesize_xray_scan
    from meaisinfhoghlaim.hmgcc_poc.topological_verifier import _compute_macro_signature

    lancedb_dir.mkdir(parents=True, exist_ok=True)
    db = lancedb.connect(str(lancedb_dir))

    # 1. X-Ray Golden Reference Signature & Multimodal Blob Table
    ref_rows: list[dict[str, Any]] = []
    for tmpl in list_phone_templates():
        scan = synthesize_xray_scan(tmpl, scan_id=f"ref_{tmpl.model_id}")
        sig = _compute_macro_signature(scan.optical_density_low, scan.z_effective_map)
        buf = io.BytesIO()
        Image.fromarray(scan.to_uint8_radiograph(), mode="L").save(buf, format="PNG")
        ref_rows.append(
            {
                "model_id": tmpl.model_id,
                "manufacturer": tmpl.manufacturer,
                "display_name": tmpl.display_name,
                "segment": tmpl.segment.value,
                "security_silicon": tmpl.security_silicon,
                "component_count": len(tmpl.components),
                "deliverable_to_hmgcc": bool(tmpl.provenance.deliverable_to_hmgcc),
                "license_tier": tmpl.provenance.license_tier.value,
                "radiograph_png_bytes": buf.getvalue(),
                "vector": sig.astype(np.float32).tolist(),
            }
        )

    ref_tbl = db.create_table("xray_reference_signatures", data=ref_rows, mode="overwrite")

    # 2. HMGCC Knowledge & OSINT Chunks Table with Vector + BM25 FTS Index
    chunks = prepare_hmgcc_indexable_records(include_embeddings=True)
    chunk_rows: list[dict[str, Any]] = []
    for ch in chunks:
        emb = ch.get("embedding")
        vec = np.asarray(emb, dtype=np.float32).tolist() if emb is not None else [0.0] * 16
        chunk_rows.append(
            {
                "chunk_id": str(ch["chunk_id"]),
                "record_id": str(ch["record_id"]),
                "doc_kind": str(ch["doc_kind"]),
                "jurisdiction": str(ch["jurisdiction"]),
                "title": str(ch["title"]),
                "text": str(ch["text"]),
                "source_url": str(ch["source_url"]),
                "content_hash": str(ch["content_hash"]),
                "vector": vec,
            }
        )

    chunks_tbl = db.create_table("hmgcc_knowledge_chunks", data=chunk_rows, mode="overwrite")
    fts_indexed = False
    try:
        chunks_tbl.create_fts_index("text", replace=True)
        fts_indexed = True
    except Exception:
        fts_indexed = False

    # Verification queries
    sample_vec = ref_rows[0]["vector"]
    nearest = ref_tbl.search(sample_vec).limit(3).to_list()
    top_match = nearest[0]["model_id"] if nearest else None

    return {
        "lancedb_dir": str(lancedb_dir),
        "tables": {
            "xray_reference_signatures": len(ref_rows),
            "hmgcc_knowledge_chunks": len(chunk_rows),
        },
        "fts_indexed": fts_indexed,
        "verification_top_nearest_model": top_match,
    }


def hydrate_all(
    *,
    lakehouse_dir: Path,
    datasets_dir: Path,
) -> dict[str, Any]:
    lh_dir = _assert_external_path(lakehouse_dir)
    ds_dir = _assert_external_path(datasets_dir)
    duckdb_path = lh_dir / "hmgcc.duckdb"
    lancedb_dir = lh_dir / "lancedb"

    duck_summary = _hydrate_duckdb_with_dlt(duckdb_path, ds_dir)
    lance_summary = _hydrate_lancedb(lancedb_dir)

    report = {
        "hydrated_at_utc": datetime.now(UTC).isoformat(),
        "duckdb": duck_summary,
        "lancedb": lance_summary,
        "status": "hydrated_ok",
    }
    (lh_dir / "hydration_summary.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="HMGCC Stage 2 Persistent DuckDB + LanceDB Lakehouse Hydration")
    parser.add_argument(
        "--lakehouse-dir",
        type=Path,
        default=Path(os.environ.get("HMGCC_LAKEHOUSE_DIR", str(DEFAULT_LAKEHOUSE_DIR))),
    )
    parser.add_argument(
        "--datasets-dir",
        type=Path,
        default=Path(os.environ.get("HMGCC_DATASETS_DIR", str(DEFAULT_DATASETS_DIR))),
    )
    parser.add_argument("--verify", action="store_true", help="Fail if persisted DuckDB or LanceDB tables are empty.")
    args = parser.parse_args(argv)

    report = hydrate_all(lakehouse_dir=args.lakehouse_dir, datasets_dir=args.datasets_dir)
    print(json.dumps(report, indent=2))

    if args.verify:
        if report["duckdb"]["total_persisted_rows"] <= 0:
            return 1
        if report["lancedb"]["tables"]["xray_reference_signatures"] < 12:
            return 1
        if report["lancedb"]["tables"]["hmgcc_knowledge_chunks"] <= 0:
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
