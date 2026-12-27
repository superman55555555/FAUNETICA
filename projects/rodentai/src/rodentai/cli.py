"""Command-line entry point for RodentAI maintenance utilities."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from rodentai.dataset import audit_yolo_dataset


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="rodentai",
        description="RodentAI dataset and model utilities.",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    audit = commands.add_parser(
        "audit-dataset",
        help="Validate YOLO dataset structure and labels.",
    )
    audit.add_argument(
        "--root",
        required=True,
        type=Path,
        help="Dataset root containing images/ and labels/.",
    )
    audit.add_argument(
        "--yaml",
        type=Path,
        default=None,
        help="Dataset YAML path (default: ROOT/data.yaml).",
    )
    audit.add_argument(
        "--json",
        dest="json_path",
        type=Path,
        default=None,
        help="Optional JSON report output path.",
    )
    audit.add_argument(
        "--fail-on-warnings",
        action="store_true",
        help="Return exit code 1 when warnings are present, as well as errors.",
    )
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
        failed = not report.passed or (args.fail_on_warnings and report.warnings > 0)
        return 1 if failed else 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
