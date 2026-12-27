"""Evaluate a trained Ultralytics YOLO checkpoint."""

from __future__ import annotations

import argparse
from pathlib import Path

from ultralytics import YOLO


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--weights", type=Path, required=True)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--split", choices=("val", "test"), default="test")
    parser.add_argument("--imgsz", type=int, default=640)
    parser.add_argument("--device", default=None)
    args = parser.parse_args()

    if not args.weights.is_file():
        raise SystemExit(f"Checkpoint not found: {args.weights}")
    if not args.data.is_file():
        raise SystemExit(f"Dataset YAML not found: {args.data}")

    model = YOLO(str(args.weights))
    metrics = model.val(data=str(args.data), split=args.split, imgsz=args.imgsz, device=args.device)
    print(metrics)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
