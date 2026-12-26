"""Dagster ConfigurableResources for the standalone HMGCC 5-stage pipeline (`orchestration.resources`)."""
from __future__ import annotations

import dagster as dg

from agents.security import ClearanceScope, get_clearance_policy
from dlt_sources.common.destinations import resolve_dlt_destination


class HmgccAirGapConfigResource(dg.ConfigurableResource):
    """Runtime clearance & local inference configuration resource."""

    clearance_scope: str = "internal"
    unsloth_base_url: str = "http://localhost:8888/v1"
    airgapped: bool = True

    def resolve_policy(self):
        return get_clearance_policy(
            ClearanceScope(self.clearance_scope),
            unsloth_base_url=self.unsloth_base_url,
        )


class HmgccLakehouseResource(dg.ConfigurableResource):
    """Offline-first DuckDB / DuckLake analytical storage resource."""

    dataset_name: str = "hmgcc_lakehouse"
    use_ducklake: bool = False
    airgapped: bool = True

    def resolve_destination(self):
        return resolve_dlt_destination(
            use_ducklake=self.use_ducklake,
            airgapped=self.airgapped,
            dataset_name=self.dataset_name,
        )


all_resources: dict[str, object] = {
    "airgap_config": HmgccAirGapConfigResource(),
    "lakehouse": HmgccLakehouseResource(),
}

__all__ = [
    "HmgccAirGapConfigResource",
    "HmgccLakehouseResource",
    "all_resources",
]
