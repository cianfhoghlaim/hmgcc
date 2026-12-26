#!/usr/bin/env bun
/**
 * scripts/devops/hmgcc-stack-lint.ts
 *
 * Lint every stack under bonneagar/stacks/ against the canonical
 * 6-file HMGCC GOLD_STANDARD contract:
 *   1. All 6 required files + README.md are present.
 *   2. Zero nested variable expansion placeholders across YAML/env files.
 *   3. compose.yaml and sidecar.yaml MUST NOT declare host-parsed
 *      `env_file: /run/secrets/locket/...` or `:latest` image tags.
 *   4. sidecar.yaml MUST use `locket-shim:infisical-0.2.2` (or >= 0.2.2).
 *   5. secrets.env MUST contain only canonical `infisical://dev-baile/...`
 *      URIs (zero plaintext or non-secret literals, zero mixed grammar).
 *   6. blueprint.yaml MUST declare Pangolin EE `private-resources:` with `sites:`.
 *   7. pangolin.yaml MUST NOT place Traefik middleware strings in `roles[0]`.
 *
 * Exits 0 on clean (0 errors, 0 warnings), 1 on any error or warning.
 */

import { readdirSync, readFileSync, statSync } from "node:fs";
import { join, relative, resolve } from "node:path";

const ROOT = resolve(import.meta.dir, "../..");
const STACKS_DIR = join(ROOT, "bonneagar", "stacks");

interface Diag {
  severity: "error" | "warning";
  code: string;
  stack: string;
  file: string;
  line?: number;
  message: string;
}

function* walkStacks(dir: string): Generator<string> {
  let entries: string[];
  try {
    entries = readdirSync(dir).sort();
  } catch {
    return;
  }
  for (const entry of entries) {
    if (entry.startsWith("_")) continue;
    const full = join(dir, entry);
    try {
      if (statSync(full).isDirectory()) yield full;
    } catch {
      continue;
    }
  }
}

function checkRequiredFiles(stack: string, dir: string, diagnostics: Diag[]): boolean {
  const required = [
    "compose.yaml",
    "sidecar.yaml",
    "secrets.env",
    "pangolin.yaml",
    "blueprint.yaml",
    ".env.example",
    "README.md",
  ];
  let ok = true;
  for (const f of required) {
    try {
      statSync(join(dir, f));
    } catch {
      diagnostics.push({
        severity: "error",
        code: "missing-file",
        stack,
        file: f,
        message: `Missing required file ${f} in ${stack}`,
      });
      ok = false;
    }
  }
  return ok;
}

function checkNoNestedPlaceholders(stack: string, dir: string, diagnostics: Diag[]): void {
  let entries: string[];
  try {
    entries = readdirSync(dir);
  } catch {
    return;
  }
  for (const f of entries) {
    if (!f.endsWith(".yaml") && !f.endsWith(".env") && !f.endsWith(".example")) continue;
    const text = readFileSync(join(dir, f), "utf8");
    const lines = text.split(/\r?\n/);
    for (let i = 0; i < lines.length; i++) {
      if (/\$\{[^}]*\$\{/.test(lines[i])) {
        diagnostics.push({
          severity: "error",
          code: "nested-placeholder",
          stack,
          file: f,
          line: i + 1,
          message: "Nested variable expansion syntax is forbidden; use flat ${VAR:-default}.",
        });
      }
    }
  }
}

function lintCompose(stack: string, dir: string, diagnostics: Diag[]): void {
  const text = readFileSync(join(dir, "compose.yaml"), "utf8");
  const lines = text.split(/\r?\n/);
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    if (/env_file:.*\/run\/secrets\/locket/.test(line)) {
      diagnostics.push({
        severity: "error",
        code: "forbidden-env-file",
        stack,
        file: "compose.yaml",
        line: i + 1,
        message: "env_file: /run/secrets/locket/... fails at host parse time; mount stack-secrets tmpfs instead.",
      });
    }
    if (/image:\s*\S*:latest\s*$/.test(line)) {
      diagnostics.push({
        severity: "warning",
        code: "unpinned-latest-tag",
        stack,
        file: "compose.yaml",
        line: i + 1,
        message: "Pin explicit semantic image tags instead of :latest.",
      });
    }
  }
}

function lintSidecar(stack: string, dir: string, diagnostics: Diag[]): void {
  const text = readFileSync(join(dir, "sidecar.yaml"), "utf8");
  if (!/locket-shim:infisical-0\.2\.[2-9]/.test(text)) {
    diagnostics.push({
      severity: "error",
      code: "stale-locket-image",
      stack,
      file: "sidecar.yaml",
      message: "sidecar.yaml must reference locket-shim:infisical-0.2.2 (or newer).",
    });
  }
  const lines = text.split(/\r?\n/);
  for (let i = 0; i < lines.length; i++) {
    if (/env_file:\s*\/?run\/secrets\/locket/.test(lines[i])) {
      diagnostics.push({
        severity: "error",
        code: "forbidden-env-file",
        stack,
        file: "sidecar.yaml",
        line: i + 1,
        message: "sidecar.yaml must not declare host-parsed env_file: /run/secrets/locket/...",
      });
    }
  }
}

