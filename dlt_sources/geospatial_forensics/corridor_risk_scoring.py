"""H3-Hexagon-Only Freight & Border Corridor Anomaly Risk Scoring (`dlt_sources.geospatial_forensics`).

Refactored from the `cianchosaint` spatial risk engine for UK mail-sorting hubs,
air-freight terminals, and maritime border corridors supporting HMGCC Counterfeit
Phone Finder (`78b7c162`) throughput prioritization:
- Scores **physical Uber H3 resolution-9 hexagons ONLY** (`entity_scope == "H3_HEXAGON"`).
- Fails closed (`PrivacyBoundaryError`) if any input payload contains PII, ANPR,
  consignee name, address, or individual-identifying keys (UK DPA 2018 compliant).
"""
from __future__ import annotations

import math
from collections.abc import Iterator, Mapping
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from typing import Any

import dlt

ENTITY_SCOPE_H3 = "H3_HEXAGON"

FORBIDDEN_PII_KEYS: frozenset[str] = frozenset(
    {
        "plate",
        "plate_number",
        "plate_text",
        "vrm",
        "anpr",
        "driver_name",
        "consignee_name",
        "sender_name",
        "owner_name",
        "keeper_name",
        "full_name",
        "email",
        "phone",
        "imei",
        "imsi",
        "address",
        "home_address",
        "delivery_address",
        "dob",
        "date_of_birth",
        "nin",
        "ppsn",
        "passport_number",
        "social_handle",
        "username",
    }
)


class PrivacyBoundaryError(PermissionError):
    """Raised when non-H3 scope or PII/ANPR/consignee keys enter spatial corridor scoring."""


@dataclass(frozen=True)
class CorridorRiskInputs:
    h3_res9: str
    valid_ts: str
    jurisdiction: str
    corridor_label: str = "uk_freight_hub"
    entity_scope: str = ENTITY_SCOPE_H3
    parcel_throughput_norm: float | None = None
    electronics_anomaly_rate_norm: float | None = None
    route_disruption_norm: float | None = None
    temporal_shift_norm: float | None = None
    inspection_lab_distance_minutes: float | None = None
    missing_neutral_floor: float = 0.2


@dataclass(frozen=True)
class CorridorRiskResult:
    h3_res9: str
    valid_ts: str
    jurisdiction: str
    corridor_label: str
    entity_scope: str
    throughput_score: float
    anomaly_rate_score: float
    disruption_score: float
    temporal_score: float
    lab_isolation_score: float
    expected_corridor_risk_score: float
    risk_band: str
    missing_factors: tuple[str, ...]
    osint_ceiling_enforced: bool = True
    analyst_review_required: bool = True

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def assert_h3_only_no_pii(payload: Mapping[str, Any]) -> None:
    """Fail-closed check enforcing H3-only spatial scope and zero PII/ANPR/IMEI keys."""
    scope = payload.get("entity_scope", ENTITY_SCOPE_H3)
    if scope != ENTITY_SCOPE_H3:
        raise PrivacyBoundaryError(
            f"Spatial corridor scoring only permits entity_scope='{ENTITY_SCOPE_H3}', got '{scope}'."
        )
    bad_keys = sorted(k for k in payload if str(k).strip().lower() in FORBIDDEN_PII_KEYS)
    if bad_keys:
        raise PrivacyBoundaryError(
            f"Forbidden PII/ANPR/consignee keys detected in H3 corridor payload: {bad_keys}"
        )


def _clamp01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def estimate_travel_minutes_haversine(
    origin_lat: float,
    origin_lon: float,
    dest_lat: float,
    dest_lon: float,
    *,
    detour_factor: float = 1.30,
    avg_speed_kmh: float = 60.0,
) -> float:
    """Deterministic offline great-circle x detour travel-time fallback."""
    r_km = 6371.0088
    lat1, lon1 = math.radians(origin_lat), math.radians(origin_lon)
    lat2, lon2 = math.radians(dest_lat), math.radians(dest_lon)
    a = (
        math.sin((lat2 - lat1) / 2.0) ** 2
        + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2.0) ** 2
    )
    km = 2.0 * r_km * math.asin(min(1.0, math.sqrt(a))) * detour_factor
    return round((km / avg_speed_kmh) * 60.0, 2)


def _band_for_score(score: float) -> str:
    if score >= 0.65:
        return "CRITICAL"
    if score >= 0.40:
        return "HIGH"
    if score >= 0.20:
        return "MODERATE"
    return "LOW"


