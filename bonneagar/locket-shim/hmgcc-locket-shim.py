#!/usr/bin/env python3
"""hmgcc-locket-shim.py — v0.2.2.

Non-root Infisical v0.161+ camelCase secret hydration sidecar with offline
air-gap fallback (`LOCKET_ALLOW_OFFLINE=true`) and read-only healthcheck.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

UNWRAPPED_RE = re.compile(
    r"infisical://(?P<workspace>[A-Za-z0-9_\-]+)/(?P<rest>[A-Za-z0-9_.\-/]+)"
)
JINJA_BASIC_RE = re.compile(
    r"\{\{\s*infisical://(?P<workspace>[A-Za-z0-9_\-]*)/(?P<rest>[A-Za-z0-9_.\-/]+)(?:\?(?P<q>[^}\s]+))?\s*\}\}"
)


def parse_refs(template: str) -> list[tuple[str, dict[str, str]]]:
    out: list[tuple[str, dict[str, str]]] = []
    seen_spans: list[tuple[int, int]] = []
    for m in JINJA_BASIC_RE.finditer(template):
        seen_spans.append(m.span())
        workspace = m.group("workspace") or ""
        rest = m.group("rest").strip("/")
        q = dict(urllib.parse.parse_qsl(m.group("q") or "", keep_blank_values=True))
        if "/" in rest:
            path, key = rest.rsplit("/", 1)
            q.setdefault("path", "/" + path)
        else:
            key = rest
        q.setdefault("workspace", workspace)
        out.append((key, q))
    for m in UNWRAPPED_RE.finditer(template):
        span = m.span()
        if any(s <= span[0] and span[1] <= e for s, e in seen_spans):
            continue
        workspace = m.group("workspace")
        rest = m.group("rest").strip("/")
        if "/" in rest:
            path, key = rest.rsplit("/", 1)
            path_val = "/" + path
        else:
            path_val = ""
            key = rest
        out.append((key, {"workspace": workspace, "path": path_val, "rest": rest}))
    return out


def login_infisical(*, infisical_url: str, client_id: str, client_secret: str) -> str | None:
    if not client_id or not client_secret:
        return None
    base = infisical_url.rstrip("/")
    req = urllib.request.Request(
        f"{base}/api/v1/auth/universal-auth/login",
        data=json.dumps({"clientId": client_id, "clientSecret": client_secret}).encode(),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            return json.load(resp).get("accessToken")
    except Exception as exc:
        print(f"  [locket-shim] warn: Universal Auth login failed ({base}): {exc}", file=sys.stderr)
        return None


def fetch_secret(
    *,
    infisical_url: str,
    access_token: str,
    project_id: str,
    environment: str,
    secret_key: str,
    secret_path: str,
    secret_type: str = "shared",
) -> str | None:
    base = infisical_url.rstrip("/")
    qs = urllib.parse.urlencode(
        {
            "projectId": project_id,
            "environment": environment,
            "secretPath": secret_path,
            "type": secret_type,
            "expandSecretReferences": "true",
            "includeImports": "true",
        }
    )
    req = urllib.request.Request(
        f"{base}/api/v4/secrets/{urllib.parse.quote(secret_key, safe='')}?{qs}",
        headers={"Authorization": f"Bearer {access_token}"},
    )
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            return json.load(resp).get("secret", {}).get("secretValue")
    except urllib.error.HTTPError as exc:
        if exc.code != 404:
            print(f"  [locket-shim] warn: GET {secret_path}/{secret_key} -> {exc.code}", file=sys.stderr)
        return None
    except Exception as exc:
        print(f"  [locket-shim] warn: GET {secret_path}/{secret_key} -> {exc}", file=sys.stderr)
        return None


def render(template: str, secrets: dict[str, str], allow_empty_fallback: bool) -> str:
    def lookup(key: str, raw: str) -> str:
        if key in secrets:
            return secrets[key]
        return "" if allow_empty_fallback else f"# locket-shim: unresolved {raw}"

    rendered = JINJA_BASIC_RE.sub(
        lambda m: lookup(m.group("rest").strip("/").rsplit("/", 1)[-1], m.group(0)),
        template,
    )
    return UNWRAPPED_RE.sub(
        lambda m: lookup(m.group("rest").strip("/").rsplit("/", 1)[-1], m.group(0)),
        rendered,
    )


def write_atomic(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=str(path.parent))
    os.close(fd)
    tmp = Path(tmp_name)
    tmp.write_text(content)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


def read_client_secret(spec: str) -> str:
    if not spec:
        return ""
    path_str = spec[5:] if spec.startswith("file:") else spec
    p = Path(path_str)
    if p.is_file():
        raw = p.read_text().strip()
        for line in raw.splitlines():
            if line.startswith("INFISICAL_CLIENT_SECRET="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
        return raw
    if not spec.startswith("file:") and not spec.startswith("/"):
        return spec.strip()
    return ""


def load_fallback_map(fallback_file: str) -> dict[str, str]:
    out: dict[str, str] = {}
    if not fallback_file or fallback_file == "/dev/null":
        return out
    fp = Path(fallback_file)
    if fp.is_file():
        for line in fp.read_text().splitlines():
            s = line.strip()
            if not s or s.startswith("#") or "=" not in s:
                continue
            k, _, v = s.partition("=")
            val = v.strip().strip('"').strip("'")
            out[k.strip()] = val
            out[k.strip().lower()] = val
    return out


def process_once(args: argparse.Namespace, src_file: Path, dst_dir: Path) -> None:
    template = src_file.read_text()
    refs = parse_refs(template)
    out_file = dst_dir / src_file.name
    if not refs:
        write_atomic(out_file, template)
        return
    client_secret = read_client_secret(args.client_secret_spec)
    fallback = load_fallback_map(args.fallback_file)
    access_token = (
        login_infisical(
            infisical_url=args.infisical_url,
            client_id=args.client_id,
            client_secret=client_secret,
        )
        if args.client_id and client_secret and args.project_id
        else None
    )
    secrets: dict[str, str] = {}
    for key, opts in refs:
        secret_path = opts.get("path") or args.default_path
        env = opts.get("env", args.environment)
        proj = opts.get("project_id", args.project_id)
        val = (
            fetch_secret(
                infisical_url=args.infisical_url,
                access_token=access_token,
                project_id=proj,
                environment=env,
                secret_key=key,
                secret_path=secret_path,
            )
            if access_token and proj
            else None
        )
        if val is not None:
            secrets[key] = val
        elif key in fallback:
            secrets[key] = fallback[key]
    write_atomic(out_file, render(template, secrets, allow_empty_fallback=args.allow_offline))


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="HMGCC Locket Shim v0.2.2")
    p.add_argument("subcommand", nargs="?", choices=("healthcheck", "run", None), default=None)
    p.add_argument("--infisical-url", default=os.environ.get("INFISICAL_URL", "http://host.docker.internal:8081"))
    p.add_argument("--client-id", dest="client_id", default=os.environ.get("INFISICAL_CLIENT_ID", ""))
    p.add_argument(
        "--client-secret-file",
        dest="client_secret_spec",
        default=os.environ.get("LOCKET_CLIENT_SECRET_FILE", "file:/run/secrets/infisical_secret"),
    )
    p.add_argument("--project-id", dest="project_id", default=os.environ.get("INFISICAL_DEFAULT_PROJECT_ID", ""))
    p.add_argument("--environment", default=os.environ.get("INFISICAL_DEFAULT_ENVIRONMENT", "dev"))
    p.add_argument("--default-path", default=os.environ.get("INFISICAL_DEFAULT_PATH", "/"))
    p.add_argument("--src", default=os.environ.get("LOCKET_SRC", "/templates/secrets.env"))
    p.add_argument("--dst", default=os.environ.get("LOCKET_DST", "/run/secrets/locket"))
    p.add_argument("--mode", choices=("one-shot", "oneshot", "once", "watch"), default=os.environ.get("LOCKET_MODE", "watch"))
    p.add_argument("--debounce", type=float, default=float(os.environ.get("LOCKET_DEBOUNCE", "2")))
    p.add_argument("--fallback-file", default=os.environ.get("LOCKET_FALLBACK_FILE", "/run/secrets/locket/env-fallback.env"))
    p.add_argument(
        "--allow-offline",
        action="store_true",
        default=os.environ.get("LOCKET_ALLOW_OFFLINE", "true").lower() in ("1", "true", "yes"),
    )
    args, _ = p.parse_known_args(argv)
    dst = Path(args.dst)
    if args.subcommand == "healthcheck":
        return 0 if (dst / "secrets.env").exists() or list(dst.glob("*.env")) else 1
    src = Path(args.src)
    files = sorted(src.glob("*.env")) if src.is_dir() else [src]
    if args.mode in ("one-shot", "oneshot", "once"):
        for f in files:
            if f.exists():
                process_once(args, f, dst)
        return 0
    last_mtime: dict[Path, float] = {}
    while True:
        for f in (sorted(src.glob("*.env")) if src.is_dir() else [src]):
            try:
                mtime = f.stat().st_mtime
            except FileNotFoundError:
                continue
            if last_mtime.get(f) != mtime:
                last_mtime[f] = mtime
                process_once(args, f, dst)
        time.sleep(args.debounce)


if __name__ == "__main__":
    sys.exit(main())
