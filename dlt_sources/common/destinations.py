"""DuckLake / DuckDB / MotherDuck / Garage S3 / LanceDB destination router for HMGCC DLT pipelines."""
from __future__ import annotations

import os
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path
from typing import Any

import dlt


class DestinationKind(StrEnum):
    DUCKDB = "duckdb"
    DUCKLAKE = "ducklake"
    MOTHERDUCK = "motherduck"
    GARAGE_S3 = "filesystem"
    LANCEDB = "lancedb"


@dataclass(frozen=True)
class ResolvedDltDestination:
    kind: DestinationKind
    dlt_destination_name: str
    dataset_name: str
    airgapped_local: bool
    endpoint_hint: str


def resolve_dlt_destination(
    *,
    use_ducklake: bool | None = None,
    airgapped: bool | None = None,
    dataset_name: str = "hmgcc_lakehouse",
) -> ResolvedDltDestination:
    """Resolve the active DLT destination respecting `HMGCC_AIRGAP_MODE` and `USE_DUCKLAKE`."""
    is_airgap = (
        airgapped
        if airgapped is not None
        else os.getenv("HMGCC_AIRGAP_MODE", "strict_airgap").lower() in {"1", "true", "strict_airgap", "airgap"}
    )
    if is_airgap:
        db_path = os.getenv("HMGCC_LOCAL_DUCKDB_PATH", ":memory:")
        return ResolvedDltDestination(
            kind=DestinationKind.DUCKDB,
            dlt_destination_name="duckdb",
            dataset_name=dataset_name,
            airgapped_local=True,
            endpoint_hint=db_path,
        )

    want_ducklake = (
        use_ducklake
        if use_ducklake is not None
        else os.getenv("USE_DUCKLAKE", "false").lower() in {"1", "true", "yes"}
    )
    if want_ducklake and os.getenv("MOTHERDUCK_TOKEN"):
        return ResolvedDltDestination(
            kind=DestinationKind.MOTHERDUCK,
            dlt_destination_name="motherduck",
            dataset_name=dataset_name,
            airgapped_local=False,
            endpoint_hint=f"md:{os.getenv('MOTHERDUCK_DATABASE', 'hmgcc')}",
        )
    if want_ducklake:
        return ResolvedDltDestination(
            kind=DestinationKind.DUCKLAKE,
            dlt_destination_name="duckdb",
            dataset_name=dataset_name,
            airgapped_local=True,
            endpoint_hint=os.getenv("HMGCC_GARAGE_S3_ENDPOINT", "http://lakehouse-garage:3900"),
        )
    return ResolvedDltDestination(
        kind=DestinationKind.DUCKDB,
        dlt_destination_name="duckdb",
        dataset_name=dataset_name,
        airgapped_local=True,
        endpoint_hint=":memory:",
    )


def build_hmgcc_pipeline(
    pipeline_name: str,
    *,
    dataset_name: str = "hmgcc_lakehouse",
    pipelines_dir: Path | None = None,
    destination: Any = None,
) -> Any:
    """Create a `dlt.pipeline` configured for offline/test isolation (`DLT_DISABLE_PLUGINS=true`)."""
    os.environ.setdefault("DLT_DISABLE_PLUGINS", "true")
    resolved = resolve_dlt_destination(dataset_name=dataset_name)
    kwargs: dict[str, Any] = {
        "pipeline_name": pipeline_name,
        "destination": destination or resolved.dlt_destination_name,
        "dataset_name": dataset_name,
    }
    if pipelines_dir is not None:
        kwargs["pipelines_dir"] = str(pipelines_dir)
    return dlt.pipeline(**kwargs)


__all__ = [
    "DestinationKind",
    "ResolvedDltDestination",
    "build_hmgcc_pipeline",
    "resolve_dlt_destination",
]
