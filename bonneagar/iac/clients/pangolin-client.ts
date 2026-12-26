// bonneagar/iac/clients/pangolin-client.ts — Typed Fossorial Pangolin EE 1.28.3 Client
// Zero external npm dependencies required in offline/air-gapped environments
// (uses Bun.YAML when available on Bun >= 1.2.21, with python3 PyYAML fallback).

import { spawnSync } from "node:child_process";

export interface PangolinSite {
  siteId?: number;
  niceId: string;
  name: string;
  online: boolean;
}

export interface PangolinClientOptions {
  apiBase: string;
  orgId: string;
  apiKey?: string;
}

function parseYamlOffline(yamlSource: string): unknown {
  const bunAny = globalThis as unknown as { Bun?: { YAML?: { parse: (s: string) => unknown } } };
  if (bunAny.Bun?.YAML?.parse) {
    return bunAny.Bun.YAML.parse(yamlSource) ?? {};
  }
  const py = spawnSync(
    "python3",
    ["-c", "import json,sys,yaml; print(json.dumps(yaml.safe_load(sys.stdin.read()) or {}))"],
    { input: yamlSource, encoding: "utf8" },
  );
  if (py.status !== 0) {
    throw new Error(`YAML parse failed: ${py.stderr || "python3 yaml unavailable"}`);
  }
  return JSON.parse(py.stdout);
}

export class PangolinClient {
  private readonly apiBase: string;
  private readonly orgId: string;
  private readonly apiKey: string;

  constructor(opts: PangolinClientOptions) {
    this.apiBase = opts.apiBase.replace(/\/+$/, "");
    this.orgId = opts.orgId;
    this.apiKey = opts.apiKey ?? "";
  }

  private headers(): Record<string, string> {
    return {
      "Content-Type": "application/json",
      ...(this.apiKey ? { Authorization: `Bearer ${this.apiKey}` } : {}),
    };
  }

  async listSites(): Promise<PangolinSite[]> {
    const res = await fetch(`${this.apiBase}/org/${this.orgId}/sites`, {
      headers: this.headers(),
    });
    if (!res.ok) throw new Error(`Pangolin listSites failed: HTTP ${res.status}`);
    const payload = (await res.json()) as { data?: { sites?: PangolinSite[] } | PangolinSite[] };
    if (Array.isArray(payload.data)) return payload.data;
    return payload.data?.sites ?? [];
  }

  encodeBlueprintYamlToBase64Json(yamlSource: string): string {
    if (/\$\{[^}]*\$\{/.test(yamlSource)) {
      throw new Error("Nested variable default expansion syntax is forbidden in Pangolin blueprints.");
    }
    const parsed = parseYamlOffline(yamlSource);
    return Buffer.from(JSON.stringify(parsed), "utf8").toString("base64");
  }

  async applyBlueprintYaml(yamlSource: string): Promise<{ success: boolean; raw: unknown }> {
    const encoded = this.encodeBlueprintYamlToBase64Json(yamlSource);
    const res = await fetch(`${this.apiBase}/org/${this.orgId}/blueprint`, {
      method: "PUT",
      headers: this.headers(),
      body: JSON.stringify({ blueprint: encoded }),
    });
    const raw = (await res.json()) as { success?: boolean };
    return { success: Boolean(raw?.success && res.ok), raw };
  }
}
