#!/usr/bin/env python3
"""Scaffold a per-product GTM Agency workspace with phase directories, templates, and state.json."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

PHASE_DIRS = [
    "01-foundation",
    "02-creative",
    "03-channel",
    "04-engineering",
    "05-sales",
    "06-revops",
]

TEMPLATE_MAP = {
    "product-dossier.template.md": "01-foundation/product-dossier.md",
    "play-card.template.md": "01-foundation/play-card.md",
    "manifesto.template.md": "01-foundation/manifesto.md",
    "hook-cram-session.template.md": "02-creative/hook-cram-session.md",
    "channel-plan.template.md": "03-channel/channel-plan.md",
    "discovery-playbook.template.md": "05-sales/discovery-playbook.md",
    "rome-plan.template.md": "06-revops/rome-plan.md",
    "tooling-inventory.template.md": "tooling-inventory.md",
}


def slugify(name: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", name.strip().lower()).strip("-")
    if not slug:
        raise ValueError("Product name must contain at least one alphanumeric character.")
    return slug


def init_workspace(product_name: str, root: Path, force: bool = False) -> dict:
    slug = slugify(product_name)
    workspace_dir = root / slug
    resources_dir = Path(__file__).resolve().parent.parent / "resources"
    today = dt.date.today().isoformat()

    created_files: list[str] = []
    skipped_files: list[str] = []

    for sub in PHASE_DIRS:
        (workspace_dir / sub).mkdir(parents=True, exist_ok=True)

    for tmpl_name, rel_dest in TEMPLATE_MAP.items():
        src = resources_dir / tmpl_name
        dest = workspace_dir / rel_dest
        if dest.exists() and not force:
            skipped_files.append(rel_dest)
            continue
        if not src.exists():
            raise FileNotFoundError(f"Missing template: {src}")
        content = src.read_text(encoding="utf-8")
        content = content.replace("{{PRODUCT_NAME}}", product_name).replace("{{DATE}}", today)
        dest.write_text(content, encoding="utf-8")
        created_files.append(rel_dest)

    state_path = workspace_dir / "state.json"
    if not state_path.exists() or force:
        state = {
            "product_name": product_name,
            "product_slug": slug,
            "created_at": today,
            "current_phase": 1,
            "gates": {
                "phase_1_foundation": "pending",
                "phase_2_machine_build": "pending",
                "phase_3_broadway_show": "pending",
                "phase_4_optimize_expand": "pending",
            },
            "active_channel": None,
            "founder_play_card_approved": False,
        }
        state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
        created_files.append("state.json")
    else:
        skipped_files.append("state.json")

    return {
        "status": "ok",
        "product_name": product_name,
        "product_slug": slug,
        "workspace_path": str(workspace_dir),
        "created_files": created_files,
        "skipped_files": skipped_files,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Initialize a 0-to-1,000 GTM product workspace.")
    parser.add_argument("--product", required=True, help="Human-readable product name.")
    parser.add_argument("--root", default="gtm-workspace", help="Root folder for client workspaces.")
    parser.add_argument("--force", action="store_true", help="Overwrite existing templates and state.json.")
    args = parser.parse_args(argv)

    result = init_workspace(args.product, Path(args.root), force=args.force)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
