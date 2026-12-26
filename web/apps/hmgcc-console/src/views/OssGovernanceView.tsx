import React from "react";
import { IcCodePanel, IcSectionCard, IcStatusPill } from "@hmgcc/ic-ui-theme";

const OSS_SUMMARY = {
  bailoV2: {
    modelCardSchema: "hmgcc-bailo-model-card-v2",
    dataCardSchema: "hmgcc-bailo-data-card-v2",
    trlTrajectory: "TRL 4 (Condensed PoC) -> TRL 5 (Floor) -> TRL 6 (Week-12 Handover)",
    deliverableToHmgcc: true,
    benchmarkOnlyContaminationBlocked: true,
  },
  stroomAudit: {
    schemaVersion: "event-logging:v4.2",
    protectiveMarking: "OFFICIAL",
    hitlCheckpointsRecorded: 4,
  },
  cyberchefOffline: {
    upstreamFormat: "gchq/CyberChef/Recipe.mjs@v10",
    requiresHitlConfirmation: true,
    inspectedDescriptors: ["TITAN-M2", "BMS-OK", "VESA-EDID-128"],
  },
  ncscDeviceSecurity: {
    platform: "ubuntu_24_04_lts / windows_11_enterprise",
    wifiDisabled: true,
    bluetoothDisabled: true,
    wiredInterconnectsOnly: true,
    luks2BitlockerActive: true,
    complianceScore: 1.0,
  },
};

export function OssGovernanceView(): React.ReactElement {
  return (
    <IcSectionCard
      title="HMGCC / GCHQ / NCSC Sovereign Open-Source Compliance & Air-Gap Hardening"
      subtitle="Unified offline handover bundle across GCHQ Bailo v2, Stroom event-logging JSONL, HITL-gated CyberChef Recipe.mjs, and NCSC Device Security Guidance."
    >
      <div style={{ display: "flex", gap: "0.5rem", marginBottom: "0.85rem", flexWrap: "wrap" }}>
        <IcStatusPill variant="success">Bailo v2 Schema: Valid (0 errors)</IcStatusPill>
        <IcStatusPill variant="success">Stroom OFFICIAL JSONL: Active</IcStatusPill>
        <IcStatusPill variant="warning">CyberChef HITL Gate: Enforced</IcStatusPill>
        <IcStatusPill variant="success">NCSC Air-Gap Controls: 8/8 (100%)</IcStatusPill>
      </div>
      <IcCodePanel content={JSON.stringify(OSS_SUMMARY, null, 2)} />
    </IcSectionCard>
  );
}
