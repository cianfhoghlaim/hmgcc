import { Hono } from "hono";
import { streamSSE } from "hono/streaming";
import { DETERMINISTIC_POC_SNAPSHOT } from "../data";
import type { AgUiStreamEvent } from "../types";

export const inspectionRouter = new Hono();

inspectionRouter.get("/cohort", (c) => {
  return c.json({
    classification: "OFFICIAL",
    ...DETERMINISTIC_POC_SNAPSHOT.benchmark,
  });
});

inspectionRouter.post("/verify", async (c) => {
  const body = await c.req.json().catch(() => ({}));
  const modelId = String(body.modelId ?? "apple_iphone_16_pro");
  const declaredModelId = String(body.declaredModelId ?? modelId);
  const mutation = String(body.mutation ?? "rf_miniature_ble_wifi_implant");
  const isGolden = mutation === "golden_genuine" && modelId === declaredModelId;

  return c.json({
    classification: "OFFICIAL",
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

inspectionRouter.get("/agui-stream", (c) => {
  const modelId = c.req.query("modelId") ?? "apple_iphone_16_pro";
  const mutation = c.req.query("mutation") ?? "rf_miniature_ble_wifi_implant";
  const threadId = `thr_${modelId}`;
  const runId = `run_${modelId}_${mutation}`;
  const msgId = `msg_${modelId}_verdict`;
  const ts = "2026-12-26T14:30:00Z";
  const isAnomalous = mutation !== "golden_genuine";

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
        disposition: isAnomalous ? "COVERT_IMPLANT_DETECTED" : "GENUINE_PASS",
        confidence: isAnomalous ? 0.99 : 0.986,
        graphEditDistance: isAnomalous ? 3 : 0,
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
      delta: isAnomalous
        ? `[OFFICIAL // AIR-GAPPED VERDICT] Flagged ${mutation} on ${modelId} (GED=3, confidence=99.0%). Hold parcel for physical inspection and log to Stroom.`
        : `[OFFICIAL // AIR-GAPPED VERDICT] ${modelId} matches golden OEM ECAD topology (GED=0, confidence=98.6%). Clear to release.`,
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
