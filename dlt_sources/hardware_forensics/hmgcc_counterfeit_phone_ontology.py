"""HMGCC Counterfeit Phone Finder Hardware Forensics Ontology (`dlt_sources.hardware_forensics`).

Hydrates normalized DuckLake tables for the January 14, 2027 HMGCC Co-Creation bid:
1. `counterfeit_phone_dataset_licensing` — strict IP firewall (`deliverable_to_hmgcc=True` vs `False`)
2. `hardware_implant_signature_taxonomy` — 4-class covert implant & counterfeit modification signatures
3. `counterfeit_phone_reference_topologies` — 12 phone models across 5 OEMs (`Apple`, `Samsung`, `Google`, `Fairphone`, `Nothing`; flagship + mid-range)
4. `freight_xray_scanner_specifications` — `.HIF`, NEMA `DICOS (.dcs)`, `.TIFF`, `.BMP`, `.JPEG`, `.PNG` & 0.5-2.0 mm freight scanner physics bounds
5. `hmgcc_counterfeit_phone_bid_milestones` — Stage 1 (Jan 14), Stage 2 (Feb 4), Pitch Day (Mar 2), Kick-Off (Mar 19)
"""
from __future__ import annotations

from collections.abc import Iterator
from datetime import UTC, datetime
from typing import Any

import dlt

SOURCE_GDRIVE_DOC_ID = "1CxW3pe7JTGS08peUU2dsY7PTasYsx60g2hTEUJR8TC0"
XRAY_DATASETS_GDRIVE_DOC_ID = "1nKW4PiuKyeVYmon61Ym5-noZga2qyJYhegIoULxswCE"
SUPERSEDED_XRAY_DOC_IDS: tuple[str, ...] = ("1pKB6xtnrlLAnuvujBTso1cVhS_3cXzVJyfEsfy--1ro",)
SUPPORTED_XRAY_IMAGE_FORMATS: tuple[str, ...] = ("HIF", "DICOS", "JPEG", "TIFF", "BMP", "PNG")

DATASET_LICENSING_ROWS: tuple[dict[str, Any], ...] = (
    {
        "asset_class_id": "academic_xray_benchmarks_non_deliverable",
        "license_tier": "benchmark_only",
        "deliverable_to_hmgcc": False,
        "spdx_license": "Academic-NC-Benchmark-Only",
        "description": "Academic/restricted datasets (HiXray, LDXray, PIDray, SIXray, ALERT CT, Lumafield, iFixit) quarantined from sponsor dataset handover.",
        "source_gdrive_doc_id": XRAY_DATASETS_GDRIVE_DOC_ID,
    },
    {
        "asset_class_id": "open_ecad_3d_component_geometries",
        "license_tier": "permissive_royalty_free",
        "deliverable_to_hmgcc": True,
        "spdx_license": "CC-BY-4.0 OR MIT OR BSD-3-Clause",
        "description": "Permissive 3D ECAD macro-component geometries, COMPASS-XP (CC-BY-4.0), FICS PCB (CC-BY-4.0), and Zenodo 21700 EDDT references.",
        "source_gdrive_doc_id": SOURCE_GDRIVE_DOC_ID,
    },
    {
        "asset_class_id": "physics_guided_synthetic_xray_mutations",
        "license_tier": "generated_royalty_free",
        "deliverable_to_hmgcc": True,
        "spdx_license": "Apache-2.0",
        "description": "Beer-Lambert polychromatic synthetic smartphone X-ray & 4-class procedural threat-mutation training pairs for Cranfield/HMGCC handover.",
        "source_gdrive_doc_id": SOURCE_GDRIVE_DOC_ID,
    },
    {
        "asset_class_id": "gvirtualxray_physics_synthesis",
        "license_tier": "permissive_royalty_free",
        "deliverable_to_hmgcc": True,
        "spdx_license": "BSD-3-Clause",
        "description": "Permissive BSD-3-Clause gVirtualXRay GPU polychromatic Beer-Lambert attenuation synthesis substrate.",
        "source_gdrive_doc_id": XRAY_DATASETS_GDRIVE_DOC_ID,
    },
)

