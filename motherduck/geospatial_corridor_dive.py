"""Federated DuckDB / DuckLake / MotherDuck Dive 3: H3-Only Freight Corridor Risk (`motherduck.geospatial_corridor_dive`)."""
from __future__ import annotations

from typing import Any

import duckdb

from dlt_sources.geospatial_forensics import (
    FORBIDDEN_PII_KEYS,
    REFERENCE_UK_FREIGHT_CORRIDORS,
    compute_freight_corridor_risk_score,
)

from .hardware_forensics_dive import DiveSpec

GEOSPATIAL_CORRIDOR_SQL = """
SELECT
    h3_res9,
    jurisdiction,
    corridor_label,
    entity_scope,
    expected_corridor_risk_score,
    risk_band
FROM h3_freight_corridors
ORDER BY expected_corridor_risk_score DESC
"""

GEOSPATIAL_CORRIDOR_DIVE = DiveSpec(
    dive_id="hmgcc_geospatial_corridor_dive",
    title="UK Freight & Mail-Hub H3-Only Screening Prioritization Dive",
    description="Zero-PII H3 resolution-9 corridor rollup prioritizing high-throughput customs X-ray screening lanes.",
    sql_query=GEOSPATIAL_CORRIDOR_SQL.strip(),
)


def hydrate_geospatial_corridor_tables(conn: duckdb.DuckDBPyConnection) -> None:
    conn.execute(
        """
        CREATE OR REPLACE TABLE h3_freight_corridors (
            h3_res9 VARCHAR,
            jurisdiction VARCHAR,
            corridor_label VARCHAR,
            entity_scope VARCHAR,
            expected_corridor_risk_score DOUBLE,
            risk_band VARCHAR
        )
        """
    )
    rows = [compute_freight_corridor_risk_score(item) for item in REFERENCE_UK_FREIGHT_CORRIDORS]
    conn.executemany(
        "INSERT INTO h3_freight_corridors VALUES (?, ?, ?, ?, ?, ?)",
        [
            (
                r.h3_res9,
                r.jurisdiction,
                r.corridor_label,
                r.entity_scope,
                r.expected_corridor_risk_score,
                r.risk_band,
            )
            for r in rows
        ],
    )


def query_geospatial_corridor_dive(
    conn: duckdb.DuckDBPyConnection | None = None,
) -> dict[str, Any]:
    local_conn = conn or duckdb.connect(":memory:")
    hydrate_geospatial_corridor_tables(local_conn)
    cur = local_conn.execute(GEOSPATIAL_CORRIDOR_DIVE.sql_query)
    cols = [d[0] for d in cur.description]
    assert not ({c.lower() for c in cols} & FORBIDDEN_PII_KEYS)
    corridors = [dict(zip(cols, row, strict=True)) for row in cur.fetchall()]
    return {
        "dive_id": GEOSPATIAL_CORRIDOR_DIVE.dive_id,
        "corridors": corridors,
        "zero_pii_columns_verified": True,
    }


__all__ = [
    "GEOSPATIAL_CORRIDOR_DIVE",
    "GEOSPATIAL_CORRIDOR_SQL",
    "hydrate_geospatial_corridor_tables",
    "query_geospatial_corridor_dive",
]
