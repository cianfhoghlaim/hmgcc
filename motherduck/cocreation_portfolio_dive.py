"""Federated DuckDB / DuckLake / MotherDuck Dive 2: HMGCC Co-Creation Portfolio & £60k Sprint Budget."""
from __future__ import annotations

from typing import Any

import duckdb

from dlt_sources.hmgcc import (
    HMGCC_CHALLENGE_CATALOG,
    HMGCC_TWELVE_WEEK_WORK_PACKAGES,
    HMGCC_UKRI_TRL_GATES,
)

from .hardware_forensics_dive import DiveSpec

COCREATION_PORTFOLIO_SQL = """
SELECT
    sprint,
    COUNT(*) AS work_package_count,
    SUM(budget_allocation_gbp) AS sprint_budget_gbp
FROM hmgcc_work_packages
GROUP BY sprint
ORDER BY sprint ASC
"""

COCREATION_PORTFOLIO_DIVE = DiveSpec(
    dive_id="hmgcc_cocreation_portfolio_dive",
    title="HMGCC Co-Creation 4-Challenge Portfolio & 12-Week £60,000 Sprint Budget Dive",
    description="Rollup of 3 x £20,000 Agile sprints across WP1-WP6, 4 HMGCC challenges, and UKRI TRL 1-9 gates.",
    sql_query=COCREATION_PORTFOLIO_SQL.strip(),
)


def hydrate_cocreation_portfolio_tables(conn: duckdb.DuckDBPyConnection) -> None:
    conn.execute(
        """
        CREATE OR REPLACE TABLE hmgcc_challenges (
            challenge_id VARCHAR,
            title VARCHAR,
            status VARCHAR,
            budget_gbp_ex_vat INTEGER,
            duration_weeks INTEGER,
            minimum_trl INTEGER,
            target_trl INTEGER
        )
        """
    )
    conn.executemany(
        "INSERT INTO hmgcc_challenges VALUES (?, ?, ?, ?, ?, ?, ?)",
        [
            (
                r["challenge_id"],
                r["title"],
                r["status"],
                int(r["budget_gbp_ex_vat"]),
                int(r["duration_weeks"]),
                int(r["minimum_trl"]),
                int(r["target_trl"]),
            )
            for r in HMGCC_CHALLENGE_CATALOG
        ],
    )

    conn.execute(
        """
        CREATE OR REPLACE TABLE hmgcc_work_packages (
            work_package_id VARCHAR,
            sprint VARCHAR,
            weeks VARCHAR,
            budget_allocation_gbp INTEGER
        )
        """
    )
    conn.executemany(
        "INSERT INTO hmgcc_work_packages VALUES (?, ?, ?, ?)",
        [
            (
                r["work_package_id"],
                r["sprint"],
                r["weeks"],
                int(r["budget_allocation_gbp"]),
            )
            for r in HMGCC_TWELVE_WEEK_WORK_PACKAGES
        ],
    )

    conn.execute(
        """
        CREATE OR REPLACE TABLE hmgcc_trl_gates (
            trl_level INTEGER,
            ukri_title VARCHAR,
            hmgcc_gate_role VARCHAR
        )
        """
    )
    conn.executemany(
        "INSERT INTO hmgcc_trl_gates VALUES (?, ?, ?)",
        [(int(r["trl_level"]), r["ukri_title"], r["hmgcc_gate_role"]) for r in HMGCC_UKRI_TRL_GATES],
    )


def query_cocreation_portfolio_dive(
    conn: duckdb.DuckDBPyConnection | None = None,
) -> dict[str, Any]:
    local_conn = conn or duckdb.connect(":memory:")
    hydrate_cocreation_portfolio_tables(local_conn)
    cur = local_conn.execute(COCREATION_PORTFOLIO_DIVE.sql_query)
    cols = [d[0] for d in cur.description]
    sprints = [dict(zip(cols, row, strict=True)) for row in cur.fetchall()]
    challenge_count_row = local_conn.execute("SELECT COUNT(*) FROM hmgcc_challenges").fetchone()
    assert challenge_count_row is not None
    return {
        "dive_id": COCREATION_PORTFOLIO_DIVE.dive_id,
        "sprints": sprints,
        "total_budget_gbp_ex_vat": sum(int(s["sprint_budget_gbp"]) for s in sprints),
        "challenge_count": int(challenge_count_row[0]),
    }


__all__ = [
    "COCREATION_PORTFOLIO_DIVE",
    "COCREATION_PORTFOLIO_SQL",
    "hydrate_cocreation_portfolio_tables",
    "query_cocreation_portfolio_dive",
]
