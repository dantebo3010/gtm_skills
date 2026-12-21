#!/usr/bin/env python3
"""Manage Role 4's Company Universe target account database (company-universe.csv)."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

COLUMNS = [
    "account_name",
    "domain",
    "buying_complexity",
    "growth_signal",
    "business_model",
    "workload",
    "traffic_rank",
    "tech_stack",
    "pain_trigger",
    "icp_score",
    "status",
    "notes",
]


def init_db(csv_path: Path, force: bool = False) -> dict:
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    if csv_path.exists() and not force:
        return {"status": "exists", "file": str(csv_path)}
    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=COLUMNS)
        writer.writeheader()
    return {"status": "initialized", "file": str(csv_path), "columns": COLUMNS}


def compute_icp_score(row: dict) -> int:
    score = 0
    if row.get("pain_trigger", "").strip():
        score += 35
    if row.get("growth_signal", "").strip():
        score += 25
    if row.get("buying_complexity", "").strip().lower() in {"smb", "mid-market", "enterprise"}:
        score += 15
    if row.get("tech_stack", "").strip():
        score += 15
    if row.get("traffic_rank", "").strip():
        score += 10
    return min(100, score)


def add_account(csv_path: Path, data: dict) -> dict:
    if not csv_path.exists():
        init_db(csv_path)

    with csv_path.open("r", newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))

    domain_key = data.get("domain", "").strip().lower()
    for existing in rows:
        if domain_key and existing.get("domain", "").strip().lower() == domain_key:
            return {"status": "duplicate", "domain": domain_key}

    row = {col: str(data.get(col, "")).strip() for col in COLUMNS}
    if not row["status"]:
        row["status"] = "researched"
    if not row["icp_score"]:
        row["icp_score"] = str(compute_icp_score(row))

    rows.append(row)
    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    return {"status": "added", "account": row, "total_accounts": len(rows)}


def export_top(csv_path: Path, limit: int = 20, min_score: int = 0) -> dict:
    if not csv_path.exists():
        raise FileNotFoundError(f"Company Universe file not found: {csv_path}")

    with csv_path.open("r", newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))

    scored = []
    for r in rows:
        try:
            score = int(float(r.get("icp_score") or 0))
        except ValueError:
            score = compute_icp_score(r)
        r["icp_score"] = str(score)
        if score >= min_score:
            scored.append((score, r))

    scored.sort(key=lambda pair: pair[0], reverse=True)
    top_rows = [r for _, r in scored[:limit]]
    return {
        "total_accounts": len(rows),
        "matched_accounts": len(scored),
        "returned": len(top_rows),
        "accounts": top_rows,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Company Universe target account database CLI.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init", help="Initialize company-universe.csv.")
    p_init.add_argument("--file", required=True)
    p_init.add_argument("--force", action="store_true")

    p_add = sub.add_parser("add", help="Add a target account row.")
    p_add.add_argument("--file", required=True)
    p_add.add_argument("--account-name", required=True)
    p_add.add_argument("--domain", required=True)
    p_add.add_argument("--buying-complexity", default="")
    p_add.add_argument("--growth-signal", default="")
    p_add.add_argument("--business-model", default="")
    p_add.add_argument("--workload", default="")
    p_add.add_argument("--traffic-rank", default="")
    p_add.add_argument("--tech-stack", default="")
    p_add.add_argument("--pain-trigger", default="")
    p_add.add_argument("--icp-score", default="")
    p_add.add_argument("--status", default="researched")
    p_add.add_argument("--notes", default="")

    p_top = sub.add_parser("export-top", help="Export highest-scoring target accounts.")
    p_top.add_argument("--file", required=True)
    p_top.add_argument("--limit", type=int, default=20)
    p_top.add_argument("--min-score", type=int, default=0)

    args = parser.parse_args(argv)

    if args.cmd == "init":
        out = init_db(Path(args.file), force=args.force)
    elif args.cmd == "add":
        out = add_account(
            Path(args.file),
            {
                "account_name": args.account_name,
                "domain": args.domain,
                "buying_complexity": args.buying_complexity,
                "growth_signal": args.growth_signal,
                "business_model": args.business_model,
                "workload": args.workload,
                "traffic_rank": args.traffic_rank,
                "tech_stack": args.tech_stack,
                "pain_trigger": args.pain_trigger,
                "icp_score": args.icp_score,
                "status": args.status,
                "notes": args.notes,
            },
        )
    else:
        out = export_top(Path(args.file), limit=args.limit, min_score=args.min_score)

    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
