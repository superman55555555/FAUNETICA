"""Run a configured Ultralytics YOLO training experiment.

The script audits the dataset before training and refuses to start on audit errors.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import yaml

from rodentai.dataset import audit_yolo_dataset


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True)
    args = parser.parse_args()

    try:
        config = yaml.safe_load(args.config.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        raise SystemExit(f"Cannot read training config: {exc}") from exc

    if not isinstance(config, dict):
        raise SystemExit("Training config must be a YAML mapping.")

    required = ("model", "data", "epochs", "imgsz", "batch")
    missing = [key for key in required if key not in config]
    if missing:
        raise SystemExit(f"Missing training settings: {', '.join(missing)}")

    data_path = Path(config["data"]).expanduser().resolve()
    if not data_path.is_file():
        raise SystemExit(f"Dataset YAML does not exist: {data_path}")

    report = audit_yolo_dataset(data_path.parent, data_path)
    print(yaml.safe_dump(report.to_dict(), sort_keys=False, allow_unicode=True))
    if not report.passed:
        raise SystemExit(
            f"Dataset audit failed with {report.errors} error(s); training was not started."
        )
    if report.warnings:
        print(
            f"Dataset audit reported {report.warnings} warning(s); "
            "review them before interpreting results."
        )

    try:
        from ultralytics import YOLO
    except ImportError as exc:
        raise SystemExit('Install training dependencies: pip install -e ".[train]"') from exc

    model_name = config.pop("model")
    model = YOLO(model_name)
    results = model.train(**config)
    print(f"Training finished. Results: {results}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