IMPLANT_SIGNATURE_TAXONOMY: tuple[dict[str, Any], ...] = (
    {
        "signature_id": "rf_miniature_ble_wifi_implant",
        "modality": "x_ray_and_rf",
        "category": "miniature_wireless_implant",
        "gaffer_edge_group": "ParasiticImplantTap",
        "description": "Covert miniature BLE/Wi-Fi transceiver + parasitic power/bus trace tap adjacent to RF shield cans or antenna keep-out zones.",
    },
    {
        "signature_id": "optical_led_laser_implant",
        "modality": "x_ray_and_optical",
        "category": "miniature_optical_implant",
        "gaffer_edge_group": "OpticalExfiltrationPath",
        "description": "Covert miniature LED/IR/laser optical exfiltration emitter positioned near chassis seam, SIM tray, or camera bezel aperture.",
    },
    {
        "signature_id": "counterfeit_bms_or_security_silicon",
        "modality": "x_ray_dual_energy",
        "category": "counterfeit_silicon_or_battery_shift",
        "gaffer_edge_group": "TopologicalDeviation",
        "description": "Counterfeit/shifted Li-ion battery protection BMS IC or downgraded/missing Secure Enclave / Titan M2 / Knox Vault package footprint.",
    },
    {
        "signature_id": "reworked_bga_interposer_shim",
        "modality": "x_ray_multi_energy",
        "category": "package_interposer_modification",
        "gaffer_edge_group": "TopologicalDeviation",
        "description": "Reworked BGA interposer shim or anomalous high-Z lead-solder attenuation beneath primary SoC/flash shield cans.",
    },
)

# 12 phone models across 5 OEMs (Apple, Samsung, Google, Fairphone, Nothing) — flagship + mid-range mix
REFERENCE_PHONE_TOPOLOGIES: tuple[dict[str, Any], ...] = (
    {"phone_model_id": "apple_iphone_16_pro", "manufacturer": "Apple", "model_name": "iPhone 16 Pro", "device_tier": "flagship", "security_silicon": "Apple Secure Enclave (A18 Pro)", "battery_topology": "L-shaped steel-cased Li-ion cell + dual BMS tab", "deliverable_to_hmgcc": True},
    {"phone_model_id": "apple_iphone_16e", "manufacturer": "Apple", "model_name": "iPhone 16e", "device_tier": "mid_range", "security_silicon": "Apple Secure Enclave (A18)", "battery_topology": "Rectangular pouch Li-ion cell + single flex BMS", "deliverable_to_hmgcc": True},
    {"phone_model_id": "apple_iphone_15", "manufacturer": "Apple", "model_name": "iPhone 15", "device_tier": "flagship", "security_silicon": "Apple Secure Enclave (A16)", "battery_topology": "Rectangular foil pouch Li-ion + MagSafe copper coil ring", "deliverable_to_hmgcc": True},
    {"phone_model_id": "samsung_galaxy_s25_ultra", "manufacturer": "Samsung", "model_name": "Galaxy S25 Ultra", "device_tier": "flagship", "security_silicon": "Samsung Knox Vault EAL5+", "battery_topology": "5000mAh rectangular pouch + Wacom S-Pen digitizer bay", "deliverable_to_hmgcc": True},
    {"phone_model_id": "samsung_galaxy_a56_5g", "manufacturer": "Samsung", "model_name": "Galaxy A56 5G", "device_tier": "mid_range", "security_silicon": "Samsung Knox Vault EAL5+", "battery_topology": "5000mAh single-cell pouch + bottom USB-C sub-board coax", "deliverable_to_hmgcc": True},
    {"phone_model_id": "samsung_galaxy_a27_5g", "manufacturer": "Samsung", "model_name": "Galaxy A27 5G", "device_tier": "mid_range", "security_silicon": "Samsung Knox Vault EAL5+", "battery_topology": "5000mAh pouch cell + dual FPC ribbon interconnects", "deliverable_to_hmgcc": True},
    {"phone_model_id": "google_pixel_9_pro", "manufacturer": "Google", "model_name": "Pixel 9 Pro", "device_tier": "flagship", "security_silicon": "Google Titan M2 + Tensor G4", "battery_topology": "4700mAh pouch + horizontal visor RF shield topology", "deliverable_to_hmgcc": True},
    {"phone_model_id": "google_pixel_9a", "manufacturer": "Google", "model_name": "Pixel 9a", "device_tier": "mid_range", "security_silicon": "Google Titan M2 + Tensor G4", "battery_topology": "5100mAh high-density pouch + compact upper logic board", "deliverable_to_hmgcc": True},
    {"phone_model_id": "google_pixel_10_pro_fold", "manufacturer": "Google", "model_name": "Pixel 10 Pro Fold", "device_tier": "flagship", "security_silicon": "Google Titan M2 + Tensor G5", "battery_topology": "Dual split-cell foldable pouch across titanium hinge spine", "deliverable_to_hmgcc": True},
    {"phone_model_id": "fairphone_5_modular", "manufacturer": "Fairphone", "model_name": "Fairphone 5", "device_tier": "mid_range", "security_silicon": "Qualcomm QCM6490 Hardware Root-of-Trust", "battery_topology": "Removable hard-cased Li-ion pack + modular pogo-pin daughterboards", "deliverable_to_hmgcc": True},
    {"phone_model_id": "nothing_phone_2", "manufacturer": "Nothing", "model_name": "Nothing Phone (2)", "device_tier": "flagship", "security_silicon": "Qualcomm SPU (Snapdragon 8+ Gen 1)", "battery_topology": "4700mAh pouch + multi-segment Glyph LED flex-strip ring", "deliverable_to_hmgcc": True},
    {"phone_model_id": "nothing_phone_2a", "manufacturer": "Nothing", "model_name": "Nothing Phone (2a)", "device_tier": "mid_range", "security_silicon": "MediaTek Hardware TEE", "battery_topology": "5000mAh pouch + centred horizontal dual-camera bridge", "deliverable_to_hmgcc": True},
)

