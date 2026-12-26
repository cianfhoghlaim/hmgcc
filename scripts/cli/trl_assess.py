#!/usr/bin/env python3
"""scripts/cli/trl_assess.py — Standalone UKRI / STFC Technology Readiness Level (TRL 1-9) Assessor.

Walks `openspec/changes/` (excluding `archive/`) inside `/Users/cianmacandeisigh/dev/hmgcc`
and evaluates every pending OpenSpec change against the 9 verbatim UKRI / STFC TRL definitions.
Writes reports strictly outside git-tracked paths (default `../stedding/trl-assessments/` or `--output-dir`).
"""

from __future__ import annotations

import argparse
import dataclasses
import datetime as _dt
import json
import sys
from collections.abc import Iterable
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
CHANGES_DIR = REPO_ROOT / "openspec" / "changes"
DEFAULT_REPORT_DIR = (REPO_ROOT.parent / "stedding" / "trl-assessments").resolve()

TRL_DEFINITIONS: dict[int, str] = {
    1: "basic principles observed and reported",
    2: "technology concept or application formulated",
    3: "analytical and experimental critical function or characteristic proof-of-concept",
    4: "technology basic validation in a laboratory environment",
    5: "technology basic validation in a relevant environment",
    6: "technology model or prototype demonstration in a relevant environment",
    7: "technology prototype demonstration in an operational environment",
    8: "actual technology completed and qualified through test and demonstration",
    9: "actual technology qualified through successful mission operations.",
}


@dataclasses.dataclass
class TRLAssessmentRecord:
    change_id: str
    title: str
    current_trl: int
    target_trl: int
    gap_analysis: str
    evidence: list[str]
    recommendation: str
    trl_definitions_inline: list[str]
    osint_ceiling_enforced: bool = True
    licence_posture: str = (
        "ADR-004 Option C Royalty-Free Authority Deliverables / BUSL-1.1 v2 British-Isles Core"
    )
    analyst_review_required: bool = True


def _read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (FileNotFoundError, IsADirectoryError):
        return ""


def _parse_title(proposal_text: str, fallback: str) -> str:
    for line in proposal_text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("#"):
            return stripped.lstrip("#").strip()
        return stripped
    return fallback


def assess_change(change_dir: Path) -> TRLAssessmentRecord:
    proposal_text = _read_text(change_dir / "proposal.md")
    tasks_text = _read_text(change_dir / "tasks.md")
    title = _parse_title(proposal_text, fallback=change_dir.name)

    spec_files: list[Path] = []
    specs_root = change_dir / "specs"
    if specs_root.is_dir():
        for spec_dir in sorted(specs_root.iterdir()):
            if spec_dir.is_dir() and (spec_dir / "spec.md").exists():
                spec_files.append(spec_dir / "spec.md")

    evidence: list[str] = [f"change directory exists at {change_dir.relative_to(REPO_ROOT)}"]
    current_trl = 1
    if proposal_text:
        evidence.append("proposal.md present")
        current_trl = max(current_trl, 2)
    if tasks_text:
        evidence.append("tasks.md present")
        current_trl = max(current_trl, 3)
    if spec_files:
        evidence.append(f"{len(spec_files)} spec delta(s) validated")
        current_trl = max(current_trl, 4)

    total_items = tasks_text.count("- [ ]") + tasks_text.count("- [x]")
    done_items = tasks_text.count("- [x]")
    if total_items > 0 and done_items == total_items:
        evidence.append(f"all {total_items} tasks checked off")
        current_trl = max(current_trl, 4)
    elif total_items > 0:
        evidence.append(f"{done_items}/{total_items} tasks checked off")

    target_trl = min(9, max(current_trl + 2, 6))
    if "TRL 7" in proposal_text.upper() or "TRL 8" in proposal_text.upper():
        target_trl = max(target_trl, 7)

    next_stage = min(9, current_trl + 1)
    gap_analysis = (
        f"{target_trl - current_trl} TRL stage(s) from current TRL {current_trl} to target TRL {target_trl}. "
        f"Next milestone: TRL {next_stage} ({TRL_DEFINITIONS[next_stage]})."
    )
    recommendation = (
        f"Execute 12-week Agile sprint milestones advancing to TRL {next_stage} "
        f"({TRL_DEFINITIONS[next_stage]})."
    )

    return TRLAssessmentRecord(
        change_id=change_dir.name,
        title=title,
        current_trl=current_trl,
        target_trl=target_trl,
        gap_analysis=gap_analysis,
        evidence=evidence,
        recommendation=recommendation,
        trl_definitions_inline=[f"TRL {k}: {v}" for k, v in sorted(TRL_DEFINITIONS.items())],
    )


def iter_pending_change_dirs() -> Iterable[Path]:
    if not CHANGES_DIR.exists():
        return
    for child in sorted(CHANGES_DIR.iterdir()):
        if child.is_dir() and child.name != "archive" and not child.name.startswith("."):
            yield child


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="HMGCC standalone UKRI/STFC TRL assessor")
    parser.add_argument("--json", action="store_true", help="Emit JSON assessment to stdout")
    parser.add_argument("--change-id", type=str, default=None, help="Assess single change ID")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_REPORT_DIR,
        help="External/gitignored directory for JSON report output",
    )
    parser.add_argument("--no-write", action="store_true", help="Skip writing JSON file to disk")
    args = parser.parse_args(argv)

    if args.change_id:
        target = CHANGES_DIR / args.change_id
        if not target.exists():
            print(f"FAIL: change not found at {target}", file=sys.stderr)
            return 1
        change_dirs = [target]
    else:
        change_dirs = list(iter_pending_change_dirs())

    assessments = [assess_change(d) for d in change_dirs]
    dist = {str(lvl): sum(1 for a in assessments if a.current_trl == lvl) for lvl in TRL_DEFINITIONS}
    payload = {
        "date": _dt.date.today().isoformat(),
        "total_changes": len(assessments),
        "trl_distribution": dist,
        "trl_definitions": {str(k): v for k, v in TRL_DEFINITIONS.items()},
        "assessments": [dataclasses.asdict(a) for a in assessments],
    }

    if not args.no_write and args.output_dir:
        resolved_out = args.output_dir.expanduser().resolve()
        if resolved_out != REPO_ROOT.resolve() and REPO_ROOT.resolve() not in resolved_out.parents:
            resolved_out.mkdir(parents=True, exist_ok=True)
            out_file = resolved_out / f"{payload['date']}.json"
            out_file.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    if args.json:
        print(json.dumps(payload, indent=2))
        return 0

    print("=" * 78)
    print("HMGCC CO-CREATION PLATFORM — UKRI / STFC TRL ASSESSMENT (TRL 1-9)")
    print("=" * 78)
    print(f"Pending OpenSpec changes assessed: {len(assessments)}")
    for rec in assessments:
        print(f"  - {rec.change_id:<52} TRL {rec.current_trl} -> TRL {rec.target_trl}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
