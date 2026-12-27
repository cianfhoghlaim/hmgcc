import React, { useState } from "react";
import {
  IC_ARCHITECTURAL_PALETTE,
  IC_TYPOGRAPHY_TOKENS,
  IC_UI_KIT_CSS_VARIABLES,
  IcStatusPill,
  OfficialClassificationBanner,
} from "@hmgcc/ic-ui-theme";
import { ArchitectureAtlasView } from "./views/ArchitectureAtlasView";
import { FiveFuturePlansView } from "./views/FiveFuturePlansView";
import { GafferTopologyView } from "./views/GafferTopologyView";
import { OssGovernanceView } from "./views/OssGovernanceView";
import { WargamingAudioView } from "./views/WargamingAudioView";
import { XRayForensicsView } from "./views/XRayForensicsView";

type ConsoleTab = "xray" | "gaffer" | "oss" | "wargaming" | "future_plans" | "architecture";

const NAV_ITEMS: ReadonlyArray<{ id: ConsoleTab; label: string }> = [
  { id: "xray", label: "1. X-Ray Forensics (Jan 14 PoC)" },
  { id: "gaffer", label: "2. Gaffer PCB Topology" },
  { id: "oss", label: "3. Bailo, Stroom & Air-Gap" },
  { id: "wargaming", label: "4. Wargaming 18-Speaker Audio" },
  { id: "future_plans", label: "5. Five Future Best Plans" },
  { id: "architecture", label: "6. Architecture & Schematics" },
];

export function App(): React.ReactElement {
  const [activeTab, setActiveTab] = useState<ConsoleTab>("xray");

  return (
    <div
      style={{
        minHeight: "100vh",
        display: "flex",
        flexDirection: "column",
        fontFamily: IC_TYPOGRAPHY_TOKENS.bodyFamily,
        backgroundColor: IC_ARCHITECTURAL_PALETTE.arch40,
      }}
    >
      <style>{IC_UI_KIT_CSS_VARIABLES}</style>
      <OfficialClassificationBanner
        classification="official"
        additionalSelectors="HMGCC CO-CREATION SOVEREIGN ENCLAVE CONSOLE"
      />

      <header
        style={{
          backgroundColor: IC_ARCHITECTURAL_PALETTE.darkBlue700,
          color: "#ffffff",
          padding: "1.1rem 1.5rem",
          borderBottom: "4px solid #2b71c7",
        }}
      >
        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
            flexWrap: "wrap",
            gap: "0.75rem",
          }}
        >
          <div>
            <h1
              style={{
                fontFamily: IC_TYPOGRAPHY_TOKENS.headingFamily,
                fontSize: "1.45rem",
                fontWeight: 800,
                margin: 0,
              }}
            >
              HMGCC Co-Creation Sovereign Hardware &amp; Multi-Modal Assurance Console
            </h1>
            <p style={{ margin: "0.25rem 0 0 0", fontSize: "0.85rem", color: "#cdd5e3" }}>
              Air-Gapped Zone-B Enclave &bull; Zero Public Cloud Egress &bull; Local Unsloth Gemma 4
              (:8888) &bull; UKIC ic-ui-kit
            </p>
          </div>
          <div style={{ display: "flex", gap: "0.5rem", flexWrap: "wrap" }}>
            <IcStatusPill variant="success">ClearanceScope: INTERNAL</IcStatusPill>
            <IcStatusPill variant="info">deliverable_to_hmgcc=True</IcStatusPill>
          </div>
        </div>

        <nav
          aria-label="Primary analyst views"
          style={{
            display: "flex",
            gap: "0.45rem",
            marginTop: "0.95rem",
            flexWrap: "wrap",
          }}
        >
          {NAV_ITEMS.map((item) => {
            const isSelected = activeTab === item.id;
            return (
              <button
                key={item.id}
                type="button"
                aria-current={isSelected ? "page" : undefined}
                onClick={() => setActiveTab(item.id)}
                style={{
                  backgroundColor: isSelected ? "#2b71c7" : IC_ARCHITECTURAL_PALETTE.darkBlue500,
                  color: "#ffffff",
                  border: isSelected ? "1px solid #ffffff" : "1px solid #445a8b",
                  borderRadius: "3px",
                  padding: "0.45rem 0.85rem",
                  fontFamily: IC_TYPOGRAPHY_TOKENS.bodyFamily,
                  fontSize: "0.82rem",
                  fontWeight: 600,
                  cursor: "pointer",
                }}
              >
                {item.label}
              </button>
            );
          })}
        </nav>
      </header>

      <main
        style={{
          flex: 1,
          padding: "1.25rem 1.5rem",
          maxWidth: "1440px",
          width: "100%",
          boxSizing: "border-box",
          margin: "0 auto",
        }}
      >
        {activeTab === "xray" ? <XRayForensicsView /> : null}
        {activeTab === "gaffer" ? <GafferTopologyView /> : null}
        {activeTab === "oss" ? <OssGovernanceView /> : null}
        {activeTab === "wargaming" ? <WargamingAudioView /> : null}
        {activeTab === "future_plans" ? <FiveFuturePlansView /> : null}
        {activeTab === "architecture" ? <ArchitectureAtlasView /> : null}
      </main>

      <OfficialClassificationBanner
        classification="official"
        additionalSelectors="ZERO PUBLIC CLOUD EGRESS — ROYALTY-FREE AUTHORITY DATASET LICENCE"
      />
    </div>
  );
}
