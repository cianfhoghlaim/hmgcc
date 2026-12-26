#!/usr/bin/env python3
"""scripts/cli/lint_license.py — Standalone OSINT allowlist & British Isles public-sector URL linter.

AST-scans `dlt_sources/**` and `agents/**` inside the standalone HMGCC repository
for `@dlt.source`, `@dlt.resource`, and ADK `Agent` / `LlmAgent` modules containing
HTTP(S) string literals, verifying every scrape/source URL is either:
  1. Hosted on an official British Isles public-sector / UK academic co-creation domain
     (`.gov.uk`, `.mod.uk`, `.police.uk`, `.parliament.uk`, `.cranfield.ac.uk`, `.ukri.org`,
      `.gov.ie`, `.gov.je`, `.gov.gg`, `.gov.im`, etc.),
  2. Explicitly registered in `dlt_sources/**/osint_allowlist.yaml`, or
  3. A local loopback / internal container service endpoint (`localhost`, `127.0.0.1`,
     `bailo`, `gaffer`, `stroom`, `cyberchef`, `unsloth`, `litellm`, `*.hmgcc.internal`).
"""

from __future__ import annotations

import argparse
import ast
import sys
from collections.abc import Iterable
from pathlib import Path
from urllib.parse import urlparse

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
DLT_DIR = REPO_ROOT / "dlt_sources"
AGENTS_DIR = REPO_ROOT / "agents"

BRITISH_ISLES_DOMAINS: frozenset[str] = frozenset(
    {
        "gov.uk",
        "hmgcc.gov.uk",
        "ncsc.gov.uk",
        "gchq.gov.uk",
        "sis.gov.uk",
        "mi5.gov.uk",
        "mod.uk",
        "police.uk",
        "parliament.uk",
        "judiciary.uk",
        "nhs.uk",
        "ons.gov.uk",
        "hmrc.gov.uk",
        "ico.org.uk",
        "ipco.org.uk",
        "investigatorypowerstribunal.org.uk",
        "ukri.org",
        "cranfield.ac.uk",
        "nationalarchives.gov.uk",
        "niassembly.gov.uk",
        "parliament.scot",
        "senedd.wales",
        "gov.scot",
        "gov.wales",
        "gov.je",
        "gov.gg",
        "gov.im",
        "gov.ie",
        "garda.ie",
        "defenceforces.ie",
        "military.ie",
        "courts.ie",
        "irishstatutebook.ie",
        "cso.ie",
        "rsa.ie",
        "oireachtas.ie",
    }
)

INTERNAL_SERVICE_HOSTS: frozenset[str] = frozenset(
    {
        "localhost",
        "127.0.0.1",
        "::1",
        "bailo",
        "gaffer",
        "stroom",
        "cyberchef",
        "litellm",
        "langfuse",
        "langfuse-web",
        "unsloth",
        "hmgcc-gemma-unsloth",
        "hmgcc-telemetry-sink",
        "lakehouse-garage",
    }
)

PROVENANCE_DOC_PREFIXES: tuple[str, ...] = (
    "https://docs.google.com/document/d/",
    "https://github.com/gchq/",
    "https://github.com/mi6/",
    "https://github.com/ukncsc/",
)


def discover_allowlist_files() -> list[Path]:
    if not DLT_DIR.exists():
        return []
    return sorted(DLT_DIR.rglob("osint_allowlist.yaml"))


def load_allowlist() -> set[str]:
    urls: set[str] = set()
    for path in discover_allowlist_files():
        for doc in yaml.safe_load_all(path.read_text(encoding="utf-8")):
            if doc is None:
                continue
            if isinstance(doc, list):
                for entry in doc:
                    if isinstance(entry, dict):
                        u = entry.get("url") or entry.get("source_url")
                        if u:
                            urls.add(str(u))
                    elif isinstance(entry, str):
                        urls.add(entry)
            elif isinstance(doc, dict):
                for key in ("entries", "allowed_urls", "sources"):
                    items = doc.get(key, [])
                    if isinstance(items, list):
                        for entry in items:
                            if isinstance(entry, dict):
                                u = entry.get("url") or entry.get("source_url")
                                if u:
                                    urls.add(str(u))
                            elif isinstance(entry, str):
                                urls.add(entry)
                for dom in doc.get("allowed_domains", []):
                    if isinstance(dom, str):
                        urls.add(dom)
    return urls


def is_british_isles_url(url: str) -> bool:
    host = (urlparse(url).hostname or "").lower()
    if not host:
        return False
    return any(host == d or host.endswith(f".{d}") for d in BRITISH_ISLES_DOMAINS)


def is_allowed_internal_or_provenance_url(url: str) -> bool:
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    if parsed.scheme in {"http", "https"} and (
        host in INTERNAL_SERVICE_HOSTS or host.endswith(".hmgcc.internal")
    ):
        return True
    return any(url.startswith(prefix) for prefix in PROVENANCE_DOC_PREFIXES)


def has_dlt_or_adk_decorator(tree: ast.AST) -> bool:
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            for dec in node.decorator_list:
                if isinstance(dec, ast.Attribute) and dec.attr in {"source", "resource"}:
                    return True
                if (
                    isinstance(dec, ast.Call)
                    and isinstance(dec.func, ast.Attribute)
                    and dec.func.attr in {"source", "resource"}
                ):
                    return True
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id in {"root_agent", "LlmAgent", "Agent"}
        ):
            return True
    return False


def extract_urls_from_ast(tree: ast.AST) -> Iterable[tuple[str, int]]:
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Constant)
            and isinstance(node.value, str)
            and node.value.startswith(("http://", "https://"))
        ):
            yield node.value, node.lineno


def lint_file(py_path: Path, allowlist: set[str]) -> list[str]:
    try:
        tree = ast.parse(py_path.read_text(encoding="utf-8"))
    except SyntaxError as exc:
        return [f"{py_path}:{exc.lineno}: syntax error: {exc.msg}"]

    if not has_dlt_or_adk_decorator(tree):
        return []

    violations: list[str] = []
    for url, lineno in extract_urls_from_ast(tree):
        host = (urlparse(url).hostname or "").lower()
        host_allowlisted = any(
            host == item or host.endswith(f".{item}")
            for item in allowlist
            if "://" not in item
        )
        if (
            not is_british_isles_url(url)
            and url not in allowlist
            and not host_allowlisted
            and not is_allowed_internal_or_provenance_url(url)
        ):
            violations.append(
                f"{py_path}:{lineno}: URL not in OSINT allowlist and not a British Isles body: {url}"
            )
    return violations


def walk_python_files(roots: Iterable[Path]) -> list[Path]:
    found: list[Path] = []
    for root in roots:
        if root.exists():
            found.extend(sorted(root.rglob("*.py")))
    return found


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="HMGCC standalone OSINT allowlist & URL linter")
    parser.add_argument("--strict", action="store_true", help="Exit 1 on any violation")
    parser.parse_args(argv)

    allowlist = load_allowlist()
    files = walk_python_files([DLT_DIR, AGENTS_DIR])

    violations: list[str] = []
    for py_path in files:
        violations.extend(lint_file(py_path, allowlist))

    if violations:
        for v in violations:
            print(f"FAIL: {v}", file=sys.stderr)
        print(f"\n{len(violations)} violation(s) across {len(files)} file(s)", file=sys.stderr)
        return 1

    print(
        f"OK: {len(files)} file(s) scanned; "
        f"{len(allowlist)} allowlist entries; 0 violations"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
