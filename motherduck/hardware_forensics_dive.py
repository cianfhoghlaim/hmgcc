"""Federated DuckDB / DuckLake / MotherDuck Dive 1: Counterfeit Phone Hardware Forensics (`motherduck.hardware_forensics_dive`)."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import duckdb

from dlt_sources.hardware_forensics import (
    DATASET_LICENSING_ROWS,
    IMPLANT_SIGNATURE_TAXONOMY,
    REFERENCE_PHONE_TOPOLOGIES,
)


@dataclass(frozen=True)
class DiveSpec:
    dive_id: str
    title: str
    description: str
    sql_query: str


HARDWARE_FORENSICS_SQL = """
SELECT
    manufacturer,
    COUNT(*) AS model_count,
    SUM(CASE WHEN device_tier = 'flagship' THEN 1 ELSE 0 END) AS flagship_models,
    SUM(CASE WHEN device_tier = 'mid_range' THEN 1 ELSE 0 END) AS midrange_models,
    BOOL_AND(deliverable_to_hmgcc) AS all_royalty_free_deliverable
FROM reference_phone_topologies
GROUP BY manufacturer
ORDER BY model_count DESC, manufacturer ASC
"""

HARDWARE_FORENSICS_DIVE = DiveSpec(
    dive_id="hmgcc_hardware_forensics_dive",
    title="Counterfeit Phone Finder — 12-Model / 5-OEM Topology & IP Firewall Dive",
    description="Aggregates flagship/mid-range coverage across OEMs and audits deliverable_to_hmgcc dataset separation.",
    sql_query=HARDWARE_FORENSICS_SQL.strip(),
)


def hydrate_hardware_forensics_tables(conn: duckdb.DuckDBPyConnection) -> None:
    conn.execute(
        """
        CREATE OR REPLACE TABLE reference_phone_topologies (
            phone_model_id VARCHAR,
            manufacturer VARCHAR,
            model_name VARCHAR,
            device_tier VARCHAR,
            security_silicon VARCHAR,
            deliverable_to_hmgcc BOOLEAN
        )
        """
    )
    conn.executemany(
        "INSERT INTO reference_phone_topologies VALUES (?, ?, ?, ?, ?, ?)",
        [
            (
                r["phone_model_id"],
                r["manufacturer"],
                r["model_name"],
                r["device_tier"],
                r["security_silicon"],
                bool(r["deliverable_to_hmgcc"]),
            )
            for r in REFERENCE_PHONE_TOPOLOGIES
        ],
    )

    conn.execute(
        """
        CREATE OR REPLACE TABLE dataset_licensing (
            asset_class_id VARCHAR,
            license_tier VARCHAR,
            deliverable_to_hmgcc BOOLEAN,
            spdx_license VARCHAR
        )
        """
    )
    conn.executemany(
        "INSERT INTO dataset_licensing VALUES (?, ?, ?, ?)",
        [
            (
                r["asset_class_id"],
                r["license_tier"],
                bool(r["deliverable_to_hmgcc"]),
                r["spdx_license"],
            )
            for r in DATASET_LICENSING_ROWS
        ],
    )

    conn.execute(
        """
        CREATE OR REPLACE TABLE implant_signatures (
            signature_id VARCHAR,
            modality VARCHAR,
            gaffer_edge_group VARCHAR
        )
        """
    )
    conn.executemany(
        "INSERT INTO implant_signatures VALUES (?, ?, ?)",
        [(r["signature_id"], r["modality"], r["gaffer_edge_group"]) for r in IMPLANT_SIGNATURE_TAXONOMY],
    )


def query_hardware_forensics_dive(
    conn: duckdb.DuckDBPyConnection | None = None,
) -> dict[str, Any]:
    local_conn = conn or duckdb.connect(":memory:")
    hydrate_hardware_forensics_tables(local_conn)
    cur = local_conn.execute(HARDWARE_FORENSICS_DIVE.sql_query)
    cols = [d[0] for d in cur.description]
    oem_rows = [dict(zip(cols, row, strict=True)) for row in cur.fetchall()]

    lic_summary = local_conn.execute(
        """
        SELECT
            SUM(CASE WHEN deliverable_to_hmgcc THEN 1 ELSE 0 END) AS deliverable_classes,
            SUM(CASE WHEN NOT deliverable_to_hmgcc THEN 1 ELSE 0 END) AS quarantined_benchmark_classes
        FROM dataset_licensing
        """
    ).fetchone()
    assert lic_summary is not None

    return {
        "dive_id": HARDWARE_FORENSICS_DIVE.dive_id,
        "oem_coverage": oem_rows,
        "total_models": sum(int(r["model_count"]) for r in oem_rows),
        "total_manufacturers": len(oem_rows),
        "deliverable_asset_classes": int(lic_summary[0]),
        "quarantined_benchmark_classes": int(lic_summary[1]),
    }


__all__ = [
    "HARDWARE_FORENSICS_DIVE",
    "HARDWARE_FORENSICS_SQL",
    "DiveSpec",
    "hydrate_hardware_forensics_tables",
    "query_hardware_forensics_dive",
]