FREIGHT_SCANNER_SPECS: tuple[dict[str, Any], ...] = (
    {
        "format_id": "hif_high_dynamic_range_freight",
        "extension": ".hif",
        "standard": "ISO-BMFF High-Bit-Depth Freight Radiograph Container",
        "voxel_pitch_mm_range": "0.5-1.5",
        "dual_energy_zeff": True,
    },
    {
        "format_id": "nema_dicos_aviation_cargo",
        "extension": ".dcs",
        "standard": "NEMA IIC 1 v02A DICOS (Digital Imaging and Communications in Security)",
        "voxel_pitch_mm_range": "0.5-2.0",
        "dual_energy_zeff": True,
    },
    {
        "format_id": "tiff_16bit_lossless_ndt",
        "extension": ".tiff",
        "standard": "16-bit Lossless Grayscale / Multi-Channel NDT Radiograph",
        "voxel_pitch_mm_range": "0.2-1.5",
        "dual_energy_zeff": True,
    },
    {
        "format_id": "bmp_uncompressed_conveyor",
        "extension": ".bmp",
        "standard": "Uncompressed 8-bit/24-bit Conveyor Frame Export",
        "voxel_pitch_mm_range": "0.8-2.0",
        "dual_energy_zeff": False,
    },
    {
        "format_id": "jpeg_operator_preview",
        "extension": ".jpg",
        "standard": "Routine Freight Terminal Screening Snapshot",
        "voxel_pitch_mm_range": "0.8-2.0",
        "dual_energy_zeff": False,
    },
)

BID_MILESTONES: tuple[dict[str, Any], ...] = (
    {"milestone_id": "stage1_jan14_pitch", "stage": "Stage 1 — Desirability (<=1 Page / 1 Slide)", "due_date": "2027-01-14", "budget_cap_gbp_ex_vat": 60000, "minimum_trl": 5, "target_trl": 6},
    {"milestone_id": "stage2_feb04_proposal", "stage": "Stage 2 — Feasibility, Desirability, Viability & Budget (<=6 Pages / 6 Slides)", "due_date": "2027-02-04", "budget_cap_gbp_ex_vat": 60000, "minimum_trl": 5, "target_trl": 6},
    {"milestone_id": "milton_keynes_pitch_day", "stage": "Pitch Day — 20-Minute Presentation & Q&A (Milton Keynes)", "due_date": "2027-03-02", "budget_cap_gbp_ex_vat": 60000, "minimum_trl": 5, "target_trl": 6},
    {"milestone_id": "cranfield_12w_kickoff", "stage": "Target 12-Week Project Kick-Off (Cranfield University Contract)", "due_date": "2027-03-19", "budget_cap_gbp_ex_vat": 60000, "minimum_trl": 5, "target_trl": 6},
)


