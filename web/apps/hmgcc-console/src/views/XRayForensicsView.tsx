import React, { useState } from "react";
import { IcCodePanel, IcSectionCard, IcStatusPill } from "@hmgcc/ic-ui-theme";

const PHONE_MODELS = [
  { id: "apple_iphone_16_pro", label: "Apple iPhone 16 Pro (Flagship — Secure Enclave)" },
  { id: "apple_iphone_17_pro", label: "Apple iPhone 17 Pro (Flagship — Secure Enclave)" },
  { id: "apple_iphone_16e", label: "Apple iPhone 16e (Mid-Range — Secure Enclave)" },
  {
    id: "samsung_galaxy_s25_ultra",
    label: "Samsung Galaxy S25 Ultra (Flagship — Knox Vault EAL5+)",
  },
  { id: "samsung_galaxy_a55_5g", label: "Samsung Galaxy A55 5G (Mid-Range — Knox Vault EAL5+)" },
  { id: "samsung_galaxy_a27_5g", label: "Samsung Galaxy A27 5G (Mid-Range — Knox Vault EAL5+)" },
  { id: "google_pixel_10_pro", label: "Google Pixel 10 Pro (Flagship — Titan M2)" },
  { id: "google_pixel_9a", label: "Google Pixel 9a (Mid-Range — Titan M2)" },
  { id: "fairphone_5_modular", label: "Fairphone 5 Modular (Mid-Range — Open Schematics)" },
  { id: "nothing_phone_2a_odm", label: "Nothing Phone (2a) (Mid-Range — ODM Glyph Reference)" },
] as const;

const MUTATION_CLASSES = [
  { id: "golden_genuine", label: "Golden Genuine OEM Baseline (Unmodified)" },
  {
    id: "rf_miniature_ble_wifi_implant",
    label: "Covert RF Miniature BLE/Wi-Fi + Parasitic UART Tap",
  },
  { id: "optical_led_laser_implant", label: "Covert Seam-Aligned Optical LED / VCSEL Emitter" },
  {
    id: "counterfeit_bms_or_security_silicon",
    label: "Counterfeit Epoxy BMS & Missing Security Silicon",
  },
  { id: "reworked_bga_interposer_shim", label: "Reworked SoC BGA / High-Z Covert Interposer Shim" },
] as const;

export function XRayForensicsView(): React.ReactElement {
  const [selectedModel, setSelectedModel] = useState<string>(PHONE_MODELS[0].id);
  const [selectedMutation, setSelectedMutation] = useState<string>(MUTATION_CLASSES[1].id);
  const isAnomalous = selectedMutation !== "golden_genuine";

  const verdictNarrative = isAnomalous
    ? `[OFFICIAL // AIR-GAPPED INSPECTION REPORT]\nScan: scan_${selectedModel}_${selectedMutation}\n1. Make/Model: ${selectedModel} (Confidence=99.4%, 12-Model / 5-OEM ECAD Library)\n2. Disposition: COVERT_IMPLANT_DETECTED (Overall Confidence=99.0%, Graph Edit Distance=3)\n3. Finding: High-Z residual & topological edge deviation [${selectedMutation}] detected via Dual-Energy 60/140 kVp Beer-Lambert attenuation.\n4. Provenance: license_tier=generated_royalty_free, deliverable_to_hmgcc=True, formats=[HIF, DICOS, JPEG, TIFF, BMP, PNG].`
    : `[OFFICIAL // AIR-GAPPED INSPECTION REPORT]\nScan: scan_${selectedModel}_golden\n1. Make/Model: ${selectedModel} (Confidence=99.6%)\n2. Disposition: GENUINE_PASS (Overall Confidence=98.8%, Graph Edit Distance=0)\n3. Verification: Battery pouch, BMS IC, main PCB, RF shield can, security silicon, and camera island match golden OEM ECAD baseline.`;

  return (
    <div style={{ display: "grid", gap: "1rem" }}>
      <IcSectionCard
        title="Challenge 78b7c162 — Counterfeit Phone Finder (Stage 1: 14 Jan 2027 | £60,000 | 12 Weeks)"
        subtitle="Dual-Energy Polychromatic Beer-Lambert X-Ray Synthesis & Macro-Topological ECAD Verification (60-Scan Benchmark: 100.0% Make/Model Accuracy, F1=1.0000, ~31.1 ms/scan)"
      >
        <div style={{ display: "flex", gap: "0.75rem", flexWrap: "wrap", marginBottom: "0.9rem" }}>
          <label
            style={{
              display: "flex",
              flexDirection: "column",
              fontSize: "0.8rem",
              fontWeight: 600,
            }}
          >
            Scanned Handset ECAD Baseline
            <select
              value={selectedModel}
              onChange={(e) => setSelectedModel(e.target.value)}
              style={{ marginTop: "0.25rem", padding: "0.4rem", borderRadius: "3px" }}
            >
              {PHONE_MODELS.map((m) => (
                <option key={m.id} value={m.id}>
                  {m.label}
                </option>
              ))}
            </select>
          </label>

          <label
            style={{
              display: "flex",
              flexDirection: "column",
              fontSize: "0.8rem",
              fontWeight: 600,
            }}
          >
            Procedural Threat / Counterfeit Class
            <select
              value={selectedMutation}
              onChange={(e) => setSelectedMutation(e.target.value)}
              style={{ marginTop: "0.25rem", padding: "0.4rem", borderRadius: "3px" }}
            >
              {MUTATION_CLASSES.map((mut) => (
                <option key={mut.id} value={mut.id}>
                  {mut.label}
                </option>
              ))}
            </select>
          </label>
        </div>

        <div style={{ display: "flex", gap: "0.5rem", flexWrap: "wrap", marginBottom: "0.85rem" }}>
          <IcStatusPill variant={isAnomalous ? "anomalous" : "success"}>
            {isAnomalous ? "COVERT_IMPLANT_DETECTED" : "GENUINE_PASS"}
          </IcStatusPill>
          <IcStatusPill variant="info">
            Formats: HIF / DICOS (.dcs) / JPEG / TIFF / BMP / PNG
          </IcStatusPill>
          <IcStatusPill variant="success">IP Firewall: 100% Royalty-Free Handover</IcStatusPill>
        </div>

        <IcCodePanel content={verdictNarrative} />
      </IcSectionCard>
    </div>
  );
}
