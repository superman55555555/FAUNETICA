"""Command-line entry point for RodentAI maintenance utilities."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from .dataset import audit_yolo_dataset


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="rodentai", description="RodentAI dataset and model utilities.")
    commands = parser.add_subparsers(dest="command", required=True)

    audit = commands.add_parser("audit-dataset", help="Validate YOLO dataset structure and labels.")
    audit.add_argument("--root", required=True, type=Path, help="Dataset root containing images/ and labels/.")
    audit.add_argument("--yaml", type=Path, default=None, help="Dataset YAML path (default: ROOT/data.yaml).")
    audit.add_argument("--json", dest="json_path", type=Path, default=None, help="Optional JSON report output path.")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.command == "audit-dataset":
        report = audit_yolo_dataset(args.root, args.yaml)
        rendered = json.dumps(report.to_dict(), indent=2, ensure_ascii=False)
        print(rendered)
        if args.json_path:
            args.json_path.parent.mkdir(parents=True, exist_ok=True)
            args.json_path.write_text(rendered + "\n", encoding="utf-8")
        return 0 if report.passed else 1
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
