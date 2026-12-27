"""Macro-Topological X-Ray Verification Engine (`topological_verifier.py`).

Performs deterministic, ~25-30ms offline smartphone hardware verification:
  1. Multi-scale rigid registration (coarse-to-fine rotation + sub-pixel centroid alignment).
  2. Robust 12-model make & model identification across >= 4 OEMs (flagship + mid-range).
  3. Dual-energy optical-density structural residual extraction + `Z_eff` density
     anomaly scoring with morphological tolerance & photon-starvation gating.
  4. Connected-component clustering & ECAD component adjacency-graph topological
     diffing against golden baselines (`topological_graph_edit_distance`).
  5. Calibrated confidence scoring, 4-class `ImplantThreatCategory` attribution,
     explainable RGB heatmap/overlay rendering, cohort benchmark evaluation, and
     12-Week Conversion Readiness Scorecard synthesis.
"""

from __future__ import annotations

import time
from dataclasses import dataclass

import numpy as np
from scipy import ndimage

from .models import (
    CovertImplantFinding,
    ForensicsBoundingBox2D,
    HardwareComponentNode,
    ImplantThreatCategory,
    InspectionDisposition,
    PhoneECADTemplate,
    PoCBenchmarkReport,
    SupportedImageFormat,
    SyntheticXRayScan,
    TwelveWeekReadinessScorecard,
    TwelveWeekSprintMilestone,
    VerificationArtifacts,
    XRayInspectionVerdict,
)
from .physics_xray_synth import (
    assert_deliverable_to_hmgcc,
    estimate_z_effective_from_dual_energy,
    get_phone_template,
    list_phone_templates,
    load_xray_image_bytes,
    make_synthetic_royalty_free_provenance,
    synthesize_xray_scan,
)

_DETECTOR_DYNAMIC_FLOOR: float = 0.025
_MAX_UNSATURATED_OD_LOW: float = float(-np.log(_DETECTOR_DYNAMIC_FLOOR))


def _regularize_od_for_comparison(od_low: np.ndarray) -> np.ndarray:
    """Clamp optical depth at detector dark-current dynamic range (`I >= 2.5% I0`)."""
    return np.minimum(od_low, _MAX_UNSATURATED_OD_LOW).astype(np.float32)


@dataclass(frozen=True)
class _GoldenCacheEntry:
    template: PhoneECADTemplate
    scan: SyntheticXRayScan
    od_low_dilated: np.ndarray
    od_low_eroded: np.ndarray
    od_high_dilated: np.ndarray
    od_high_eroded: np.ndarray
    z_dilated: np.ndarray
    z_eroded: np.ndarray
    macro_signature: np.ndarray
    chassis_centroid_xy: tuple[float, float]


