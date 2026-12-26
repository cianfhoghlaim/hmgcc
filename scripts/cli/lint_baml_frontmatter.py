#!/usr/bin/env python3
"""scripts/cli/lint_baml_frontmatter.py — Standalone HMGCC BAML schema frontmatter & client lint.

Enforces:
  1. NO `__all__ = [...]` at the top level (Python idiom, invalid in BAML).
  2. NO `client "openai/..."` or string-literal model clients in function bodies
     (must use named clients such as `Primary` / `AirGapLocal` from `baml_src/clients.baml`).
  3. NO multi-space alignment in class field declarations before `@description`.
  4. NO inline string-literal unions in class field declarations (use named `enum`).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
BAML_SRC = REPO_ROOT / "baml_src"

RE_TOP_LEVEL_ALL = re.compile(r"^__all__\s*=\s*\[[^\]]*\]", re.MULTILINE)
RE_STRING_LITERAL_CLIENT = re.compile(
    r'^\s*client\s+"(?:openai|anthropic|minimax|gemini|gpt-4|gpt-3\.5|claude|unsloth|gemma)[^"]*"',
    re.MULTILINE,
)
RE_CLASS_FIELD_MULTI_SPACE = re.compile(
    r"^\s+[A-Za-z_][A-Za-z0-9_]*\s+\S*\s{2,}\s*@description",
    re.MULTILINE,
)
RE_INLINE_STRING_UNION = re.compile(
    r'^\s+[A-Za-z_][A-Za-z0-9_]*\s+"[^"]+"\s*\|',
    re.MULTILINE,
)


def lint_file(path: Path) -> list[str]:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return [f"  {path}: cannot read ({exc})"]

    violations: list[str] = []
    for m in RE_TOP_LEVEL_ALL.finditer(text):
        line_no = text[: m.start()].count("\n") + 1
        violations.append(f"  {path}:{line_no}: top-level `__all__` is invalid in BAML")

    for m in RE_STRING_LITERAL_CLIENT.finditer(text):
        line_no = text[: m.start()].count("\n") + 1
        snippet = m.group(0).strip()
        violations.append(
            f"  {path}:{line_no}: string-literal client `{snippet[:80]}` forbidden; use named client from clients.baml"
        )

    for m in RE_CLASS_FIELD_MULTI_SPACE.finditer(text):
        line_no = text[: m.start()].count("\n") + 1
        violations.append(
            f"  {path}:{line_no}: multi-space alignment in class field before @description"
        )

    for m in RE_INLINE_STRING_UNION.finditer(text):
        line_no = text[: m.start()].count("\n") + 1
        violations.append(
            f"  {path}:{line_no}: inline string-literal union as class field type; use a named enum"
        )

    return violations


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="HMGCC BAML frontmatter & named-client linter")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as errors")
    parser.add_argument("--limit", type=int, default=0, help="Limit to first N files (0 = all)")
    parser.add_argument("--root", type=Path, default=BAML_SRC, help="BAML root directory")
    args = parser.parse_args(argv)

    if not args.root.exists():
        print(f"FAIL: BAML directory not found at {args.root}", file=sys.stderr)
        return 1

    files = sorted(args.root.rglob("*.baml"))
    if args.limit > 0:
        files = files[: args.limit]

    all_violations: list[str] = []
    files_with_violations = 0
    for f in files:
        v = lint_file(f)
        if v:
            files_with_violations += 1
            all_violations.extend(v)

    print(
        f"=== HMGCC BAML frontmatter lint: checked {len(files)} files, "
        f"{files_with_violations} with violations ==="
    )
    for line in all_violations:
        print(line)
    if all_violations:
        print(f"\nFAILED: {len(all_violations)} violation(s) in {files_with_violations} file(s)")
        return 1
    print("\nOK: 0 violations")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
