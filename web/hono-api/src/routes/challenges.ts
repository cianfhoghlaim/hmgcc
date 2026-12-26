import { Hono } from "hono";
import { HMGCC_CHALLENGES } from "../data";

export const challengesRouter = new Hono();

challengesRouter.get("/", (c) =>
  c.json({
    classification: "OFFICIAL",
    count: HMGCC_CHALLENGES.length,
    challenges: HMGCC_CHALLENGES,
  }),
);

challengesRouter.get("/:id", (c) => {
  const id = c.req.param("id");
  const found = HMGCC_CHALLENGES.find((ch) => ch.challengeId === id);
  if (!found) {
    return c.json({ error: `Unknown challengeId: ${id}` }, 404);
  }
  return c.json({ classification: "OFFICIAL", challenge: found });
});
