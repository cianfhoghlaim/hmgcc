import { Hono } from "hono";
import { FIVE_FUTURE_PLANS } from "../data";

export const plansRouter = new Hono();

plansRouter.get("/", (c) =>
  c.json({
    classification: "OFFICIAL",
    count: FIVE_FUTURE_PLANS.length,
    plans: FIVE_FUTURE_PLANS,
  }),
);

plansRouter.get("/:planId", (c) => {
  const planId = c.req.param("planId");
  const found = FIVE_FUTURE_PLANS.find(
    (p) => p.planId === planId || p.code.toLowerCase() === planId.toLowerCase(),
  );
  if (!found) {
    return c.json({ error: `Unknown planId: ${planId}` }, 404);
  }
  return c.json({ classification: "OFFICIAL", plan: found });
});