def fetch_hardware_forensics_corpus_records() -> list[dict[str, Any]]:
    """Flatten hardware forensics ontology records with `title`, `summary`, `markdown_text` for CocoIndex 1.4."""
    now = datetime.now(UTC).isoformat()
    records: list[dict[str, Any]] = []
    for row in DATASET_LICENSING_ROWS:
        title = f"IP Firewall — {row['asset_class_id']} (deliverable={row['deliverable_to_hmgcc']})"
        records.append(
            {
                "record_id": f"lic_{row['asset_class_id']}",
                "category": "dataset_licensing",
                "title": title,
                "summary": row["description"],
                "description": row["description"],
                "markdown_text": f"# {title}\n\n- Tier: `{row['license_tier']}`\n- SPDX: `{row['spdx_license']}`\n\n{row['description']}",
                "content_text": row["description"],
                "deliverable_to_hmgcc": row["deliverable_to_hmgcc"],
                "source_url": "https://www.hmgcc.gov.uk/",
                "ingested_at": now,
            }
        )
    for sig in IMPLANT_SIGNATURE_TAXONOMY:
        title = f"Implant Signature — {sig['signature_id']}"
        records.append(
            {
                "record_id": f"sig_{sig['signature_id']}",
                "category": "implant_signature",
                "title": title,
                "summary": sig["description"],
                "description": sig["description"],
                "markdown_text": f"# {title}\n\n- Modality: `{sig['modality']}`\n- Gaffer Edge: `{sig['gaffer_edge_group']}`\n\n{sig['description']}",
                "content_text": sig["description"],
                "deliverable_to_hmgcc": True,
                "source_url": "https://www.hmgcc.gov.uk/",
                "ingested_at": now,
            }
        )
    return records


@dlt.source(name="hmgcc_counterfeit_phone_ontology")
def hmgcc_counterfeit_phone_ontology_source():
    now = datetime.now(UTC).isoformat()

    @dlt.resource(
        name="counterfeit_phone_dataset_licensing",
        write_disposition="merge",
        primary_key=["asset_class_id"],
    )
    def counterfeit_phone_dataset_licensing() -> Iterator[dict[str, Any]]:
        for row in DATASET_LICENSING_ROWS:
            yield {**row, "source_url": "https://www.hmgcc.gov.uk/", "ingested_at": now}

    @dlt.resource(
        name="hardware_implant_signature_taxonomy",
        write_disposition="merge",
        primary_key=["signature_id"],
    )
    def hardware_implant_signature_taxonomy() -> Iterator[dict[str, Any]]:
        for row in IMPLANT_SIGNATURE_TAXONOMY:
            yield {**row, "source_url": "https://www.hmgcc.gov.uk/", "ingested_at": now}

    @dlt.resource(
        name="counterfeit_phone_reference_topologies",
        write_disposition="merge",
        primary_key=["phone_model_id"],
    )
    def counterfeit_phone_reference_topologies() -> Iterator[dict[str, Any]]:
        for row in REFERENCE_PHONE_TOPOLOGIES:
            yield {
                **row,
                "supported_xray_formats": list(SUPPORTED_XRAY_IMAGE_FORMATS),
                "source_url": "https://www.hmgcc.gov.uk/",
                "ingested_at": now,
            }

    @dlt.resource(
        name="freight_xray_scanner_specifications",
        write_disposition="merge",
        primary_key=["format_id"],
    )
    def freight_xray_scanner_specifications() -> Iterator[dict[str, Any]]:
        for row in FREIGHT_SCANNER_SPECS:
            yield {**row, "source_url": "https://www.hmgcc.gov.uk/", "ingested_at": now}

    @dlt.resource(
        name="hmgcc_counterfeit_phone_bid_milestones",
        write_disposition="merge",
        primary_key=["milestone_id"],
    )
    def hmgcc_counterfeit_phone_bid_milestones() -> Iterator[dict[str, Any]]:
        for row in BID_MILESTONES:
            yield {**row, "source_url": "https://www.hmgcc.gov.uk/", "ingested_at": now}

    return (
        counterfeit_phone_dataset_licensing,
        hardware_implant_signature_taxonomy,
        counterfeit_phone_reference_topologies,
        freight_xray_scanner_specifications,
        hmgcc_counterfeit_phone_bid_milestones,
    )


__all__ = [
    "BID_MILESTONES",
    "DATASET_LICENSING_ROWS",
    "FREIGHT_SCANNER_SPECS",
    "IMPLANT_SIGNATURE_TAXONOMY",
    "REFERENCE_PHONE_TOPOLOGIES",
    "SOURCE_GDRIVE_DOC_ID",
    "SUPERSEDED_XRAY_DOC_IDS",
    "SUPPORTED_XRAY_IMAGE_FORMATS",
    "XRAY_DATASETS_GDRIVE_DOC_ID",
    "fetch_hardware_forensics_corpus_records",
    "hmgcc_counterfeit_phone_ontology_source",
]
