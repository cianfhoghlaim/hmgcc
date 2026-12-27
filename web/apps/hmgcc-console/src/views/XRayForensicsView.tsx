import React, { useEffect, useState } from "react";
import { IcCodePanel, IcSectionCard, IcStatusPill } from "@hmgcc/ic-ui-theme";

const API_BASE = "http://127.0.0.1:8788/api/inspection";

interface PhoneModelOption {
  model_id: string;
  manufacturer: string;
  display_name: string;
  segment: string;
  security_silicon: string;
}

interface InspectionPayload {
  liveWorkerConnected?: boolean;
  inferenceBackend?: string;
  narrative?: string;
  verdict?: {
    scan_id: string;
    declared_make_model: string;
    predicted_make_model: string;
    predicted_manufacturer: string;
    make_model_confidence: number;
    make_model_match: boolean;
    is_anomalous: boolean;
    disposition: string;
    overall_confidence: number;
    topological_graph_edit_distance: number;
    latency_ms: number;
    findings: Array<{
      finding_id: string;
      category: string;
      severity: string;
      confidence: number;
      rationale: string;
    }>;
  };
  visuals?: {
    radiographPng: string;
    zEffectivePng: string;
    residualHeatmapPng: string;
    annotatedOverlayPng: string;
  };
  stroomEvent?: Record<string, unknown>;
}

