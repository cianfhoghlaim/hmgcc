import React, { useState } from "react";
import { IcCodePanel, IcSectionCard, IcStatusPill } from "@hmgcc/ic-ui-theme";

const SAMPLE_TURNS = [
  {
    turnId: "T-001",
    channel: "CH-01 (Blue Commander)",
    speakerRole: "BLUE_FORCE_CDR",
    confidence: 0.96,
    normalizedText:
      "Confirm UAV ISR feed over Grid [REDACTED-GRID] and request Joint Fires (JFS) deconfliction with White Cell.",
    piiRedacted: true,
  },
  {
    turnId: "T-002",
    channel: "CH-07 (Logistics / CSS)",
    speakerRole: "BLUE_CSS_LEAD",
    confidence: 0.94,
    normalizedText:
      "Operator [REDACTED-PERSON] confirmed wired comms link up; tactical BMS cells verified at Forward Arming and Refuelling Point (FARP).",
    piiRedacted: true,
  },
  {
    turnId: "T-003",
    channel: "CH-18 (White Cell Adjudicator)",
    speakerRole: "WHITE_CELL_EXCON",
    confidence: 0.97,
    normalizedText:
      "Exercise Control (EXCON) logging serial 14B to OpenDocument (.odt) After-Action Review bundle.",
    piiRedacted: false,
  },
];

export function WargamingAudioView(): React.ReactElement {
  const [query, setQuery] = useState<string>("FARP");
  const filtered = SAMPLE_TURNS.filter((t) =>
    t.normalizedText.toLowerCase().includes(query.toLowerCase()),
  );

  return (
    <IcSectionCard
      title="Challenge a176bba9 — Wired-Only Defence Wargaming 18-Speaker Audio & .ODT Engine"
      subtitle="100% offline wired microphone-array diarization (>= 18 simultaneous channels / 60-player roster), MoD acronym expansion, deterministic PII redaction, and OpenDocument (.odt) export."
    >
      <div style={{ display: "flex", gap: "0.5rem", marginBottom: "0.85rem", flexWrap: "wrap" }}>
        <IcStatusPill variant="success">Wired-Only Bus: Verified (0 Bluetooth/Wi-Fi)</IcStatusPill>
        <IcStatusPill variant="info">Active Channels: 18 / 60 Roster</IcStatusPill>
        <IcStatusPill variant="success">
          Export Format: OASIS OpenDocument (.odt ZIP/XML)
        </IcStatusPill>
      </div>

      <label
        style={{ display: "block", fontSize: "0.82rem", fontWeight: 600, marginBottom: "0.75rem" }}
      >
        Natural-Language AAR Transcript Filter:{" "}
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          style={{ padding: "0.35rem 0.6rem", borderRadius: "3px", marginLeft: "0.4rem" }}
        />
      </label>

      <IcCodePanel content={JSON.stringify(filtered, null, 2)} />
    </IcSectionCard>
  );
}
