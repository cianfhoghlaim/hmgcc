import { Hono } from "hono";
import { streamSSE } from "hono/streaming";
import { DETERMINISTIC_POC_SNAPSHOT } from "../data";
import type { AgUiStreamEvent } from "../types";

const PY_WORKER_URL = process.env.HMGCC_PY_API_URL ?? "http://127.0.0.1:8789";

export const inspectionRouter = new Hono();

async function fetchPyWorker(path: string, init?: RequestInit): Promise<Response | null> {
  try {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 8000);
    const resp = await fetch(`${PY_WORKER_URL}${path}`, {
      ...init,
      signal: controller.signal,
    });
    clearTimeout(timer);
    return resp;
  } catch {
    return null;
  }
}

inspectionRouter.get("/cohort", async (c) => {
  const py = await fetchPyWorker("/dataset/handover-preview");
  if (py?.ok) {
    const data = await py.json();
    return c.json({
      classification: "OFFICIAL",
      liveWorkerConnected: true,
      ...DETERMINISTIC_POC_SNAPSHOT.benchmark,
      ...data,
    });
  }
  return c.json({
    classification: "OFFICIAL",
    liveWorkerConnected: false,
    ...DETERMINISTIC_POC_SNAPSHOT.benchmark,
  });
});

inspectionRouter.get("/models", async (c) => {
  const py = await fetchPyWorker("/models");
  if (py?.ok) {
    return c.json(await py.json());
  }
  return c.json({ count: 0, models: [], liveWorkerConnected: false });
});

inspectionRouter.get("/samples", async (c) => {
  const py = await fetchPyWorker("/samples");
  if (py?.ok) {
    return c.json(await py.json());
  }
  return c.json({ samples: [], liveWorkerConnected: false });
});

inspectionRouter.post("/upload", async (c) => {
  const formData = await c.req.formData();
  const py = await fetchPyWorker("/inspect/upload", {
    method: "POST",
    body: formData,
  });
  if (!py) {
    return c.json(
      {
        error: "Python inference worker (:8789) is offline. Start it via `mise run demo:up`.",
        liveWorkerConnected: false,
      },
      503,
    );
  }
  const payload = await py.json();
  return c.json(payload, py.status as 200 | 400 | 500);
});

inspectionRouter.post("/models/onboard", async (c) => {
  const body = await c.req.json().catch(() => ({ usePreset15thModel: true }));
  const py = await fetchPyWorker("/models/onboard", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!py) {
    return c.json({ error: "Python inference worker (:8789) is offline." }, 503);
  }
  return c.json(await py.json(), py.status as 200 | 400 | 404 | 500);
});

inspectionRouter.post("/verify", async (c) => {
  const body = await c.req.json().catch(() => ({}));
  const py = await fetchPyWorker("/inspect/simulate", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (py?.ok) {
    return c.json({ liveWorkerConnected: true, ...(await py.json()) });
  }

  const modelId = String(body.modelId ?? "apple_iphone_16_pro");
  const declaredModelId = String(body.declaredModelId ?? modelId);
  const mutation = String(body.mutation ?? "rf_miniature_ble_wifi_implant");
  const isGolden = mutation === "golden_genuine" && modelId === declaredModelId;

  return c.json({
    classification: "OFFICIAL",
    liveWorkerConnected: false,
    scanId: `scan_${modelId}_${mutation}`,
    predictedMakeModel: modelId,
    declaredMakeModel: declaredModelId,
    makeModelMatch: modelId === declaredModelId,
    disposition: isGolden
      ? "GENUINE_PASS"
      : modelId !== declaredModelId
        ? "MODEL_MISMATCH_COUNTERFEIT"
        : "COVERT_IMPLANT_DETECTED",
    overallConfidence: isGolden ? 0.986 : 0.99,
    graphEditDistance: isGolden ? 0 : 3,
    deliverableToHmgcc: true,
    allowCloudEgress: false,
  });
});

inspectionRouter.get("/agui-stream", async (c) => {
  const modelId = c.req.query("modelId") ?? "apple_iphone_16_pro";
  const mutation = c.req.query("mutation") ?? "rf_miniature_ble_wifi_implant";
  const threadId = `thr_${modelId}`;
  const runId = `run_${modelId}_${mutation}`;
  const msgId = `msg_${modelId}_verdict`;
  const ts = new Date().toISOString();

  const py = await fetchPyWorker("/inspect/simulate", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ modelId, mutation }),
  });
  const live = py?.ok ? ((await py.json()) as Record<string, unknown>) : null;
  const liveVerdict = (live?.verdict as Record<string, unknown> | undefined) ?? undefined;
  const isAnomalous = liveVerdict
    ? Boolean(liveVerdict.is_anomalous)
    : mutation !== "golden_genuine";

  const events: AgUiStreamEvent[] = [
    { type: "RUN_STARTED", threadId, runId, timestamp: ts },
    {
      type: "STATE_SNAPSHOT",
      threadId,
      runId,
      timestamp: ts,
      snapshot: {
        classification: "OFFICIAL",
        clearanceScope: "internal",
        allowCloudEgress: false,
        liveWorkerConnected: Boolean(live),
        modelId,
        mutation,
        deliverableToHmgcc: true,
      },
    },
    {
      type: "CUSTOM",
      threadId,
      runId,
      timestamp: ts,
      name: "hmgcc.xray.topological_diff",
      value: {
        disposition: String(
          liveVerdict?.disposition ?? (isAnomalous ? "COVERT_IMPLANT_DETECTED" : "GENUINE_PASS"),
        ),
        confidence: Number(liveVerdict?.overall_confidence ?? (isAnomalous ? 0.99 : 0.986)),
        graphEditDistance: Number(
          liveVerdict?.topological_graph_edit_distance ?? (isAnomalous ? 3 : 0),
        ),
        gafferAnomalousEdges: isAnomalous ? 1 : 0,
      },
    },
    {
      type: "TEXT_MESSAGE_START",
      threadId,
      runId,
      messageId: msgId,
      timestamp: ts,
    },
    {
      type: "TEXT_MESSAGE_CONTENT",
      threadId,
      runId,
      messageId: msgId,
      timestamp: ts,
      delta: String(
        live?.narrative ??
          (isAnomalous
            ? `[OFFICIAL // AIR-GAPPED VERDICT] Flagged ${mutation} on ${modelId} (GED=3, confidence=99.0%). Hold parcel for physical inspection and log to Stroom.`
            : `[OFFICIAL // AIR-GAPPED VERDICT] ${modelId} matches golden OEM ECAD topology (GED=0, confidence=98.6%). Clear to release.`),
      ),
    },
    {
      type: "TEXT_MESSAGE_END",
      threadId,
      runId,
      messageId: msgId,
      timestamp: ts,
    },
    { type: "RUN_FINISHED", threadId, runId, timestamp: ts },
  ];

  return streamSSE(c, async (stream) => {
    for (const evt of events) {
      await stream.writeSSE({
        event: evt.type,
        data: JSON.stringify(evt),
      });
    }
  });
});
