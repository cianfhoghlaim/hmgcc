import { Hono } from "hono";

export const healthRouter = new Hono();

healthRouter.get("/", (c) => {
  return c.json({
    status: "ok",
    service: "hmgcc-sovereign-hono-api",
    classification: "OFFICIAL",
    clearanceScope: "internal",
    allowCloudEgress: false,
    localInferenceEndpoint: "http://127.0.0.1:8888/v1",
    designSystem: "@ukic/ic-ui-kit (MIT / OGLv3)",
    agUiProtocolVersion: "1.0",
  });
});
