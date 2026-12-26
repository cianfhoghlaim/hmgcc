import { Hono } from "hono";
import { DETERMINISTIC_POC_SNAPSHOT } from "../data";

export const ossGovernanceRouter = new Hono();

ossGovernanceRouter.get("/bailo", (c) =>
  c.json({
    classification: "OFFICIAL",
    ...DETERMINISTIC_POC_SNAPSHOT.bailo,
  }),
);

ossGovernanceRouter.get("/gaffer", (c) =>
  c.json({
    classification: "OFFICIAL",
    ...DETERMINISTIC_POC_SNAPSHOT.gaffer,
  }),
);

ossGovernanceRouter.get("/stroom", (c) =>
  c.json({
    classification: "OFFICIAL",
    schemaVersion: "event-logging:v4.2",
    events: DETERMINISTIC_POC_SNAPSHOT.stroomEvents,
  }),
);

ossGovernanceRouter.get("/cyberchef", (c) =>
  c.json({
    classification: "OFFICIAL",
    ...DETERMINISTIC_POC_SNAPSHOT.cyberchef,
  }),
);

ossGovernanceRouter.get("/device-security", (c) =>
  c.json({
    classification: "OFFICIAL",
    ...DETERMINISTIC_POC_SNAPSHOT.deviceSecurity,
  }),
);
