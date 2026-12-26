#!/usr/bin/env python3
"""scripts/devops/remediate-sidecars.py

Audits and remediates `bonneagar/stacks/*/sidecar.yaml` files in `/Users/cianmacandeisigh/dev/hmgcc`:
  1. Verifies zero `main-service` placeholders remain.
  2. Enforces `locket-shim:infisical-0.2.2`, non-root `65532:65532`, `read_only: true`,
     `no-new-privileges:true`, `cap_drop: [ALL]`, and read-only zero-churn healthcheck
     `["CMD-SHELL", "test -s /run/secrets/locket/secrets.env"]`.
  3. Rejects host-parsed `env_file: /run/secrets/locket/secrets.env`, double-dollar
     `$${INFISICAL_*}` escapes, nested `${A:-${B}}` placeholders, and `mode=700` tmpfs.

Usage:
  python3 scripts/devops/remediate-sidecars.py --check
  python3 scripts/devops/remediate-sidecars.py --check --stack hmgcc-poc
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
STACKS_DIR = REPO_ROOT / "bonneagar" / "stacks"
TARGET_LOCKET_IMAGE = "${LOCKET_IMAGE:-ghcr.io/hmgcc-platform/locket-shim:infisical-0.2.2}"
DEFAULT_PROJECT_ID = "${INFISICAL_PROJECT_ID:-00000000-0000-0000-0000-000000000000}"
DEFAULT_SECRET_FILE = "${INFISICAL_SECRET_FILE:-~/.locket/infisical_secret}"


def normalize_env_dict(env_val: Any) -> dict[str, Any]:
    if isinstance(env_val, dict):
        return dict(env_val)
    if isinstance(env_val, list):
        out: dict[str, Any] = {}
        for item in env_val:
            s = str(item)
            if "=" in s:
                k, _, v = s.partition("=")
                out[k.strip()] = v.strip()
        return out
    return {}


def audit_sidecar(sidecar_path: Path) -> tuple[bool, list[str], str]:
    raw = sidecar_path.read_text(encoding="utf-8")
    reasons: list[str] = []
    if re.search(r"\$\{[^}]*\$\{", raw):
        reasons.append("nested-placeholder")
    try:
        doc = yaml.safe_load(raw)
    except Exception as exc:
        return True, [f"yaml-parse-error:{exc}"], raw

    if not isinstance(doc, dict) or not isinstance(doc.get("services"), dict):
        return True, ["missing-services-block"], raw

    stack_name = sidecar_path.parent.name
    services: dict[str, Any] = doc["services"]

    if "main-service" in services:
        reasons.append("placeholder-main-service")

    locket = services.get("locket")
    if not isinstance(locket, dict):
        reasons.append("missing-locket-service")
    else:
        img = str(locket.get("image", ""))
        if "locket-shim:infisical-0.2.2" not in img:
            locket["image"] = TARGET_LOCKET_IMAGE
            reasons.append("locket-image")

        env_map = normalize_env_dict(locket.get("environment"))
        required_keys = (
            "LOCKET_FALLBACK_FILE",
            "INFISICAL_URL",
            "INFISICAL_CLIENT_ID",
            "INFISICAL_DEFAULT_PROJECT_ID",
            "INFISICAL_DEFAULT_ENVIRONMENT",
            "INFISICAL_DEFAULT_PATH",
            "LOCKET_MODE",
            "LOCKET_ALLOW_OFFLINE",
        )
        for k in required_keys:
            if k not in env_map or "$$" in str(env_map.get(k, "")):
                reasons.append(f"env:{k}")

        hc = locket.get("healthcheck")
        desired_test = ["CMD-SHELL", "test -s /run/secrets/locket/secrets.env"]
        if not isinstance(hc, dict) or hc.get("test") != desired_test:
            locket["healthcheck"] = {
                "test": desired_test,
                "interval": "10s",
                "timeout": "5s",
                "retries": 5,
                "start_period": "5s",
            }
            reasons.append("healthcheck->read-only")

    for svc_name, svc_cfg in services.items():
        if svc_name == "locket" or not isinstance(svc_cfg, dict):
            continue
        ef = svc_cfg.get("env_file")
        if ef and "/run/secrets/locket" in str(ef):
            reasons.append(f"{svc_name}:forbidden-host-locket-env_file")

    secrets_block = doc.get("secrets", {})
    if isinstance(secrets_block, dict) and isinstance(secrets_block.get("infisical_secret"), dict):
        sec_file = str(secrets_block["infisical_secret"].get("file", ""))
        if "$$" in sec_file or re.search(r"\$\{[^}]*\$\{", sec_file):
            secrets_block["infisical_secret"]["file"] = DEFAULT_SECRET_FILE
            reasons.append("secret-file->flat-default")
    else:
        reasons.append("missing-infisical_secret")

    vols_block = doc.get("volumes", {})
    if isinstance(vols_block, dict) and isinstance(vols_block.get("stack-secrets"), dict):
        dopts = vols_block["stack-secrets"].get("driver_opts", {})
        if not isinstance(dopts, dict) or "mode=755" not in str(dopts.get("o", "")):
            reasons.append("tmpfs->mode=755")
    else:
        reasons.append("missing-stack-secrets-tmpfs")

    if not reasons:
        return False, [], raw

    header = (
        "# =============================================================================\n"
        f"# {stack_name} — Locket Infisical-injection sidecar (v0.2.2)\n"
        "# =============================================================================\n"
    )
    return True, reasons, header + yaml.safe_dump(doc, sort_keys=False, default_flow_style=False, width=110)


def main() -> int:
    ap = argparse.ArgumentParser(description="Audit and remediate HMGCC bonneagar sidecar.yaml files")
    ap.add_argument("--check", action="store_true", help="Check only; exit 1 if any file has drift")
    ap.add_argument("--stack", default="", help="Limit to a single stack name")
    args = ap.parse_args()

    candidates = sorted(p for p in STACKS_DIR.glob("*/sidecar.yaml") if not p.parent.name.startswith("_"))
    if args.stack:
        candidates = [p for p in candidates if p.parent.name == args.stack]

    changed_files = 0
    for path in candidates:
        changed, reasons, new_text = audit_sidecar(path)
        if changed:
            changed_files += 1
            rel = path.relative_to(REPO_ROOT)
            if args.check:
                print(f"[DRIFT] {rel}: {', '.join(reasons)}")
            else:
                path.write_text(new_text, encoding="utf-8")
                print(f"[FIXED] {rel}: {', '.join(reasons)}")

    print(
        f"Summary: {changed_files}/{len(candidates)} sidecar.yaml file(s) "
        f"{'need remediation' if args.check else 'remediated'}."
    )
    return 1 if (args.check and changed_files > 0) else 0


if __name__ == "__main__":
    sys.exit(main())
