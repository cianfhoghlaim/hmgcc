import React, { useEffect, useState } from "react";
import { IcSectionCard, IcStatusPill } from "@hmgcc/ic-ui-theme";
import snapshotData from "../../../../../docs/architecture/assets/repo_topology_snapshot.json";

type StackFilter = "all" | "airgap" | "hmgcc_oss" | "control_substrate";

interface RepoSnapshot {
  counts: {
    bonneagar_stacks: number;
    airgap_stacks: number;
    hmgcc_oss_stacks: number;
    workspace_packages: number;
    baml_files: number;
    baml_classes: number;
    baml_functions: number;
    osint_allowlist_entries: number;
    dagster_assets: number;
    dagster_checks: number;
    builtin_phone_models: number;
    builtin_manufacturers: number;
  };
  stacks: Array<{
    name: string;
    group: string;
    gold_standard_files: number;
    has_airgap: boolean;
    has_oci: boolean;
  }>;
  packages: Array<{ name: string; python_files: number; has_tests: boolean }>;
  baml_files: Array<{ file: string; classes: number; functions: number }>;
  adr_choices: Array<{ id: string; title: string; chosen: string; rejected: string; why: string }>;
}

const SNAPSHOT = snapshotData as RepoSnapshot;

export function ArchitectureAtlasView(): React.ReactElement {
  const [filter, setFilter] = useState<StackFilter>("all");
  const [liveConnected, setLiveConnected] = useState<boolean>(false);
  const [liveModelCount, setLiveModelCount] = useState<number>(
    SNAPSHOT.counts.builtin_phone_models,
  );

  useEffect(() => {
    let active = true;
    async function checkLive() {
      try {
        const resp = await fetch("http://127.0.0.1:8788/api/inspection/models");
        if (active && resp.ok) {
          const data = (await resp.json()) as { count?: number };
          if (typeof data.count === "number") {
            setLiveConnected(true);
            setLiveModelCount(data.count);
          }
        }
      } catch {
        // Offline snapshot remains active.
      }
    }
    void checkLive();
    return () => {
      active = false;
    };
  }, []);

  const filteredStacks = SNAPSHOT.stacks.filter((s) => {
    if (filter === "airgap") return s.has_airgap;
    if (filter === "hmgcc_oss") return s.group === "hmgcc_oss";
    if (filter === "control_substrate") return s.group === "control_substrate";
    return true;
  });

  const c = SNAPSHOT.counts;

  return (
    <div style={{ display: "grid", gap: "1rem" }}>
      <IcSectionCard
        title="Repository Architecture, Schematics & Design-Choice Atlas"
        subtitle="Ground-truth topology introspected directly from /Users/cianmacandeisigh/dev/hmgcc (docs/architecture/00-INDEX.md + assets/01..06.svg)"
      >
        <div style={{ display: "flex", gap: "0.5rem", flexWrap: "wrap", marginBottom: "0.85rem" }}>
          <IcStatusPill variant={liveConnected ? "success" : "info"}>
            {liveConnected
              ? `Live Worker Connected (${liveModelCount} models)`
              : "Offline Snapshot Mode"}
          </IcStatusPill>
          <IcStatusPill variant="info">{c.bonneagar_stacks} GOLD_STANDARD Stacks</IcStatusPill>
          <IcStatusPill variant="success">{c.airgap_stacks} Air-Gap Overlays</IcStatusPill>
          <IcStatusPill variant="info">
            {c.dagster_assets} Dagster Assets / {c.dagster_checks} Checks
          </IcStatusPill>
          <IcStatusPill variant="info">
            {c.baml_files} BAML ({c.baml_classes}c / {c.baml_functions}f)
          </IcStatusPill>
          <IcStatusPill variant="info">
            {c.osint_allowlist_entries} OSINT Allowlist URLs
          </IcStatusPill>
        </div>

        <div
          style={{
            display: "grid",
            gridTemplateColumns: "repeat(auto-fit, minmax(220px, 1fr))",
            gap: "0.65rem",
          }}
        >
          {[
            {
              num: "01",
              title: "Layered Repo & stedding/ Boundary",
              desc: "UX -> Loopback APIs -> ML/Physics -> 5-Stage Data -> 18 Stacks + gitignored vault.",
            },
            {
              num: "02",
              title: "X-Ray Physics to 4-Panel Verdict",
              desc: "6 formats (.dcs/.hif/.tiff/.bmp/.jpg/.png) -> Beer-Lambert -> Clutter Debias -> Graph Diff -> Q83.",
            },
            {
              num: "03",
              title: "Dagster & Lakehouse Lineage",
              desc: "18 assets, 3 checks, DLT -> hmgcc.duckdb (14 tables) + CocoIndex -> LanceDB + FTS.",
            },
            {
              num: "04",
              title: "Security, IP & Model Routing",
              desc: "3-tier Gemini 4 -> Vertex -> Local Gemma 4 (:8888), ClearanceScope & deliverable_to_hmgcc.",
            },
            {
              num: "05",
              title: "Dual-Mode 18-Stack Topology",
              desc: "Mode A Pangolin/Komodo/Locket vs Mode B internal:true disconnected wired enclave.",
            },
            {
              num: "06",
              title: "Plans 01-05 Reuse Matrix",
              desc: "78%-94% shared substrate across Border Force, CNI Lab, Wargaming Audio & Sovereign Box.",
            },
          ].map((item) => (
            <div
              key={item.num}
              style={{
                backgroundColor: "#f8fafc",
                border: "1px solid #cbd5e1",
                borderTop: "3px solid #2b71c7",
                borderRadius: "4px",
                padding: "0.65rem",
              }}
            >
              <div style={{ fontSize: "0.78rem", fontWeight: 800, color: "#0b2545" }}>
                SVG {item.num}: {item.title}
              </div>
              <div style={{ fontSize: "0.74rem", color: "#475569", marginTop: "0.25rem" }}>
                {item.desc}
              </div>
            </div>
          ))}
        </div>
      </IcSectionCard>

      <IcSectionCard
        title="Bonneagar 18-Stack Inventory (Filterable)"
        subtitle="6-file GOLD_STANDARD contract with flat dual-site Pangolin placeholders and zero-egress air-gap overlays"
      >
        <div style={{ display: "flex", gap: "0.45rem", flexWrap: "wrap", marginBottom: "0.75rem" }}>
          {(
            [
              ["all", `All (${c.bonneagar_stacks})`],
              ["airgap", `Air-Gap Only (${c.airgap_stacks})`],
              ["hmgcc_oss", `HMGCC/UKIC OSS (${c.hmgcc_oss_stacks})`],
              [
                "control_substrate",
                `Control & Substrate (${c.bonneagar_stacks - c.hmgcc_oss_stacks})`,
              ],
            ] as const
          ).map(([id, label]) => (
            <button
              key={id}
              type="button"
              onClick={() => setFilter(id)}
              style={{
                padding: "0.35rem 0.7rem",
                borderRadius: "3px",
                border: "1px solid #94a3b8",
                backgroundColor: filter === id ? "#2b71c7" : "#ffffff",
                color: filter === id ? "#ffffff" : "#0b2545",
                fontWeight: 600,
                fontSize: "0.78rem",
                cursor: "pointer",
              }}
            >
              {label}
            </button>
          ))}
        </div>

        <div
          style={{
            display: "grid",
            gridTemplateColumns: "repeat(auto-fill, minmax(185px, 1fr))",
            gap: "0.55rem",
          }}
        >
          {filteredStacks.map((st) => (
            <div
              key={st.name}
              style={{
                backgroundColor: "#ffffff",
                border: "1px solid #cbd5e1",
                borderLeft: `4px solid ${st.has_airgap ? "#991b1b" : "#2b71c7"}`,
                borderRadius: "4px",
                padding: "0.5rem 0.65rem",
              }}
            >
              <div style={{ fontWeight: 700, fontSize: "0.82rem", color: "#0b2545" }}>
                {st.name}
              </div>
              <div style={{ fontSize: "0.72rem", color: "#475569", marginTop: "0.15rem" }}>
                {st.gold_standard_files}/6 GOLD &bull;{" "}
                {st.has_airgap ? "internal: true" : "control plane"}
              </div>
            </div>
          ))}
        </div>
      </IcSectionCard>

      <IcSectionCard
        title="Key Architectural Design Choices & Trade-Offs (ADRs)"
        subtitle="Why we selected each technology, algorithm, and licence boundary over rejected alternatives"
      >
        <div
          style={{
            display: "grid",
            gridTemplateColumns: "repeat(auto-fit, minmax(280px, 1fr))",
            gap: "0.65rem",
          }}
        >
          {SNAPSHOT.adr_choices.map((adr) => (
            <div
              key={adr.id}
              style={{
                backgroundColor: "#f8fafc",
                border: "1px solid #cbd5e1",
                borderLeft: "4px solid #0f766e",
                borderRadius: "4px",
                padding: "0.65rem",
                fontSize: "0.78rem",
              }}
            >
              <div style={{ fontWeight: 800, color: "#0b2545", marginBottom: "0.3rem" }}>
                {adr.id}: {adr.title}
              </div>
              <div style={{ color: "#14532d", marginBottom: "0.2rem" }}>
                <strong>Chosen:</strong> {adr.chosen}
              </div>
              <div style={{ color: "#7f1d1d", marginBottom: "0.2rem" }}>
                <strong>Rejected:</strong> {adr.rejected}
              </div>
              <div style={{ color: "#334155" }}>
                <strong>Why:</strong> {adr.why}
              </div>
            </div>
          ))}
        </div>
      </IcSectionCard>
    </div>
  );
}