function lintSecretsEnv(stack: string, dir: string, diagnostics: Diag[]): void {
  const text = readFileSync(join(dir, "secrets.env"), "utf8");
  const lines = text.split(/\r?\n/);
  let count = 0;
  for (let i = 0; i < lines.length; i++) {
    const trimmed = lines[i].trim();
    if (!trimmed || trimmed.startsWith("#")) continue;
    const eqIdx = trimmed.indexOf("=");
    if (eqIdx < 0) continue;
    const key = trimmed.slice(0, eqIdx).trim();
    const value = trimmed.slice(eqIdx + 1).trim();
    count++;
    if (!/^infisical:\/\/dev-baile\/[A-Za-z0-9_.\-/]+$/.test(value)) {
      diagnostics.push({
        severity: "error",
        code: "invalid-secret-uri",
        stack,
        file: "secrets.env",
        line: i + 1,
        message: `${key}: value must be a canonical infisical://dev-baile/<path>/<key> URI.`,
      });
    }
  }
  if (count === 0) {
    diagnostics.push({
      severity: "warning",
      code: "empty-secrets-env",
      stack,
      file: "secrets.env",
      message: "secrets.env declares zero Infisical secret URIs.",
    });
  }
}

function lintBlueprint(stack: string, dir: string, diagnostics: Diag[]): void {
  const text = readFileSync(join(dir, "blueprint.yaml"), "utf8");
  if (!/^private-resources:/m.test(text) && !/^public-resources:/m.test(text)) {
    diagnostics.push({
      severity: "error",
      code: "invalid-blueprint-root",
      stack,
      file: "blueprint.yaml",
      message: "blueprint.yaml must declare Pangolin EE private-resources: or public-resources:.",
    });
  }
  if (!/^\s*sites:/m.test(text)) {
    diagnostics.push({
      severity: "error",
      code: "missing-blueprint-sites",
      stack,
      file: "blueprint.yaml",
      message: "blueprint.yaml must declare sites: with flat site niceId placeholders.",
    });
  }
}

function lintPangolin(stack: string, dir: string, diagnostics: Diag[]): void {
  const text = readFileSync(join(dir, "pangolin.yaml"), "utf8");
  const lines = text.split(/\r?\n/);
  for (let i = 0; i < lines.length; i++) {
    if (/roles\[0\]:\s*[^[]/.test(lines[i]) || /@file/.test(lines[i])) {
      diagnostics.push({
        severity: "error",
        code: "middleware-in-roles",
        stack,
        file: "pangolin.yaml",
        line: i + 1,
        message: "Do not place Traefik @file middleware names inside Pangolin RBAC roles.",
      });
    }
  }
}

function main(): number {
  const args = process.argv.slice(2);
  let asJson = false;
  let single: string | null = null;
  for (const arg of args) {
    if (arg === "--json") asJson = true;
    else if (!arg.startsWith("--")) single = arg;
  }

  const diagnostics: Diag[] = [];
  const stackDirs: string[] = [];
  if (single) {
    stackDirs.push(join(STACKS_DIR, single));
  } else {
    for (const d of walkStacks(STACKS_DIR)) stackDirs.push(d);
  }

  for (const dir of stackDirs) {
    const stack = relative(STACKS_DIR, dir);
    if (checkRequiredFiles(stack, dir, diagnostics)) {
      checkNoNestedPlaceholders(stack, dir, diagnostics);
      lintCompose(stack, dir, diagnostics);
      lintSidecar(stack, dir, diagnostics);
      lintSecretsEnv(stack, dir, diagnostics);
      lintBlueprint(stack, dir, diagnostics);
      lintPangolin(stack, dir, diagnostics);
    }
  }

  const errors = diagnostics.filter((d) => d.severity === "error");
  const warnings = diagnostics.filter((d) => d.severity === "warning");

  if (asJson) {
    console.log(
      JSON.stringify(
        { stackCount: stackDirs.length, errors: errors.length, warnings: warnings.length, diagnostics },
        null,
        2,
      ),
    );
  } else {
    console.log(`hmgcc-stack-lint: ${stackDirs.length} stacks, ${errors.length} errors, ${warnings.length} warnings`);
    for (const d of diagnostics) {
      const loc = `${d.stack}/${d.file}${d.line ? `:${d.line}` : ""}`;
      console.log(`  [${d.severity}:${d.code}]  ${loc}  ${d.message}`);
    }
  }
  return errors.length === 0 && warnings.length === 0 ? 0 : 1;
}

process.exit(main());
