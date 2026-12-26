import React from "react";
import { IcSectionCard, IcStatusPill } from "@hmgcc/ic-ui-theme";

const PLANS = [
  {
    code: "PLAN-01",
    title:
      "Counterfeit Phone Finder Phase 1 (12w) -> Phase 2 TRL 7/8 Border Force & Mail Freight Pilot",
    trl: "TRL 4 -> TRL 6 -> TRL 7/8",
    reuse: "92% Platform Reuse",
    detail:
      "GPU-accelerated gVirtualXRay 3D CBCT + NEMA DICOS (.dcs) dual-energy Z_eff decomposition, 50+ OEM/ODM FCC KDB 726920 automated ingestion, and live Cranfield/HMGCC freight conveyor trials.",
  },
  {
    code: "PLAN-02",
    title: "Multi-Modal Hardware Supply-Chain, Cable/Interposer & CNI Electronics Assurance Lab",
    trl: "TRL 4 -> TRL 6/7",
    reuse: "88% Platform Reuse",
    detail:
      "Macro-topological X-ray + GCHQ Gaffer multi-hop supply-chain graphs + HITL CyberChef USB/EDID/JTAG TLV correlation for O.MG cables, routers, tactical batteries, and UAV PCBs.",
  },
  {
    code: "PLAN-03",
    title: "Sovereign Wired-Only Defence Wargaming Multi-Speaker Audio & After-Action Intelligence",
    trl: "TRL 4 -> TRL 6",
    reuse: "84% Platform Reuse",
    detail:
      "18-simultaneous-speaker / 60-player 12-hour wired array capture, quantized offline diarization, MoD acronym ontology, PII redaction, and live OpenDocument (.odt) AAR generation.",
  },
  {
    code: "PLAN-04",
    title: "Zero-Egress 4-8 GB VRAM Smart Personal & Intelligence Analyst Workstation",
    trl: "TRL 5 -> TRL 7",
    reuse: "95% Platform Reuse",
    detail:
      "Ubuntu/Win11 self-contained installer, Unsloth Dynamic 2.0 Gemma 4 E4B (:8888), CocoIndex 1.4 live schematic indexing into DuckLake + LanceDB RRF, and calibrated abstention.",
  },
  {
    code: "PLAN-05",
    title:
      "Commercial Dual-Use Spin-Out & Turnkey Sovereign Enclave Appliance ('HMGCC-Ready Sovereign Box')",
    trl: "TRL 5 -> TRL 8",
    reuse: "97% Platform Reuse",
    detail:
      "Turnkey 18-stack GOLD_STANDARD sovereign appliance (Pangolin EE, Komodo v2, Locket tmpfs, Bailo, Gaffer, Stroom, CyberChef, Dagster) for UK Border Force, CNI, and regulated NDT QA.",
  },
] as const;

export function FiveFuturePlansView(): React.ReactElement {
  return (
    <div style={{ display: "grid", gap: "0.9rem" }}>
      {PLANS.map((plan) => (
        <IcSectionCard key={plan.code} title={`${plan.code}: ${plan.title}`}>
          <div
            style={{ display: "flex", gap: "0.5rem", marginBottom: "0.55rem", flexWrap: "wrap" }}
          >
            <IcStatusPill variant="info">{plan.trl}</IcStatusPill>
            <IcStatusPill variant="success">{plan.reuse}</IcStatusPill>
          </div>
          <p style={{ margin: 0, fontSize: "0.88rem", lineHeight: 1.5 }}>{plan.detail}</p>
        </IcSectionCard>
      ))}
    </div>
  );
}
