import React from "react";
import { IcCodePanel, IcSectionCard, IcStatusPill } from "@hmgcc/ic-ui-theme";

const SAMPLE_GAFFER_ELEMENTS = [
  {
    class: "uk.gov.gchq.gaffer.data.element.Entity",
    group: "DeviceScan",
    vertex: "device:apple_iphone_16_pro_scan_01",
    properties: { make: "Apple", model: "iPhone 16 Pro", classification: "OFFICIAL" },
  },
  {
    class: "uk.gov.gchq.gaffer.data.element.Entity",
    group: "CovertImplantAnomaly",
    vertex: "implant:apple_iphone_16_pro:rf_ble_qfn",
    properties: { implantClass: "rf_miniature_ble_wifi_implant", confidence: 0.99, zDelta: 46.0 },
  },
  {
    class: "uk.gov.gchq.gaffer.data.element.Edge",
    group: "ParasiticImplantTap",
    source: "implant:apple_iphone_16_pro:rf_ble_qfn",
    destination: "comp:apple_iphone_16_pro:pcb_main",
    directed: true,
    properties: { requiresPhysicalInspection: true },
  },
];

export function GafferTopologyView(): React.ReactElement {
  return (
    <IcSectionCard
      title="GCHQ Gaffer v2.3.2 PCB Component & Supply-Chain Property Graph Inspector"
      subtitle="Exports observed X-ray macro-components, sanctions-cleared ECAD provenance lots, and covert implant parasitic edges as canonical Gaffer REST v2 AddElements payloads."
    >
      <div style={{ display: "flex", gap: "0.5rem", marginBottom: "0.85rem", flexWrap: "wrap" }}>
        <IcStatusPill variant="info">Entities: 14</IcStatusPill>
        <IcStatusPill variant="info">Edges: 26</IcStatusPill>
        <IcStatusPill variant="anomalous">Anomalous Implant Edges: 1 (GED = 3)</IcStatusPill>
      </div>
      <IcCodePanel content={JSON.stringify(SAMPLE_GAFFER_ELEMENTS, null, 2)} />
    </IcSectionCard>
  );
}