const DEFAULT_MODELS: PhoneModelOption[] = [
  {
    model_id: "apple_iphone_16_pro",
    manufacturer: "Apple",
    display_name: "iPhone 16 Pro",
    segment: "flagship",
    security_silicon: "Apple Secure Enclave",
  },
  {
    model_id: "samsung_galaxy_s25_ultra",
    manufacturer: "Samsung",
    display_name: "Galaxy S25 Ultra",
    segment: "flagship",
    security_silicon: "Samsung Knox Vault EAL5+",
  },
  {
    model_id: "google_pixel_10_pro",
    manufacturer: "Google",
    display_name: "Pixel 10 Pro",
    segment: "flagship",
    security_silicon: "Google Titan M2",
  },
  {
    model_id: "fairphone_5_modular",
    manufacturer: "Fairphone",
    display_name: "Fairphone 5 Modular",
    segment: "mid_range",
    security_silicon: "Qualcomm Hardware RoT",
  },
  {
    model_id: "nothing_phone_2a_odm",
    manufacturer: "Nothing",
    display_name: "Nothing Phone (2a)",
    segment: "mid_range",
    security_silicon: "MediaTek TEE",
  },
];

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
  const [models, setModels] = useState<PhoneModelOption[]>(DEFAULT_MODELS);
  const [samples, setSamples] = useState<string[]>([]);
  const [selectedModel, setSelectedModel] = useState<string>("apple_iphone_16_pro");
  const [declaredModel, setDeclaredModel] = useState<string>("auto_detect");
  const [selectedMutation, setSelectedMutation] = useState<string>("rf_miniature_ble_wifi_implant");
  const [result, setResult] = useState<InspectionPayload | null>(null);
  const [loading, setLoading] = useState<boolean>(false);
  const [statusMessage, setStatusMessage] = useState<string>(
    "Ready — upload a .HIF / .DCS / .TIFF / .BMP / .JPG / .PNG scan or run a live verification.",
  );

  useEffect(() => {
    let active = true;
    async function hydrateSelectors() {
      try {
        const [mResp, sResp] = await Promise.all([
          fetch(`${API_BASE}/models`),
          fetch(`${API_BASE}/samples`),
        ]);
        if (active && mResp.ok) {
          const mData = (await mResp.json()) as { models?: PhoneModelOption[] };
          if (mData.models && mData.models.length > 0) {
            setModels(mData.models);
          }
        }
        if (active && sResp.ok) {
          const sData = (await sResp.json()) as { samples?: string[] };
          if (sData.samples) {
            setSamples(sData.samples);
          }
        }
      } catch {
        // Offline static fallback remains active if API servers are not launched yet.
      }
    }
    void hydrateSelectors();
    return () => {
      active = false;
    };
  }, []);

  async function runLiveSimulation(sampleFilename?: string) {
    setLoading(true);
    setStatusMessage(
      sampleFilename
        ? `Inspecting hydrated sample ${sampleFilename} via local air-gapped worker...`
        : `Running Beer-Lambert + Macro-Topological verification on ${selectedModel}...`,
    );
    try {
      const resp = await fetch(`${API_BASE}/verify`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          modelId: selectedModel,
          declaredModelId: declaredModel === "auto_detect" ? selectedModel : declaredModel,
          mutation: selectedMutation,
          sampleFilename,
        }),
      });
      const data = (await resp.json()) as InspectionPayload;
      setResult(data);
      setStatusMessage(
        data.liveWorkerConnected
          ? `Live Python worker (:8789) verified scan in ${data.verdict?.latency_ms ?? "?"} ms.`
          : "Offline fallback response (start `mise run demo:up` for live 4-panel PNG overlays).",
      );
    } catch (err) {
      setStatusMessage(`API unreachable (${String(err)}). Run \`mise run demo:up\` in /dev/hmgcc.`);
    } finally {
      setLoading(false);
    }
  }

  async function handleFileUpload(event: React.ChangeEvent<HTMLInputElement>) {
    const file = event.target.files?.[0];
    if (!file) return;
    setLoading(true);
    setStatusMessage(`Uploading & decoding ${file.name} (.HIF/.DCS/.TIFF/.BMP/.JPG/.PNG)...`);
    try {
      const fd = new FormData();
      fd.append("file", file);
      fd.append("declared_model_id", declaredModel);
      const resp = await fetch(`${API_BASE}/upload`, { method: "POST", body: fd });
      const data = (await resp.json()) as InspectionPayload;
      setResult(data);
      setStatusMessage(
        resp.ok
          ? `Decoded & verified ${file.name} (${data.verdict?.disposition ?? "OK"}).`
          : `Upload error: ${JSON.stringify(data)}`,
      );
    } catch (err) {
      setStatusMessage(`Upload failed: ${String(err)}. Ensure \`mise run demo:up\` is running.`);
    } finally {
      setLoading(false);
    }
  }

  async function handleOnboard15thModel() {
    setLoading(true);
    setStatusMessage("Onboarding 15th phone model (OnePlus Nord 4) from declarative JSON spec...");
    try {
      const resp = await fetch(`${API_BASE}/models/onboard`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ usePreset15thModel: true }),
      });
      const data = (await resp.json()) as {
        model_id?: string;
        totalRegisteredModels?: number;
        error?: string;
      };
      if (resp.ok && data.model_id) {
        const mResp = await fetch(`${API_BASE}/models`);
        if (mResp.ok) {
          const mData = (await mResp.json()) as { models?: PhoneModelOption[] };
          if (mData.models) setModels(mData.models);
        }
        setSelectedModel(data.model_id);
        setStatusMessage(
          `Onboarded ${data.model_id} with zero code changes! Active library: ${data.totalRegisteredModels} models.`,
        );
      } else {
        setStatusMessage(`Onboarding failed: ${data.error ?? "unknown error"}`);
      }
    } catch (err) {
      setStatusMessage(`Onboarding error: ${String(err)}`);
    } finally {
      setLoading(false);
    }
  }

  const verdict = result?.verdict;
  const isAnomalous = verdict ? verdict.is_anomalous : selectedMutation !== "golden_genuine";
  const dispositionLabel =
    verdict?.disposition ?? (isAnomalous ? "COVERT_IMPLANT_DETECTED" : "GENUINE_PASS");

  return (
    <div style={{ display: "grid", gap: "1rem" }}>
      <IcSectionCard
        title="Challenge 78b7c162 — Counterfeit Phone Finder Live X-Ray Inspector"
        subtitle="Upload real .HIF / .DCS / .TIFF / .BMP / .JPG / .PNG freight scans or test hydrated samples against the Macro-Topological ECAD Verifier"
      >
        <div
          style={{
            display: "flex",
            gap: "0.75rem",
            flexWrap: "wrap",
            alignItems: "flex-end",
            marginBottom: "0.9rem",
          }}
        >
          <label
            style={{
              display: "flex",
              flexDirection: "column",
              fontSize: "0.8rem",
              fontWeight: 600,
            }}
          >
            Upload Scanner File (.hif, .dcs, .tiff, .bmp, .jpg, .png)
            <input
              type="file"
              accept=".hif,.dcs,.dicos,.tif,.tiff,.bmp,.jpg,.jpeg,.png"
              onChange={(e) => void handleFileUpload(e)}
              style={{
                marginTop: "0.25rem",
                padding: "0.3rem",
                border: "1px solid #8a9bb5",
                borderRadius: "3px",
              }}
            />
          </label>

          <label
            style={{
              display: "flex",
              flexDirection: "column",
              fontSize: "0.8rem",
              fontWeight: 600,
            }}
          >
            Scanned Handset Baseline ({models.length} active)
            <select
              value={selectedModel}
              onChange={(e) => setSelectedModel(e.target.value)}
              style={{ marginTop: "0.25rem", padding: "0.4rem", borderRadius: "3px" }}
            >
              {models.map((m) => (
                <option key={m.model_id} value={m.model_id}>
                  {m.manufacturer} {m.display_name} ({m.segment})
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
            Declared Freight Manifest
            <select
              value={declaredModel}
              onChange={(e) => setDeclaredModel(e.target.value)}
              style={{ marginTop: "0.25rem", padding: "0.4rem", borderRadius: "3px" }}
            >
              <option value="auto_detect">Auto-Detect (No Manifest)</option>
              {models.map((m) => (
                <option key={m.model_id} value={m.model_id}>
                  Declared: {m.manufacturer} {m.display_name}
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

          <button
            type="button"
            disabled={loading}
            onClick={() => void runLiveSimulation()}
            style={{
              backgroundColor: "#2b71c7",
              color: "#ffffff",
              border: "none",
              borderRadius: "3px",
              padding: "0.48rem 0.95rem",
              fontWeight: 700,
              cursor: "pointer",
            }}
          >
            {loading ? "Inspecting..." : "Run Live Verification"}
          </button>

          <button
            type="button"
            disabled={loading}
            onClick={() => void handleOnboard15thModel()}
            style={{
              backgroundColor: "#14532d",
              color: "#ffffff",
              border: "none",
              borderRadius: "3px",
              padding: "0.48rem 0.95rem",
              fontWeight: 700,
              cursor: "pointer",
            }}
          >
            + Onboard 15th Model (Zero Code)
          </button>
        </div>

        {samples.length > 0 ? (
          <div style={{ display: "flex", gap: "0.4rem", flexWrap: "wrap", marginBottom: "0.8rem" }}>
            <span style={{ fontSize: "0.78rem", fontWeight: 700, alignSelf: "center" }}>
              Hydrated Samples:
            </span>
            {samples.map((s) => (
              <button
                key={s}
                type="button"
                onClick={() => void runLiveSimulation(s)}
                style={{
                  fontSize: "0.74rem",
                  padding: "0.25rem 0.55rem",
                  borderRadius: "3px",
                  border: "1px solid #6b7f9e",
                  backgroundColor: "#f3f6fb",
                  cursor: "pointer",
                }}
              >
                {s}
              </button>
            ))}
          </div>
        ) : null}

        <div style={{ display: "flex", gap: "0.5rem", flexWrap: "wrap", marginBottom: "0.85rem" }}>
          <IcStatusPill variant={isAnomalous ? "anomalous" : "success"}>
            {dispositionLabel}
          </IcStatusPill>
          <IcStatusPill variant="info">
            {verdict
              ? `Predicted: ${verdict.predicted_make_model} (${(verdict.make_model_confidence * 100).toFixed(1)}%)`
              : "6 Formats: DCS / HIF / TIFF / BMP / JPG / PNG"}
          </IcStatusPill>
          <IcStatusPill variant="success">IP Firewall: 100% Royalty-Free Handover</IcStatusPill>
          <span style={{ fontSize: "0.78rem", color: "#334155", alignSelf: "center" }}>
            {statusMessage}
          </span>
        </div>

        {result?.visuals ? (
          <div
            style={{
              display: "grid",
              gridTemplateColumns: "repeat(auto-fit, minmax(180px, 1fr))",
              gap: "0.75rem",
              marginBottom: "0.95rem",
            }}
          >
            {[
              { title: "1. Input Radiograph", src: result.visuals.radiographPng },
              { title: "2. Dual-Energy Z_eff Map", src: result.visuals.zEffectivePng },
              { title: "3. Structural Residual Heatmap", src: result.visuals.residualHeatmapPng },
              { title: "4. Component Overlay Verdict", src: result.visuals.annotatedOverlayPng },
            ].map((panel) => (
              <figure
                key={panel.title}
                style={{
                  margin: 0,
                  padding: "0.5rem",
                  backgroundColor: "#0f172a",
                  color: "#f8fafc",
                  borderRadius: "4px",
                  textAlign: "center",
                }}
              >
                <figcaption
                  style={{ fontSize: "0.76rem", fontWeight: 700, marginBottom: "0.35rem" }}
                >
                  {panel.title}
                </figcaption>
                <img
                  src={panel.src}
                  alt={panel.title}
                  style={{
                    width: "100%",
                    maxHeight: "260px",
                    objectFit: "contain",
                    borderRadius: "2px",
                  }}
                />
              </figure>
            ))}
          </div>
        ) : null}

        <IcCodePanel
          content={
            result?.narrative ??
            `Click "Run Live Verification", select a Hydrated Sample, or upload a .HIF/.DCS/.TIFF/.BMP/.JPG/.PNG file to stream real Macro-Topological X-Ray Verification results from the local air-gapped worker (:8789 -> :8788).`
          }
        />
      </IcSectionCard>
    </div>
  );
}