def compute_freight_corridor_risk_score(
    inputs: CorridorRiskInputs,
    *,
    raw_payload: Mapping[str, Any] | None = None,
) -> CorridorRiskResult:
    """Compute the 5-factor H3 freight-hub electronics screening prioritization score."""
    if raw_payload is not None:
        assert_h3_only_no_pii(raw_payload)
    assert_h3_only_no_pii({"entity_scope": inputs.entity_scope})

    if not inputs.h3_res9 or not str(inputs.h3_res9).strip():
        raise ValueError("h3_res9 must be a non-empty H3 cell identifier")

    floor = _clamp01(inputs.missing_neutral_floor)
    missing: list[str] = []

    def _resolve(name: str, val: float | None) -> float:
        if val is None:
            missing.append(name)
            return floor
        return round(_clamp01(val), 4)

    f_thr = _resolve("parcel_throughput_norm", inputs.parcel_throughput_norm)
    f_ano = _resolve("electronics_anomaly_rate_norm", inputs.electronics_anomaly_rate_norm)
    f_dis = _resolve("route_disruption_norm", inputs.route_disruption_norm)
    f_tmp = _resolve("temporal_shift_norm", inputs.temporal_shift_norm)
    iso_raw = (
        _clamp01(inputs.inspection_lab_distance_minutes / 60.0)
        if inputs.inspection_lab_distance_minutes is not None
        else None
    )
    f_iso = _resolve("inspection_lab_isolation", iso_raw)

    product = f_thr * f_ano * f_dis * f_tmp * f_iso
    score = round(product ** 0.2, 4) if product > 0.0 else 0.0

    return CorridorRiskResult(
        h3_res9=inputs.h3_res9,
        valid_ts=inputs.valid_ts,
        jurisdiction=inputs.jurisdiction,
        corridor_label=inputs.corridor_label,
        entity_scope=ENTITY_SCOPE_H3,
        throughput_score=f_thr,
        anomaly_rate_score=f_ano,
        disruption_score=f_dis,
        temporal_score=f_tmp,
        lab_isolation_score=f_iso,
        expected_corridor_risk_score=score,
        risk_band=_band_for_score(score),
        missing_factors=tuple(missing),
    )


REFERENCE_UK_FREIGHT_CORRIDORS: tuple[CorridorRiskInputs, ...] = (
    CorridorRiskInputs(
        h3_res9="89195d2a4afffff",
        valid_ts="2026-12-26T12:00:00Z",
        jurisdiction="uk_eng",
        corridor_label="East Midlands Air Freight & Mail Sorting Hub",
        parcel_throughput_norm=0.92,
        electronics_anomaly_rate_norm=0.78,
        route_disruption_norm=0.55,
        temporal_shift_norm=0.80,
        inspection_lab_distance_minutes=28.0,
    ),
    CorridorRiskInputs(
        h3_res9="89194ad32bfffff",
        valid_ts="2026-12-26T12:00:00Z",
        jurisdiction="uk_eng",
        corridor_label="Heathrow Worldwide Distribution Centre",
        parcel_throughput_norm=0.96,
        electronics_anomaly_rate_norm=0.84,
        route_disruption_norm=0.60,
        temporal_shift_norm=0.75,
        inspection_lab_distance_minutes=22.0,
    ),
    CorridorRiskInputs(
        h3_res9="89194e6193fffff",
        valid_ts="2026-12-26T12:00:00Z",
        jurisdiction="uk_eng",
        corridor_label="Felixstowe Container & Parcel Terminal",
        parcel_throughput_norm=0.88,
        electronics_anomaly_rate_norm=0.71,
        route_disruption_norm=0.52,
        temporal_shift_norm=0.68,
        inspection_lab_distance_minutes=41.0,
    ),
    CorridorRiskInputs(
        h3_res9="89186182c4fffff",
        valid_ts="2026-12-26T12:00:00Z",
        jurisdiction="uk_ni",
        corridor_label="Belfast Harbour & International Freight Gate",
        parcel_throughput_norm=0.64,
        electronics_anomaly_rate_norm=0.48,
        route_disruption_norm=0.42,
        temporal_shift_norm=0.55,
        inspection_lab_distance_minutes=19.0,
    ),
)


@dlt.source(name="hmgcc_freight_corridor_forensics")
def hmgcc_freight_corridor_forensics_source():
    now = datetime.now(UTC).isoformat()

    @dlt.resource(
        name="h3_freight_corridor_risk_scores",
        write_disposition="merge",
        primary_key=["h3_res9", "valid_ts"],
    )
    def h3_freight_corridor_risk_scores() -> Iterator[dict[str, Any]]:
        for item in REFERENCE_UK_FREIGHT_CORRIDORS:
            scored = compute_freight_corridor_risk_score(item).to_dict()
            scored["missing_factors"] = list(scored["missing_factors"])
            scored["source_url"] = "https://www.gov.uk/government/organisations/ministry-of-defence"
            scored["ingested_at"] = now
            yield scored

    return (h3_freight_corridor_risk_scores,)


__all__ = [
    "ENTITY_SCOPE_H3",
    "FORBIDDEN_PII_KEYS",
    "REFERENCE_UK_FREIGHT_CORRIDORS",
    "CorridorRiskInputs",
    "CorridorRiskResult",
    "PrivacyBoundaryError",
    "assert_h3_only_no_pii",
    "compute_freight_corridor_risk_score",
    "estimate_travel_minutes_haversine",
    "hmgcc_freight_corridor_forensics_source",
]
