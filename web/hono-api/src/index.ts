import { Hono } from "hono";
import { cors } from "hono/cors";
import { challengesRouter } from "./routes/challenges";
import { healthRouter } from "./routes/health";
import { inspectionRouter } from "./routes/inspection";
import { ossGovernanceRouter } from "./routes/oss_governance";
import { plansRouter } from "./routes/plans";

export const app = new Hono();

app.use(
  "/api/*",
  cors({
    origin: ["http://127.0.0.1:3088", "http://localhost:3088"],
    allowMethods: ["GET", "POST", "OPTIONS"],
  }),
);

app.use("*", async (c, next) => {
  await next();
  c.header("X-Protective-Marking", "UK OFFICIAL");
  c.header("X-Content-Type-Options", "nosniff");
  c.header("X-Frame-Options", "SAMEORIGIN");
});

app.route("/api/health", healthRouter);
app.route("/api/inspection", inspectionRouter);
app.route("/api/oss", ossGovernanceRouter);
app.route("/api/challenges", challengesRouter);
app.route("/api/plans", plansRouter);

export default {
  port: Number(process.env.HMGCC_API_PORT ?? 8788),
  hostname: "127.0.0.1",
  fetch: app.fetch,
};
