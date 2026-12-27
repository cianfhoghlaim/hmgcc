"""DuckDB / DuckLake / MotherDuck Analytical Storage Router & Federated SQL Dives (`motherduck`)."""
from __future__ import annotations

import os
from enum import StrEnum
from typing import Any

import duckdb

from .cocreation_portfolio_dive import (
    COCREATION_PORTFOLIO_DIVE,
    hydrate_cocreation_portfolio_tables,
    query_cocreation_portfolio_dive,
)
from .geospatial_corridor_dive import (
    GEOSPATIAL_CORRIDOR_DIVE,
    hydrate_geospatial_corridor_tables,
    query_geospatial_corridor_dive,
)
from .hardware_forensics_dive import (
    HARDWARE_FORENSICS_DIVE,
    DiveSpec,
    hydrate_hardware_forensics_tables,
    query_hardware_forensics_dive,
)


class DuckLakeStorageMode(StrEnum):
    LOCAL_DUCKDB = "local_duckdb"
    DUCKLAKE_GARAGE_S3 = "ducklake_garage_s3"
    MOTHERDUCK_HYBRID = "motherduck_hybrid"


HMGCC_DIVES: tuple[DiveSpec, ...] = (
    HARDWARE_FORENSICS_DIVE,
    COCREATION_PORTFOLIO_DIVE,
    GEOSPATIAL_CORRIDOR_DIVE,
)


def resolve_storage_mode(*, airgapped: bool | None = None) -> DuckLakeStorageMode:
    is_airgap = (
        airgapped
        if airgapped is not None
        else os.getenv("HMGCC_AIRGAP_MODE", "strict_airgap").lower() in {"1", "true", "strict_airgap", "airgap"}
    )
    if is_airgap:
        return DuckLakeStorageMode.LOCAL_DUCKDB
    if os.getenv("MOTHERDUCK_TOKEN"):
        return DuckLakeStorageMode.MOTHERDUCK_HYBRID
    if os.getenv("USE_DUCKLAKE", "false").lower() in {"1", "true", "yes"}:
        return DuckLakeStorageMode.DUCKLAKE_GARAGE_S3
    return DuckLakeStorageMode.LOCAL_DUCKDB


def connect_analytical_duckdb(database_path: str | None = None) -> duckdb.DuckDBPyConnection:
    """Open an offline-safe analytical DuckDB connection (never dials MotherDuck in air-gap mode)."""
    resolved = database_path or os.getenv("HMGCC_DUCKDB_PATH") or ":memory:"
    return duckdb.connect(resolved)


def execute_all_hmgcc_dives(conn: duckdb.DuckDBPyConnection | None = None) -> dict[str, Any]:
    local_conn = conn or connect_analytical_duckdb(":memory:")
    return {
        "storage_mode": resolve_storage_mode().value,
        "hardware_forensics": query_hardware_forensics_dive(local_conn),
        "cocreation_portfolio": query_cocreation_portfolio_dive(local_conn),
        "geospatial_corridor": query_geospatial_corridor_dive(local_conn),
    }


__all__ = [
    "COCREATION_PORTFOLIO_DIVE",
    "GEOSPATIAL_CORRIDOR_DIVE",
    "HARDWARE_FORENSICS_DIVE",
    "HMGCC_DIVES",
    "DiveSpec",
    "DuckLakeStorageMode",
    "connect_analytical_duckdb",
    "execute_all_hmgcc_dives",
    "hydrate_cocreation_portfolio_tables",
    "hydrate_geospatial_corridor_tables",
    "hydrate_hardware_forensics_tables",
    "query_cocreation_portfolio_dive",
    "query_geospatial_corridor_dive",
    "query_hardware_forensics_dive",
    "resolve_storage_mode",
]
