// bonneagar/iac/config.ts — Standalone HMGCC Sovereign Enclave IaC Config
// Strictly forbids Pulumi Cloud (`PULUMI_ACCESS_TOKEN`); defaults to 4-tier
// self-hosted state: Tier 1 `file://` -> Tier 2 Garage S3 `s3://pulumi-state`
// -> Tier 3 encrypted `rclone` Plane 3 DR -> Tier 4 PostgreSQL audit catalog.

import { resolve } from "node:path";

function envOr(key: string, fallback: string): string {
  return process.env[key] ?? fallback;
}

export function normalizePangolinApiBase(raw: string): string {
  let base = raw.trim().replace(/\/+$/, "");
  if (base.endsWith("/v1/docs")) base = base.slice(0, -"/docs".length);
  else if (base.endsWith("/docs")) base = base.slice(0, -"/docs".length);
  base = base.replace(/\/+$/, "");
  return base.endsWith("/v1") ? base : `${base}/v1`;
}

export type PulumiBackendTier = "local-file" | "garage-s3" | "rclone-dr" | "postgres-catalog";

export interface PulumiSelfHostedStateConfig {
  activeTier: PulumiBackendTier;
  localFileUrl: string;
  garageS3Url: string;
  rcloneDrRemote: string;
  postgresCatalogDsn: string;
}

const REPO_ROOT = resolve(import.meta.dir, "../..");
const DEFAULT_LOCAL_STATE = resolve(REPO_ROOT, "../stedding/hmgcc_pulumi_state");
const BASE_DOMAIN = envOr("HMGCC_BASE_DOMAIN", "hmgcc.internal");

export function resolvePulumiSelfHostedState(): PulumiSelfHostedStateConfig {
  if (process.env.PULUMI_ACCESS_TOKEN) {
    throw new Error(
      "PULUMI_ACCESS_TOKEN is forbidden by HMGCC sovereign/air-gap policy; use file:// or Garage S3 s3://pulumi-state.",
    );
  }
  const localDir = envOr("PULUMI_LOCAL_STATE_DIR", DEFAULT_LOCAL_STATE);
  const garageEndpoint = envOr("GARAGE_S3_ENDPOINT", "http://127.0.0.1:3900");
  const garageBucket = envOr("PULUMI_GARAGE_BUCKET", "pulumi-state");
  const activeTier: PulumiBackendTier =
    envOr("PULUMI_TIER", "local-file") === "garage-s3" ? "garage-s3" : "local-file";
  return {
    activeTier,
    localFileUrl: `file://${localDir}`,
    garageS3Url: `s3://${garageBucket}?endpoint=${garageEndpoint}&s3ForcePathStyle=true&disableSSL=true&region=garage`,
    rcloneDrRemote: envOr("PULUMI_DR_REMOTE", "archive-crypt:hmgcc-pulumi-state"),
    postgresCatalogDsn: envOr(
      "PULUMI_CATALOG_DSN",
      "postgresql://lakekeeper@127.0.0.1:5432/pulumi_state_catalog",
    ),
  };
}

export const CONFIG = {
  baseDomain: BASE_DOMAIN,
  repoRoot: REPO_ROOT,

  // Komodo Core v2.1.2 (Outbound PKI Periphery orchestrator)
  komodoUrl: envOr("KOMODO_URL", "http://127.0.0.1:9120"),
  komodoApiKey: envOr("KOMODO_API_KEY", ""),
  komodoApiSecret: envOr("KOMODO_API_SECRET", ""),

  // Fossorial Pangolin EE 1.28.3
  pangolinUrl: envOr("PANGOLIN_URL", `https://pangolin.${BASE_DOMAIN}`),
  pangolinApiBase: normalizePangolinApiBase(
    envOr("PANGOLIN_API_BASE", `https://pangolin.${BASE_DOMAIN}/v1`),
  ),
  pangolinApiKey: envOr("PANGOLIN_API_KEY", ""),
  pangolinOrgId: envOr("PANGOLIN_ORG_ID", "hmgcc"),
  pangolinOciSiteNiceId: envOr("PANGOLIN_OCI_SITE_NICE_ID", "your-oci-site-nice-id"),
  pangolinSiteNiceId: envOr("PANGOLIN_SITE_NICE_ID", "your-site-nice-id"),

  // Infisical v0.167.8
  infisicalUrl: envOr("INFISICAL_URL", "http://127.0.0.1:8081"),
  infisicalClientId: envOr("INFISICAL_CLIENT_ID", ""),
  infisicalClientSecret: envOr("INFISICAL_CLIENT_SECRET", ""),
  infisicalProjectId: envOr("INFISICAL_PROJECT_ID", "00000000-0000-0000-0000-000000000000"),
  infisicalEnvironment: envOr("INFISICAL_ENV", "dev-baile"),

  dryRun: envOr("IAC_DRY_RUN", "true") === "true",
};
