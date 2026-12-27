"""Evaluate a trained Ultralytics YOLO checkpoint after auditing its dataset."""

from __future__ import annotations

import argparse
from pathlib import Path

from rodentai.dataset import audit_yolo_dataset


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--weights", type=Path, required=True)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--split", choices=("val", "test"), default="test")
    parser.add_argument("--imgsz", type=int, default=640)
    parser.add_argument("--device", default=None)
    args = parser.parse_args()

    weights = args.weights.expanduser().resolve()
    data_path = args.data.expanduser().resolve()
    if not weights.is_file():
        raise SystemExit(f"Checkpoint not found: {weights}")
    if not data_path.is_file():
        raise SystemExit(f"Dataset YAML not found: {data_path}")

    report = audit_yolo_dataset(data_path.parent, data_path)
    if not report.passed:
        raise SystemExit(
            f"Dataset audit failed with {report.errors} error(s); evaluation was not started."
        )
    split_info = report.splits.get(args.split)
    if not split_info or split_info["images"] == 0:
        raise SystemExit(f"The requested '{args.split}' split contains no images.")

    try:
        from ultralytics import YOLO
    except ImportError as exc:
        raise SystemExit('Install evaluation dependencies: pip install -e ".[train]"') from exc

    model = YOLO(str(weights))
    metrics = model.val(
        data=str(data_path),
        split=args.split,
        imgsz=args.imgsz,
        device=args.device,
    )
    print(metrics)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
