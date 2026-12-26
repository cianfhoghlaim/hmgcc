#!/usr/bin/env bun
// bonneagar/iac/cli.ts — Standalone HMGCC Sovereign Enclave IaC Orchestrator CLI

import { readdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";
import { CONFIG, resolvePulumiSelfHostedState } from "./config.ts";
import { KomodoClient } from "./clients/komodo-client.ts";
import { PangolinClient } from "./clients/pangolin-client.ts";
import { InfisicalClient } from "./clients/infisical-client.ts";

function listDeclaredStacks(): string[] {
  const stacksDir = join(CONFIG.repoRoot, "bonneagar", "stacks");
  return readdirSync(stacksDir)
    .filter((name) => !name.startsWith("_") && statSync(join(stacksDir, name)).isDirectory())
    .sort();
}

async function cmdGitOpsVerify(): Promise<number> {
  const stacks = listDeclaredStacks();
  const komodoToml = readFileSync(join(CONFIG.repoRoot, "bonneagar", "komodo", "stacks.toml"), "utf8");
  const pangolinClient = new PangolinClient({
    apiBase: CONFIG.pangolinApiBase,
    orgId: CONFIG.pangolinOrgId,
    apiKey: CONFIG.pangolinApiKey,
  });

  const missingInKomodo: string[] = [];
  for (const s of stacks) {
    if (!komodoToml.includes(`name = "${s}"`)) missingInKomodo.push(s);
    const bpText = readFileSync(join(CONFIG.repoRoot, "bonneagar", "stacks", s, "blueprint.yaml"), "utf8");
    pangolinClient.encodeBlueprintYamlToBase64Json(bpText);
  }

  if (missingInKomodo.length > 0) {
    console.error(`FAIL: stacks missing in komodo/stacks.toml: ${missingInKomodo.join(", ")}`);
    return 1;
  }
  console.log(`OK: ${stacks.length} GOLD_STANDARD stacks verified in komodo/stacks.toml & Pangolin EE blueprints.`);
  return 0;
}

async function main(): Promise<number> {
  const cmd = process.argv[2] ?? "plan";
  const pulumiState = resolvePulumiSelfHostedState();

  if (cmd === "pulumi:status") {
    console.log(JSON.stringify(pulumiState, null, 2));
    return 0;
  }
  if (cmd === "gitops:verify") {
    return cmdGitOpsVerify();
  }
  if (cmd === "health") {
    const komodo = new KomodoClient({
      baseUrl: CONFIG.komodoUrl,
      apiKey: CONFIG.komodoApiKey,
      apiSecret: CONFIG.komodoApiSecret,
    });
    const ping = await komodo.ping(750);
    const infisical = new InfisicalClient({
      baseUrl: CONFIG.infisicalUrl,
      projectId: CONFIG.infisicalProjectId,
      environment: CONFIG.infisicalEnvironment,
    });
    console.log(
      JSON.stringify(
        {
          baseDomain: CONFIG.baseDomain,
          declaredStacks: listDeclaredStacks().length,
          komodoReachable: ping.reachable,
          infisicalBaseUrl: Boolean(infisical),
          pulumiActiveTier: pulumiState.activeTier,
        },
        null,
        2,
      ),
    );
    return 0;
  }
  if (cmd === "plan") {
    const stacks = listDeclaredStacks();
    console.log(`HMGCC IaC Plan (dryRun=${CONFIG.dryRun}, domain=${CONFIG.baseDomain}):`);
    console.log(`  Pulumi state : ${pulumiState.localFileUrl} (Garage S3: ${pulumiState.garageS3Url})`);
    console.log(`  Stacks (${stacks.length})  : ${stacks.join(", ")}`);
    return cmdGitOpsVerify();
  }
  console.error(`Unknown command '${cmd}' (expected: plan | health | gitops:verify | pulumi:status)`);
  return 2;
}

process.exit(await main());
