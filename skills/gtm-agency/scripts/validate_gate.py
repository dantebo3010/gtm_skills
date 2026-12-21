#!/usr/bin/env python3
"""Validate Phase 1, 2, or 3 completion gates in a client's GTM workspace."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

PLACEHOLDER_RE = re.compile(r"\[TBD[^\]]*\]|\{\{[A-Z0-9_]+\}\}")

PHASE_REQUIREMENTS = {
    1: [
        "01-foundation/product-dossier.md",
        "01-foundation/play-card.md",
        "01-foundation/manifesto.md",
        "06-revops/rome-plan.md",
    ],
    2: [
        "02-creative/hook-cram-session.md",
        "04-engineering/company-universe.csv",
    ],
    3: [
        "03-channel/channel-plan.md",
        "05-sales/discovery-playbook.md",
    ],
}


def validate_phase(workspace: Path, phase: int) -> dict:
    if phase not in PHASE_REQUIREMENTS:
        raise ValueError(f"Unsupported phase: {phase}. Choose 1, 2, or 3.")

    issues: list[str] = []
    checked: list[str] = []

    for rel_path in PHASE_REQUIREMENTS[phase]:
        full_path = workspace / rel_path
        checked.append(rel_path)
        if not full_path.exists():
            issues.append(f"Missing required artifact: {rel_path}")
            continue

        content = full_path.read_text(encoding="utf-8")
        if rel_path.endswith(".md"):
            matches = PLACEHOLDER_RE.findall(content)
            if matches:
                issues.append(
                    f"Unfilled placeholders in {rel_path}: {len(matches)} remaining (e.g., {matches[0]})."
                )
        elif rel_path.endswith(".csv"):
            lines = [ln for ln in content.splitlines() if ln.strip()]
            if len(lines) < 2:
                issues.append(f"{rel_path} has header only — add researched target accounts.")

    if phase == 1:
        play_card = workspace / "01-foundation/play-card.md"
        if play_card.exists() and "[PENDING]" in play_card.read_text(encoding="utf-8"):
            issues.append("01-foundation/play-card.md still shows Founder Sign-Off: [PENDING].")

    passed = len(issues) == 0
    return {
        "workspace": str(workspace),
        "phase": phase,
        "passed": passed,
        "checked_files": checked,
        "issues": issues,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate GTM Agency phase gate requirements.")
    parser.add_argument("--workspace", required=True, help="Path to gtm-workspace/<product-slug>.")
    parser.add_argument("--phase", type=int, required=True, choices=[1, 2, 3])
    args = parser.parse_args(argv)

    result = validate_phase(Path(args.workspace), args.phase)
    print(json.dumps(result, indent=2))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