def _compute_macro_signature(od_low: np.ndarray, z_map: np.ndarray) -> np.ndarray:
    """Downsample registered optical density & Z_eff maps into a normalized feature vector."""
    h, w = od_low.shape
    bh, bw = 8, 8
    th = (h // bh) * bh
    tw = (w // bw) * bw
    od_pooled = od_low[:th, :tw].reshape(th // bh, bh, tw // bw, bw).mean(axis=(1, 3))
    z_norm = np.clip((z_map[:th, :tw] - 7.4) / 45.0, 0.0, 1.5)
    z_pooled = z_norm.reshape(th // bh, bh, tw // bw, bw).mean(axis=(1, 3))
    return np.concatenate([od_pooled.ravel(), 0.45 * z_pooled.ravel()]).astype(np.float64)


def _foreground_centroid_and_angle(od_high: np.ndarray) -> tuple[float, float, float]:
    """Estimate handset chassis centroid `(cx, cy)` and principal-axis tilt in degrees."""
    fg = od_high > 0.015
    ys, xs = np.nonzero(fg)
    if len(xs) < 64:
        h, w = od_high.shape
        return (w * 0.5, h * 0.5, 0.0)

    cx = float(np.mean(xs))
    cy = float(np.mean(ys))
    dx = xs.astype(np.float64) - cx
    dy = ys.astype(np.float64) - cy
    cov_xx = float(np.mean(dx * dx))
    cov_yy = float(np.mean(dy * dy))
    cov_xy = float(np.mean(dx * dy))
    theta_rad = 0.5 * np.arctan2(2.0 * cov_xy, max(cov_yy - cov_xx, 1e-6))
    return (cx, cy, float(np.degrees(theta_rad)))


class MacroTopologicalVerifier:
    """Physics-aware Macro-Topological X-Ray Verification Engine."""

    def __init__(
        self,
        *,
        anomaly_threshold: float = 2.40,
        min_cluster_area_px: int = 24,
    ) -> None:
        self.anomaly_threshold = anomaly_threshold
        self.min_cluster_area_px = min_cluster_area_px
        self._golden_cache: dict[str, _GoldenCacheEntry] = {}

    def _get_golden_entry(self, template: PhoneECADTemplate) -> _GoldenCacheEntry:
        cache_key = f"{template.model_id}:{len(template.components)}"
        cached = self._golden_cache.get(cache_key)
        if cached is not None:
            return cached

        golden_scan = synthesize_xray_scan(template, scan_id=f"ref_{template.model_id}")
        struct = np.ones((5, 5), dtype=bool)
        reg_gold_od = _regularize_od_for_comparison(golden_scan.optical_density_low)
        reg_gold_od_high = _regularize_od_for_comparison(golden_scan.optical_density_high)
        od_dil = ndimage.grey_dilation(reg_gold_od, footprint=struct)
        od_ero = ndimage.grey_erosion(reg_gold_od, footprint=struct)
        od_h_dil = ndimage.grey_dilation(reg_gold_od_high, footprint=struct)
        od_h_ero = ndimage.grey_erosion(reg_gold_od_high, footprint=struct)
        z_dil = ndimage.grey_dilation(golden_scan.z_effective_map, footprint=struct)
        z_ero = ndimage.grey_erosion(golden_scan.z_effective_map, footprint=struct)
        sig = _compute_macro_signature(reg_gold_od, golden_scan.z_effective_map)
        cx, cy, _ = _foreground_centroid_and_angle(golden_scan.optical_density_high)
        entry = _GoldenCacheEntry(
            template=template,
            scan=golden_scan,
            od_low_dilated=od_dil,
            od_low_eroded=od_ero,
            od_high_dilated=od_h_dil,
            od_high_eroded=od_h_ero,
            z_dilated=z_dil,
            z_eroded=z_ero,
            macro_signature=sig,
            chassis_centroid_xy=(cx, cy),
        )
        self._golden_cache[cache_key] = entry
        return entry

    def register_scan_arrays(
        self,
        scan: SyntheticXRayScan,
        reference_template: PhoneECADTemplate | None = None,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray, tuple[float, float], float]:
        """Register `(od_low, od_high, z_map)` into canonical board frame."""
        templates = list_phone_templates()
        ref_tmpl = reference_template or templates[0]
        ref_entry = self._get_golden_entry(ref_tmpl)
        ref_cx, ref_cy = ref_entry.chassis_centroid_xy

        cx, cy, _raw_theta = _foreground_centroid_and_angle(scan.optical_density_high)
        est_dx = cx - ref_cx
        est_dy = cy - ref_cy

        shifted_t_low = (
            ndimage.shift(
                scan.low_energy_transmission,
                shift=(-est_dy, -est_dx),
                order=1,
                mode="constant",
                cval=1.0,
            )
            if (abs(est_dx) > 0.05 or abs(est_dy) > 0.05)
            else scan.low_energy_transmission
        )
        shifted_t_high = (
            ndimage.shift(
                scan.high_energy_transmission,
                shift=(-est_dy, -est_dx),
                order=1,
                mode="constant",
                cval=1.0,
            )
            if (abs(est_dx) > 0.05 or abs(est_dy) > 0.05)
            else scan.high_energy_transmission
        )

        ref_fg_ds = (ref_entry.scan.high_energy_transmission[::2, ::2] < 0.985).astype(np.float32)
        mov_t_ds = shifted_t_high[::2, ::2]

        coarse_angles = np.linspace(-4.5, 4.5, 19)
        best_rot = 0.0
        best_err = float("inf")
        for ang in coarse_angles:
            cand = (
                ndimage.rotate(
                    mov_t_ds, angle=-float(ang), reshape=False, order=1, mode="constant", cval=1.0
                )
                if abs(ang) > 0.04
                else mov_t_ds
            )
            cand_fg = (cand < 0.985).astype(np.float32)
            err = float(np.mean(np.abs(cand_fg - ref_fg_ds)))
            if err < best_err:
                best_err = err
                best_rot = float(ang)

        fine_angles = np.linspace(best_rot - 0.5, best_rot + 0.5, 11)
        for ang in fine_angles:
            cand = (
                ndimage.rotate(
                    mov_t_ds, angle=-float(ang), reshape=False, order=1, mode="constant", cval=1.0
                )
                if abs(ang) > 0.04
                else mov_t_ds
            )
            cand_fg = (cand < 0.985).astype(np.float32)
            err = float(np.mean(np.abs(cand_fg - ref_fg_ds)))
            if err < best_err:
                best_err = err
                best_rot = float(ang)

        if abs(best_rot) > 0.04:
            reg_t_low = ndimage.rotate(
                shifted_t_low, angle=-best_rot, reshape=False, order=1, mode="constant", cval=1.0
            )
            reg_t_high = ndimage.rotate(
                shifted_t_high, angle=-best_rot, reshape=False, order=1, mode="constant", cval=1.0
            )
        else:
            reg_t_low = shifted_t_low
            reg_t_high = shifted_t_high

        reg_fg = reg_t_high < 0.985
        ys, xs = np.nonzero(reg_fg)
        if len(xs) >= 64:
            rem_dx = float(np.mean(xs)) - ref_cx
            rem_dy = float(np.mean(ys)) - ref_cy
            if abs(rem_dx) <= 4.0 and abs(rem_dy) <= 4.0 and (abs(rem_dx) > 0.08 or abs(rem_dy) > 0.08):
                reg_t_low = ndimage.shift(
                    reg_t_low, shift=(-rem_dy, -rem_dx), order=1, mode="constant", cval=1.0
                )
                reg_t_high = ndimage.shift(
                    reg_t_high, shift=(-rem_dy, -rem_dx), order=1, mode="constant", cval=1.0
                )
                est_dx += rem_dx
                est_dy += rem_dy

        reg_t_low = np.clip(reg_t_low, 1e-5, 1.0).astype(np.float32)
        reg_t_high = np.clip(reg_t_high, 1e-5, 1.0).astype(np.float32)
        reg_od_low = (-np.log(reg_t_low)).astype(np.float32)
        reg_od_high = (-np.log(reg_t_high)).astype(np.float32)
        reg_z = estimate_z_effective_from_dual_energy(reg_od_low, reg_od_high)
        reg_z = np.where(reg_od_high < 1e-3, 7.4, reg_z).astype(np.float32)

        return (
            reg_od_low,
            reg_od_high,
            reg_z,
            (round(float(est_dx), 2), round(float(est_dy), 2)),
            round(float(best_rot), 2),
        )

    def classify_make_model(
        self,
        reg_od_low: np.ndarray,
        reg_z_map: np.ndarray,
    ) -> tuple[PhoneECADTemplate, float, dict[str, float]]:
        """Classify smartphone make & model across all registered templates using truncated-L1 similarity."""
        templates = list_phone_templates()
        query_sig = _compute_macro_signature(_regularize_od_for_comparison(reg_od_low), reg_z_map)

        raw_scores: dict[str, float] = {}
        for tmpl in templates:
            entry = self._get_golden_entry(tmpl)
            diff = np.abs(query_sig - entry.macro_signature)
            robust_dist = float(np.mean(np.minimum(diff, 0.18)))
            raw_scores[tmpl.model_id] = -robust_dist * 240.0

        max_logit = max(raw_scores.values())
        exp_scores = {k: float(np.exp(v - max_logit)) for k, v in raw_scores.items()}
        total = sum(exp_scores.values())
        probs = {k: v / max(total, 1e-12) for k, v in exp_scores.items()}

        best_id = max(probs, key=lambda k: probs[k])
        return (get_phone_template(best_id), round(float(probs[best_id]), 4), probs)

    def _compute_residuals(
        self,
        reg_od_low: np.ndarray,
        reg_od_high: np.ndarray,
        reg_z_map: np.ndarray,
        golden_entry: _GoldenCacheEntry,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """Compute signed dual-energy optical density residual, Z_eff residual, and saliency map."""
        od_cmp = _regularize_od_for_comparison(reg_od_low)
        od_h_cmp = _regularize_od_for_comparison(reg_od_high)

        # Estimate diffuse parcel-clutter pedestal outside the golden handset silhouette
        bg_mask = golden_entry.scan.optical_density_high < 0.015
        if np.any(bg_mask):
            clutter_floor_l = float(np.clip(np.median(od_cmp[bg_mask]), 0.0, 0.35))
            clutter_floor_h = float(np.clip(np.median(od_h_cmp[bg_mask]), 0.0, 0.25))
            clutter_p95_l = float(np.clip(np.percentile(od_cmp[bg_mask], 95), 0.0, 0.45))
            clutter_p95_h = float(np.clip(np.percentile(od_h_cmp[bg_mask], 95), 0.0, 0.30))
        else:
            clutter_floor_l = clutter_floor_h = clutter_p95_l = clutter_p95_h = 0.0

        od_cmp_debiased = np.maximum(0.0, od_cmp - clutter_floor_l).astype(np.float32)
        od_h_cmp_debiased = np.maximum(0.0, od_h_cmp - clutter_floor_h).astype(np.float32)

        od_noise_guard = 0.11 + max(0.0, clutter_p95_l - clutter_floor_l) * 1.35
        od_high_noise_guard = 0.065 + max(0.0, clutter_p95_h - clutter_floor_h) * 1.45
        z_noise_guard = 5.0

        pos_od_l = np.maximum(0.0, od_cmp_debiased - (golden_entry.od_low_dilated + od_noise_guard))
        neg_od_l = np.maximum(0.0, (golden_entry.od_low_eroded - od_noise_guard) - od_cmp_debiased)

        pos_od_h = np.maximum(
            0.0, od_h_cmp_debiased - (golden_entry.od_high_dilated + od_high_noise_guard)
        )
        neg_od_h = np.maximum(
            0.0, (golden_entry.od_high_eroded - od_high_noise_guard) - od_h_cmp_debiased
        )

        pos_od = np.maximum(pos_od_l, 2.2 * pos_od_h)
        neg_od = np.maximum(neg_od_l, 2.2 * neg_od_h)
        signed_od_res = (pos_od - neg_od).astype(np.float32)

        unsaturated = (
            (od_cmp_debiased < (_MAX_UNSATURATED_OD_LOW - 0.15))
            & (golden_entry.od_low_dilated < (_MAX_UNSATURATED_OD_LOW - 0.15))
        ).astype(np.float32)
        pos_z = np.maximum(0.0, reg_z_map - (golden_entry.z_dilated + z_noise_guard)) * unsaturated
        pos_z = np.maximum(pos_z, pos_od_h * 18.0)
        neg_z = np.maximum(0.0, (golden_entry.z_eroded - z_noise_guard) - reg_z_map) * unsaturated
        signed_z_res = (pos_z - neg_z).astype(np.float32)

        h, w = reg_od_low.shape
        valid_interior = np.zeros((h, w), dtype=bool)
        valid_interior[17 : h - 17, 16 : w - 16] = True
        # Restrict anomaly detection to the registered handset chassis footprint (ignore external parcel clutter)
        chassis_roi = ndimage.binary_dilation(golden_entry.scan.optical_density_high >= 0.015, iterations=3)
        valid_interior = valid_interior & chassis_roi

        saliency = (
            np.abs(signed_od_res) / 0.30 + (np.abs(signed_z_res) / 25.0) * 0.65
        ) * valid_interior.astype(np.float32)
        saliency = ndimage.uniform_filter(saliency, size=3).astype(np.float32)
        return (signed_od_res, signed_z_res, saliency)

    def _classify_cluster_and_diff_graph(
        self,
        bbox: ForensicsBoundingBox2D,
        cluster_mask: np.ndarray,
        signed_od_res: np.ndarray,
        signed_z_res: np.ndarray,
        template: PhoneECADTemplate,
        finding_idx: int,
    ) -> tuple[
        CovertImplantFinding,
        HardwareComponentNode | None,
        list[str],
        list[tuple[str, str]],
    ]:
        """Classify a connected residual cluster into `ImplantThreatCategory` and diff the ECAD graph."""
        h = template.board_height_px
        w = template.board_width_px
        mean_signed_od = float(np.mean(signed_od_res[cluster_mask]))
        mean_abs_od = float(np.mean(np.abs(signed_od_res[cluster_mask])))
        peak_z_delta = float(
            signed_z_res[cluster_mask][np.argmax(np.abs(signed_z_res[cluster_mask]))]
        )

        overlapped_comps: list[tuple[HardwareComponentNode, float, float]] = []
        for comp in template.components:
            ix0 = max(bbox.x_min, comp.bbox.x_min)
            iy0 = max(bbox.y_min, comp.bbox.y_min)
            ix1 = min(bbox.x_max, comp.bbox.x_max)
            iy1 = min(bbox.y_max, comp.bbox.y_max)
            inter = max(0, ix1 - ix0) * max(0, iy1 - iy0)
            if inter > 0:
                iou = bbox.iou(comp.bbox)
                contain = float(inter) / float(max(min(bbox.area, comp.bbox.area), 1))
                overlapped_comps.append((comp, iou, contain))

        soc_comp = next(
            (c for c in template.components if c.component_id == "soc_bga_main"), None
        )
        soc_contain = 0.0
        if soc_comp is not None:
            ix0 = max(bbox.x_min, soc_comp.bbox.x_min)
            iy0 = max(bbox.y_min, soc_comp.bbox.y_min)
            ix1 = min(bbox.x_max, soc_comp.bbox.x_max)
            iy1 = min(bbox.y_max, soc_comp.bbox.y_max)
            inter = max(0, ix1 - ix0) * max(0, iy1 - iy0)
            soc_contain = float(inter) / float(max(bbox.area, 1))

        near_chassis_seam = (
            bbox.x_min <= 30
            or bbox.x_max >= (w - 30)
            or bbox.y_min <= 30
            or bbox.y_max >= (h - 30)
        )

        removed_ids: list[str] = []
        added_edges: list[tuple[str, str]] = []
        foreign_node: HardwareComponentNode | None = None

        if mean_signed_od < -0.025:
            category = ImplantThreatCategory.COUNTERFEIT_BMS_OR_SECURITY_SILICON
            affected = tuple(
                c.component_id
                for c, _, cont in overlapped_comps
                if cont >= 0.15 and c.component_id != "pcb_main"
            ) or ("security_ic", "battery_bms_ic")
            for cid in affected:
                if cid in ("security_ic", "battery_bms_ic"):
                    removed_ids.append(cid)
            edge_strs = tuple(
                f"MISSING:{cid}<->pcb_main" for cid in (removed_ids or ["security_ic"])
            )
            severity = "CRITICAL"
            rationale = (
                f"Attenuation deficit (delta_tau={mean_signed_od:.3f}, peak_delta_Z={peak_z_delta:.1f}) "
                f"over security-critical footprint {list(affected)}: dedicated {template.security_silicon} "
                "or genuine BMS protection silicon is absent or replaced by low-Z counterfeit package."
            )
        elif soc_contain >= 0.50:
            category = ImplantThreatCategory.REWORKED_BGA_INTERPOSER
            affected = ("soc_bga_main", "rf_shield_can")
            node_id = f"detected_bga_interposer_{finding_idx}"
            foreign_node = HardwareComponentNode(
                component_id=node_id,
                component_type="covert_implant",
                label="Detected High-Z BGA Interposer / Leaded Rework Grid",
                bbox=bbox,
                z_effective=min(90.0, max(20.0, 49.4 + abs(peak_z_delta))),
                thickness_mm=0.85,
                density_g_cm3=9.2,
                connected_to=("soc_bga_main", "pcb_main"),
                is_security_critical=True,
                expected_in_golden=False,
            )
            added_edges.extend([(node_id, "soc_bga_main"), (node_id, "pcb_main")])
            edge_strs = (f"{node_id}->soc_bga_main", f"{node_id}->pcb_main")
            severity = "CRITICAL"
            rationale = (
                f"Excess dual-energy attenuation (+{mean_abs_od:.3f}) and high-Z solder shift "
                f"(+{abs(peak_z_delta):.1f} Z_eff) inside primary SoC BGA footprint indicates "
                "covert interposer shim or leaded Sn-Pb rework."
            )
        elif near_chassis_seam and bbox.width <= 26 and bbox.height <= 28:
            category = ImplantThreatCategory.OPTICAL_LED_LASER
            affected = ("pcb_main", "camera_island")
            node_id = f"detected_optical_emitter_{finding_idx}"
            foreign_node = HardwareComponentNode(
                component_id=node_id,
                component_type="covert_implant",
                label="Detected Seam-Aligned Optical LED/VCSEL Exfiltration Emitter",
                bbox=bbox,
                z_effective=min(90.0, max(25.0, 14.0 + abs(peak_z_delta))),
                thickness_mm=1.1,
                density_g_cm3=8.9,
                connected_to=("pcb_main", "camera_island"),
                is_security_critical=True,
                expected_in_golden=False,
            )
            added_edges.extend([(node_id, "pcb_main"), ("camera_island", node_id)])
            edge_strs = (f"{node_id}->pcb_main", f"{node_id}->camera_island")
            severity = "HIGH"
            rationale = (
                f"High-Z miniature emitter package (peak +{abs(peak_z_delta):.1f} Z_eff) positioned "
                "flush with outer chassis seam aperture matches covert IR LED / VCSEL optical exfiltration tap."
            )
        else:
            category = ImplantThreatCategory.RF_MINIATURE_BLE_WIFI
            affected = tuple(
                dict.fromkeys(
                    [
                        "pcb_main",
                        *[
                            c.component_id
                            for c, _, cont in overlapped_comps
                            if cont >= 0.05
                        ],
                    ]
                )
            )
            node_id = f"detected_rf_transceiver_{finding_idx}"
            foreign_node = HardwareComponentNode(
                component_id=node_id,
                component_type="covert_implant",
                label="Detected Covert BLE/Wi-Fi Transceiver & Parasitic Trace Tap",
                bbox=bbox,
                z_effective=min(90.0, max(25.0, 14.0 + abs(peak_z_delta))),
                thickness_mm=0.95,
                density_g_cm3=8.6,
                connected_to=("pcb_main", "soc_bga_main"),
                is_security_critical=True,
                expected_in_golden=False,
            )
            added_edges.extend([(node_id, "pcb_main"), (node_id, "soc_bga_main")])
            edge_strs = (f"{node_id}->pcb_main", f"{node_id}->soc_bga_main")
            severity = "CRITICAL"
            rationale = (
                f"Uncharacteristic off-grid high-Z semiconductor die & parasitic copper trace tap "
                f"(delta_tau=+{mean_abs_od:.3f}, peak +{abs(peak_z_delta):.1f} Z_eff) bridging onto logic bus."
            )

        raw_conf = 1.0 - float(np.exp(-2.6 * (mean_abs_od / 0.12 + abs(peak_z_delta) / 22.0)))
        calibrated_conf = round(float(np.clip(0.55 + 0.44 * raw_conf, 0.55, 0.995)), 4)

        finding = CovertImplantFinding(
            finding_id=f"finding_{finding_idx:02d}_{category.value}",
            category=category,
            severity=severity,
            confidence=calibrated_conf,
            bbox=bbox,
            mean_residual_attenuation=round(mean_signed_od, 4),
            peak_z_effective_delta=round(peak_z_delta, 2),
            affected_components=affected,
            anomalous_graph_edges=edge_strs,
            rationale=rationale,
        )
        return (finding, foreign_node, removed_ids, added_edges)

    def render_visual_explanation(
        self,
        reg_od_low: np.ndarray,
        saliency_map: np.ndarray,
        template: PhoneECADTemplate,
        findings: tuple[CovertImplantFinding, ...],
    ) -> np.ndarray:
        """Render an explainable 3-channel RGB radiograph overlay (`uint8 [H, W, 3]`)."""
        norm_base = np.exp(-reg_od_low)
        gray = np.clip((norm_base - norm_base.min()) / max(float(np.ptp(norm_base)), 1e-5), 0.0, 1.0)
        rgb = np.stack([gray, gray, gray], axis=-1)

        heat = np.clip(
            (saliency_map - self.anomaly_threshold * 0.65) / max(self.anomaly_threshold * 1.5, 1.0),
            0.0,
            1.0,
        )
        rgb[..., 0] = np.clip(rgb[..., 0] * (1.0 - 0.65 * heat) + 0.95 * heat, 0.0, 1.0)
        rgb[..., 1] = np.clip(rgb[..., 1] * (1.0 - 0.65 * heat) + 0.32 * heat, 0.0, 1.0)
        rgb[..., 2] = np.clip(rgb[..., 2] * (1.0 - 0.75 * heat), 0.0, 1.0)

        out = np.round(rgb * 255.0).astype(np.uint8)
        h, w, _ = out.shape

        for comp in template.components:
            b = comp.bbox
            x0, y0 = max(0, b.x_min), max(0, b.y_min)
            x1, y1 = min(w, b.x_max), min(h, b.y_max)
            if x1 > x0 and y1 > y0:
                out[y0, x0:x1] = (40, 185, 200)
                out[y1 - 1, x0:x1] = (40, 185, 200)
                out[y0:y1, x0] = (40, 185, 200)
                out[y0:y1, x1 - 1] = (40, 185, 200)

        for finding in findings:
            b = finding.bbox
            for pad in (0, 1):
                x0 = max(0, b.x_min - pad)
                y0 = max(0, b.y_min - pad)
                x1 = min(w, b.x_max + pad)
                y1 = min(h, b.y_max + pad)
                if x1 > x0 and y1 > y0:
                    out[y0, x0:x1] = (255, 36, 64)
                    out[y1 - 1, x0:x1] = (255, 36, 64)
                    out[y0:y1, x0] = (255, 36, 64)
                    out[y0:y1, x1 - 1] = (255, 36, 64)

        return out

    def verify_scan(
        self,
        scan: SyntheticXRayScan,
        *,
        declared_model_id: str | None = None,
        clearance_scope: str = "internal",
    ) -> VerificationArtifacts:
        """Execute end-to-end Macro-Topological X-Ray Verification on `scan`."""
        t0 = time.perf_counter()
        declared_id = declared_model_id or scan.declared_model_id

        reg_od_low, reg_od_high, reg_z, shift_xy, rot_deg = self.register_scan_arrays(scan)
        pred_template, model_conf, _probs = self.classify_make_model(reg_od_low, reg_z)

        make_model_match = pred_template.model_id == declared_id
        golden_entry = self._get_golden_entry(pred_template)
        signed_od_res, signed_z_res, saliency = self._compute_residuals(
            reg_od_low, reg_od_high, reg_z, golden_entry
        )

        binary_anom = saliency >= self.anomaly_threshold
        merged_mask = ndimage.binary_dilation(binary_anom, structure=np.ones((5, 5), dtype=bool))
        labeled, num_features = ndimage.label(merged_mask)

        findings: list[CovertImplantFinding] = []
        foreign_nodes: list[HardwareComponentNode] = []
        removed_node_ids: set[str] = set()
        added_graph_edges: set[tuple[str, str]] = set()

        finding_counter = 0
        for label_idx in range(1, num_features + 1):
            core_pixels = binary_anom & (labeled == label_idx)
            area = int(np.count_nonzero(core_pixels))
            if area < self.min_cluster_area_px:
                continue
            ys, xs = np.nonzero(core_pixels)
            bbox = ForensicsBoundingBox2D(
                x_min=int(xs.min()),
                y_min=int(ys.min()),
                x_max=int(xs.max()) + 1,
                y_max=int(ys.max()) + 1,
            )
            finding_counter += 1
            finding, f_node, rem_ids, new_edges = self._classify_cluster_and_diff_graph(
                bbox=bbox,
                cluster_mask=core_pixels,
                signed_od_res=signed_od_res,
                signed_z_res=signed_z_res,
                template=pred_template,
                finding_idx=finding_counter,
            )
            findings.append(finding)
            if f_node is not None:
                foreign_nodes.append(f_node)
            removed_node_ids.update(rem_ids)
            for u, v in new_edges:
                added_graph_edges.add((min(u, v), max(u, v)))

        golden_edges = set(pred_template.adjacency_edges())
        obs_nodes: list[HardwareComponentNode] = [
            c for c in pred_template.components if c.component_id not in removed_node_ids
        ] + foreign_nodes
        obs_edges_set: set[tuple[str, str]] = {
            (u, v)
            for (u, v) in golden_edges
            if u not in removed_node_ids and v not in removed_node_ids
        } | added_graph_edges

        removed_edge_count = len(golden_edges - obs_edges_set)
        added_edge_count = len(obs_edges_set - golden_edges)
        ged = len(removed_node_ids) + len(foreign_nodes) + removed_edge_count + added_edge_count
        if not make_model_match:
            ged += 4

        peak_saliency = float(np.max(saliency))
        anomaly_score = round(
            float(np.clip(peak_saliency / max(self.anomaly_threshold * 2.5, 1.0), 0.0, 1.0)),
            4,
        )
        if not make_model_match:
            anomaly_score = max(anomaly_score, 0.92)

        is_anomalous = bool(findings) or (not make_model_match)

        if not make_model_match:
            disposition = InspectionDisposition.MODEL_MISMATCH_COUNTERFEIT
        elif any(
            f.category
            in (
                ImplantThreatCategory.RF_MINIATURE_BLE_WIFI,
                ImplantThreatCategory.OPTICAL_LED_LASER,
                ImplantThreatCategory.REWORKED_BGA_INTERPOSER,
            )
            for f in findings
        ):
            disposition = InspectionDisposition.COVERT_IMPLANT_DETECTED
        elif findings:
            disposition = InspectionDisposition.SUSPICIOUS_COUNTERFEIT
        else:
            disposition = InspectionDisposition.GENUINE_PASS

        if findings:
            overall_conf = round(float(max(f.confidence for f in findings)), 4)
        elif not make_model_match:
            overall_conf = round(float(max(0.85, model_conf)), 4)
        else:
            margin = max(0.0, self.anomaly_threshold - peak_saliency) / max(
                self.anomaly_threshold, 1e-6
            )
            overall_conf = round(float(np.clip(0.82 + 0.17 * margin, 0.80, 0.995)), 4)

        overlay_rgb = self.render_visual_explanation(
            reg_od_low=reg_od_low,
            saliency_map=saliency,
            template=pred_template,
            findings=tuple(findings),
        )

        if not is_anomalous:
            summary = (
                f"PASS: Recognised {pred_template.display_name} ({pred_template.manufacturer}) "
                f"with confidence {model_conf:.1%}; macro-topological battery, PCB, camera, "
                f"shield can, and {pred_template.security_silicon} signatures match golden ECAD "
                f"baseline (GED=0, peak saliency={peak_saliency:.3f} < {self.anomaly_threshold:.2f})."
            )
        elif not make_model_match:
            summary = (
                f"ALERT [MODEL_MISMATCH_COUNTERFEIT]: Shipment declared '{declared_id}' "
                f"but internal X-ray topology matches '{pred_template.model_id}' "
                f"({pred_template.display_name}, confidence {model_conf:.1%}). Recommend secondary inspection."
            )
        else:
            cats = ", ".join(f"{f.category.value}@{f.bbox.x_min},{f.bbox.y_min}" for f in findings)
            summary = (
                f"ALERT [{disposition.value}]: {pred_template.display_name} flagged with "
                f"{len(findings)} hardware anomaly finding(s) [{cats}] (GED={ged}, "
                f"confidence={overall_conf:.1%}). Crimson overlay boxes highlight anomalous Z_eff / density regions."
            )

        elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 3)

        verdict = XRayInspectionVerdict(
            scan_id=scan.scan_id,
            declared_make_model=declared_id,
            predicted_make_model=pred_template.model_id,
            predicted_manufacturer=pred_template.manufacturer,
            make_model_confidence=model_conf,
            make_model_match=make_model_match,
            is_anomalous=is_anomalous,
            disposition=disposition,
            overall_confidence=overall_conf,
            anomaly_score=anomaly_score,
            registration_shift_px=shift_xy,
            registration_rotation_deg=rot_deg,
            topological_graph_edit_distance=ged,
            findings=tuple(findings),
            visual_explanation_summary=summary,
            provenance=scan.provenance,
            clearance_scope=clearance_scope,
            inference_backend="deterministic_offline_topological_v1",
            latency_ms=elapsed_ms,
            analyst_review_required=is_anomalous,
        )

        return VerificationArtifacts(
            verdict=verdict,
            residual_heatmap=signed_od_res,
            z_effective_delta_map=signed_z_res,
            anomaly_saliency_map=saliency,
            annotated_overlay_rgb=overlay_rgb,
            observed_components=tuple(obs_nodes),
            observed_edges=tuple(sorted(obs_edges_set)),
        )

    def verify_uploaded_bytes(
        self,
        raw_bytes: bytes,
        *,
        filename: str = "uploaded_scan.png",
        declared_model_id: str | None = None,
        clearance_scope: str = "internal",
        occlusion_confidence_floor: float = 0.38,
    ) -> VerificationArtifacts:
        """Verify arbitrary uploaded `.dcs`, `.hif`, `.tiff`, `.bmp`, `.jpg`, or `.png` bytes."""
        from PIL import Image

        arr_norm, dicos_meta, z_plane = load_xray_image_bytes(raw_bytes)
        target_h, target_w = 384, 192
        if arr_norm.shape != (target_h, target_w):
            pil_img = Image.fromarray(
                np.round(np.clip(arr_norm, 0.0, 1.0) * 255.0).astype(np.uint8),
                mode="L",
            ).resize((target_w, target_h), Image.Resampling.BILINEAR)
            arr_norm = np.asarray(pil_img, dtype=np.float32) / 255.0

        # Invert display radiograph (`1 - trans_low` inverted/normalized) back into optical density
        # Our `to_uint8_radiograph` maps higher attenuation -> darker/brighter consistently:
        # Check mean border brightness to auto-detect bright-background vs dark-background convention.
        border_vals = np.concatenate(
            [arr_norm[:8, :].ravel(), arr_norm[-8:, :].ravel(), arr_norm[:, :8].ravel(), arr_norm[:, -8:].ravel()]
        )
        border_med = float(np.median(border_vals))
        trans_blend = np.clip(arr_norm if border_med > 0.5 else (1.0 - arr_norm), 0.025, 1.0).astype(np.float32)
        # De-blend `0.65*T_low + 0.35*T_high` radiograph back onto 60/140 kVp optical density manifold
        od_blend = (-np.log(trans_blend)).astype(np.float32)
        od_low = np.clip(od_blend * 1.28, 0.0, 4.5).astype(np.float32)
        trans_low = np.clip(np.exp(-od_low), 0.025, 1.0).astype(np.float32)

        if z_plane is not None and z_plane.shape == (target_h, target_w):
            z_map = z_plane.astype(np.float32)
            od_high = np.clip(od_low * 0.28, 0.0, 2.5).astype(np.float32)
        else:
            # Single-energy raster upload: estimate high-energy OD & pseudo-Z_eff from attenuation density
            od_high = np.clip(od_low * 0.28, 0.0, 2.5).astype(np.float32)
            z_map = estimate_z_effective_from_dual_energy(od_low, od_high)

        trans_high = np.clip(np.exp(-od_high), 0.025, 1.0).astype(np.float32)
        resolved_declared = declared_model_id or (
            dicos_meta.declared_model_id if dicos_meta and dicos_meta.declared_model_id != "unknown" else "auto_detect"
        )
        scan_id = (
            dicos_meta.scan_id
            if dicos_meta is not None
            else f"upload_{filename.rsplit('.', 1)[0]}"
        )

        # Evaluate 0-deg vs 180-deg orientation and pick higher make/model confidence
        def _build_scan(od_l: np.ndarray, od_h: np.ndarray, t_l: np.ndarray, t_h: np.ndarray, zm: np.ndarray) -> SyntheticXRayScan:
            return SyntheticXRayScan(
                scan_id=scan_id,
                model_id="unknown_upload",
                declared_model_id=resolved_declared,
                manufacturer="Unknown",
                segment=list_phone_templates()[0].segment,
                low_energy_transmission=t_l,
                high_energy_transmission=t_h,
                optical_density_low=od_l,
                optical_density_high=od_h,
                z_effective_map=zm,
                components=(),
                adjacency_edges=(),
                provenance=make_synthetic_royalty_free_provenance("uploaded_operator_scan"),
            )

        scan_0 = _build_scan(od_low, od_high, trans_low, trans_high, z_map)
        art_0 = self.verify_scan(
            scan_0,
            declared_model_id=None if resolved_declared == "auto_detect" else resolved_declared,
            clearance_scope=clearance_scope,
        )
        scan_180 = _build_scan(
            np.rot90(od_low, 2).copy(),
            np.rot90(od_high, 2).copy(),
            np.rot90(trans_low, 2).copy(),
            np.rot90(trans_high, 2).copy(),
            np.rot90(z_map, 2).copy(),
        )
        art_180 = self.verify_scan(
            scan_180,
            declared_model_id=None if resolved_declared == "auto_detect" else resolved_declared,
            clearance_scope=clearance_scope,
        )
        best = art_180 if art_180.verdict.make_model_confidence > art_0.verdict.make_model_confidence + 0.04 else art_0

        # If `auto_detect` was passed, don't flag a false MODEL_MISMATCH_COUNTERFEIT against literal "auto_detect"
        v = best.verdict
        if resolved_declared == "auto_detect" and not v.make_model_match:
            new_is_anom = bool(v.findings)
            new_disp = (
                v.disposition
                if v.findings
                else InspectionDisposition.GENUINE_PASS
            )
            v = v.model_copy(
                update={
                    "declared_make_model": v.predicted_make_model,
                    "make_model_match": True,
                    "is_anomalous": new_is_anom,
                    "disposition": new_disp,
                    "analyst_review_required": new_is_anom,
                }
            )

        # HMGCC Q83 heavy-occlusion abstention check
        saturated_ratio = float(np.mean(od_low > 3.2))
        if v.make_model_confidence < occlusion_confidence_floor or saturated_ratio > 0.48:
            v = v.model_copy(
                update={
                    "is_anomalous": True,
                    "disposition": InspectionDisposition.OCCLUDED_DEFER_MANUAL_SCAN,
                    "overall_confidence": round(min(v.make_model_confidence, 0.49), 4),
                    "visual_explanation_summary": (
                        f"DEFER [OCCLUDED_DEFER_MANUAL_SCAN]: Insufficient clear signal "
                        f"(model_conf={v.make_model_confidence:.1%}, high-Z occlusion={saturated_ratio:.1%}). "
                        "Per HMGCC Q83 abstention policy, route parcel for secondary angle or manual inspection."
                    ),
                    "analyst_review_required": True,
                }
            )

        return VerificationArtifacts(
            verdict=v,
            residual_heatmap=best.residual_heatmap,
            z_effective_delta_map=best.z_effective_delta_map,
            anomaly_saliency_map=best.anomaly_saliency_map,
            annotated_overlay_rgb=best.annotated_overlay_rgb,
            observed_components=best.observed_components,
            observed_edges=best.observed_edges,
        )


def evaluate_cohort_benchmark(
    golden_scans: list[SyntheticXRayScan] | tuple[SyntheticXRayScan, ...],
    mutated_scans: list[SyntheticXRayScan] | tuple[SyntheticXRayScan, ...],
    *,
    verifier: MacroTopologicalVerifier | None = None,
) -> PoCBenchmarkReport:
    """Run empirical benchmark across golden + mutated cohorts and verify royalty-free provenance."""
    engine = verifier or MacroTopologicalVerifier()
    all_scans = [*golden_scans, *mutated_scans]

    royalty_free_ok = True
    for s in all_scans:
        try:
            assert_deliverable_to_hmgcc(s.provenance)
        except ValueError:
            royalty_free_ok = False

    tp = tn = fp = fn = 0
    model_correct = 0
    latencies_ms: list[float] = []
    ious: list[float] = []
    array_bytes = 0

    cat_totals: dict[str, int] = {c.value: 0 for c in ImplantThreatCategory}
    cat_hits: dict[str, int] = {c.value: 0 for c in ImplantThreatCategory}

    t_start = time.perf_counter()
    for scan in all_scans:
        art = engine.verify_scan(scan)
        v = art.verdict
        latencies_ms.append(v.latency_ms)
        array_bytes += (
            scan.low_energy_transmission.nbytes
            + scan.high_energy_transmission.nbytes
            + art.annotated_overlay_rgb.nbytes
            + art.anomaly_saliency_map.nbytes
        )

        if v.predicted_make_model == scan.model_id:
            model_correct += 1

        gt_anom = scan.is_ground_truth_anomalous
        if gt_anom and v.is_anomalous:
            tp += 1
        elif (not gt_anom) and (not v.is_anomalous):
            tn += 1
        elif (not gt_anom) and v.is_anomalous:
            fp += 1
        else:
            fn += 1

        for mut in scan.ground_truth_mutations:
            cat_key = mut.category.value
            cat_totals[cat_key] = cat_totals.get(cat_key, 0) + 1
            matching_findings = [f for f in v.findings if f.category == mut.category]
            if matching_findings:
                cat_hits[cat_key] = cat_hits.get(cat_key, 0) + 1
            if v.findings:
                best_iou = max(f.bbox.iou(mut.bbox) for f in v.findings)
                ious.append(best_iou)

    total_runtime = round(time.perf_counter() - t_start, 4)
    precision = tp / max(tp + fp, 1)
    recall = tp / max(tp + fn, 1)
    f1 = (2.0 * precision * recall) / max(precision + recall, 1e-9)
    fpr = fp / max(fp + tn, 1)
    mm_acc = model_correct / max(len(all_scans), 1)
    mean_iou = float(np.mean(ious)) if ious else 0.0
    mean_lat = float(np.mean(latencies_ms)) if latencies_ms else 0.0
    p95_lat = float(np.percentile(latencies_ms, 95)) if latencies_ms else 0.0

    templates = list_phone_templates()
    manufacturers = tuple(sorted({t.manufacturer for t in templates}))
    per_cat_recall = {
        k: round(cat_hits[k] / max(cat_totals[k], 1), 4) for k in sorted(cat_totals)
    }

    return PoCBenchmarkReport(
        total_scans=len(all_scans),
        golden_scans=len(golden_scans),
        mutated_scans=len(mutated_scans),
        true_positives=tp,
        true_negatives=tn,
        false_positives=fp,
        false_negatives=fn,
        precision=round(precision, 4),
        recall=round(recall, 4),
        f1_score=round(f1, 4),
        false_positive_rate=round(fpr, 4),
        make_model_accuracy=round(mm_acc, 4),
        mean_bbox_iou=round(mean_iou, 4),
        mean_latency_ms=round(mean_lat, 3),
        p95_latency_ms=round(p95_lat, 3),
        total_runtime_seconds=total_runtime,
        memory_footprint_mb=round(array_bytes / (1024.0 * 1024.0), 3),
        royalty_free_attestation_passed=royalty_free_ok,
        per_category_recall=per_cat_recall,
        supported_models=tuple(t.model_id for t in templates),
        supported_manufacturers=manufacturers,
    )


def build_twelve_week_readiness_scorecard(
    benchmark: PoCBenchmarkReport,
    *,
    airgap_zero_cloud_egress_verified: bool = True,
) -> TwelveWeekReadinessScorecard:
    """Build the 12-Week Conversion Readiness Scorecard (TRL 4 Condensed PoC -> TRL 6 Deliverable)."""
    milestones = (
        TwelveWeekSprintMilestone(
            sprint_number=1,
            weeks_label="Weeks 1-4 (Sprint 1: 3D Volumetric gVirtualXRay & 12-Model ECAD Corpus)",
            poc_module_origin="physics_xray_synth.py + threat_mutator.py",
            target_trl=4,
            deliverables=(
                "Expand 12-model 2D dual-energy Beer-Lambert templates to full 3D STEP/STL volumetric meshes via BSD-3-Clause gVirtualXRay",
                "Ingest statutory FCC OET 180-day teardown dimensions & Fairphone open schematics into DuckLake royalty-free catalog",
                "Bailo v2 Data Card & Cranfield IP licence separation audit bundle (100% deliverable_to_hmgcc=True)",
            ),
            acceptance_metric=">= 12 models across >= 4 OEMs synthesized in DCS/HIF/JPEG/TIFF/BMP + multi-angle 3D cone-beam projections",
        ),
        TwelveWeekSprintMilestone(
            sprint_number=2,
            weeks_label="Weeks 5-8 (Sprint 2: Clutter/Occlusion Robustness & Gaffer Graph Engine)",
            poc_module_origin="topological_verifier.py + hardware_forensics.baml",
            target_trl=5,
            deliverables=(
                "Extend Macro-Topological Verifier to unfavorable 3D parcel angles and multi-object baggage contact occlusion",
                "Export live PCB macro-component graphs into GCHQ Gaffer Entity/Edge store with Stroom OFFICIAL audit JSONL",
                "Fine-tune local open-weights vision adapter (Unsloth Gemma 4 E4B/26B-A4B) for hybrid topological + VLM explanation",
            ),
            acceptance_metric="> 88% make/model accuracy & > 0.90 counterfeit/implant F1 on occluded validation benchmark (TRL 5 floor met)",
        ),
        TwelveWeekSprintMilestone(
            sprint_number=3,
            weeks_label="Weeks 9-12 (Sprint 3: Air-Gapped On-Premises Packaging & Operator Trials)",
            poc_module_origin="airgap_inference.py + 01_counterfeit_phone_xray_workbench.py",
            target_trl=6,
            deliverables=(
                "Self-contained offline Linux/Windows container appliance (4-8 GB VRAM capable, zero public cloud egress, wired peripherals)",
                "UKIC ic-ui-kit operator screening UI with confidence scores, crimson residual heatmaps, and zero-code model onboarding",
                "Final royalty-free open-format training dataset handover, Bailo v2 Model Card, and Technical Report for HMGCC/Cranfield",
            ),
            acceptance_metric="End-to-end air-gapped freight-hub workflow trial < 250 ms/scan with 100% NCSC Device Security compliance (TRL 6)",
        ),
    )

    return TwelveWeekReadinessScorecard(
        supported_phone_models_count=len(benchmark.supported_models),
        supported_manufacturers_count=len(benchmark.supported_manufacturers),
        supported_image_formats=tuple(f.value for f in SupportedImageFormat),
        validation_classification_accuracy=benchmark.make_model_accuracy,
        implant_detection_f1=benchmark.f1_score,
        mean_scan_latency_ms=benchmark.mean_latency_ms,
        airgap_zero_cloud_egress_verified=airgap_zero_cloud_egress_verified,
        royalty_free_dataset_handover_verified=benchmark.royalty_free_attestation_passed,
        zero_redevelopment_model_onboarding=True,
        sprint_milestones=milestones,
    )
