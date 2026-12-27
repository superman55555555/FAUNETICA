"""Validation utilities for YOLO-format object-detection datasets.

The validator intentionally does not modify images or labels. It reports structural
problems so a maintainer can inspect and fix the source data deliberately.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any
import yaml

IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".tif", ".tiff"}


@dataclass
class Issue:
    severity: str
    code: str
    message: str
    path: str | None = None
    line: int | None = None


@dataclass
class DatasetReport:
    dataset_root: str
    splits: dict[str, dict[str, int]] = field(default_factory=dict)
    issues: list[Issue] = field(default_factory=list)

    @property
    def errors(self) -> int:
        return sum(issue.severity == "error" for issue in self.issues)

    @property
    def warnings(self) -> int:
        return sum(issue.severity == "warning" for issue in self.issues)

    @property
    def passed(self) -> bool:
        return self.errors == 0

    def to_dict(self) -> dict[str, Any]:
        return {
            "dataset_root": self.dataset_root,
            "passed": self.passed,
            "error_count": self.errors,
            "warning_count": self.warnings,
            "splits": self.splits,
            "issues": [asdict(issue) for issue in self.issues],
        }


def _image_to_label(image: Path, image_dir: Path, label_dir: Path) -> Path:
    relative = image.relative_to(image_dir)
    return (label_dir / relative).with_suffix(".txt")


def _read_class_names(data_yaml: Path, report: DatasetReport) -> list[str] | None:
    try:
        payload = yaml.safe_load(data_yaml.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        report.issues.append(Issue("error", "yaml_read_failed", str(exc), str(data_yaml)))
        return None

    if not isinstance(payload, dict):
        report.issues.append(Issue("error", "yaml_not_mapping", "Dataset YAML must contain a mapping.", str(data_yaml)))
        return None

    names = payload.get("names")
    if isinstance(names, dict):
        try:
            ordered = [names[key] for key in sorted(names, key=lambda value: int(value))]
        except (ValueError, TypeError, KeyError):
            report.issues.append(Issue("error", "invalid_class_names", "'names' keys must be integer class IDs.", str(data_yaml)))
            return None
        names = ordered

    if not isinstance(names, list) or not names or not all(isinstance(name, str) and name.strip() for name in names):
        report.issues.append(Issue("error", "invalid_class_names", "'names' must be a non-empty list of class names.", str(data_yaml)))
        return None

    declared_count = payload.get("nc")
    if declared_count is not None and declared_count != len(names):
        report.issues.append(Issue("error", "class_count_mismatch", f"nc is {declared_count}, but names contains {len(names)} entries.", str(data_yaml)))

    return names


def _validate_label_file(label_path: Path, class_count: int, report: DatasetReport) -> int:
    object_count = 0
    try:
        lines = label_path.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        report.issues.append(Issue("error", "label_read_failed", str(exc), str(label_path)))
        return object_count

    for line_number, raw_line in enumerate(lines, start=1):
        line = raw_line.strip()
        if not line:
            continue
        parts = line.split()
        if len(parts) != 5:
            report.issues.append(Issue("error", "invalid_column_count", "Expected 5 values: class x_center y_center width height.", str(label_path), line_number))
            continue
        try:
            class_value = float(parts[0])
            coords = [float(value) for value in parts[1:]]
        except ValueError:
            report.issues.append(Issue("error", "non_numeric_value", "Label row contains a non-numeric value.", str(label_path), line_number))
            continue

        if not class_value.is_integer():
            report.issues.append(Issue("error", "non_integer_class", "Class ID must be an integer.", str(label_path), line_number))
        elif not 0 <= int(class_value) < class_count:
            report.issues.append(Issue("error", "class_id_out_of_range", f"Class ID {int(class_value)} is outside 0..{class_count - 1}.", str(label_path), line_number))

        if not all(0.0 <= value <= 1.0 for value in coords):
            report.issues.append(Issue("error", "coordinate_out_of_range", "Normalized coordinates and dimensions must be between 0 and 1.", str(label_path), line_number))
        if len(coords) == 4 and (coords[2] <= 0 or coords[3] <= 0):
            report.issues.append(Issue("error", "non_positive_box", "Bounding-box width and height must be greater than zero.", str(label_path), line_number))
        object_count += 1

    return object_count


def audit_yolo_dataset(dataset_root: str | Path, data_yaml: str | Path | None = None) -> DatasetReport:
    """Audit images/labels split pairs and YOLO normalized bounding-box labels."""
    root = Path(dataset_root).expanduser().resolve()
    report = DatasetReport(dataset_root=str(root))

    if not root.is_dir():
        report.issues.append(Issue("error", "dataset_root_missing", "Dataset root directory does not exist.", str(root)))
        return report

    yaml_path = Path(data_yaml).expanduser().resolve() if data_yaml else root / "data.yaml"
    if not yaml_path.is_file():
        report.issues.append(Issue("error", "dataset_yaml_missing", "Could not find data.yaml; pass its path explicitly.", str(yaml_path)))
        return report

    class_names = _read_class_names(yaml_path, report)
    if class_names is None:
        return report

    for split in ("train", "val", "test"):
        image_dir = root / "images" / split
        label_dir = root / "labels" / split
        if not image_dir.exists() and not label_dir.exists():
            if split == "test":
                continue
            report.issues.append(Issue("warning", "split_missing", f"Missing {split} image and label directories.", str(root)))
            report.splits[split] = {"images": 0, "labels": 0, "objects": 0}
            continue

        if not image_dir.is_dir():
            report.issues.append(Issue("error", "image_dir_missing", f"Missing images/{split} directory.", str(image_dir)))
            images: list[Path] = []
        else:
            images = sorted(path for path in image_dir.rglob("*") if path.is_file() and path.suffix.lower() in IMAGE_SUFFIXES)

        if not label_dir.is_dir():
            report.issues.append(Issue("error", "label_dir_missing", f"Missing labels/{split} directory.", str(label_dir)))
            labels: list[Path] = []
        else:
            labels = sorted(label_dir.rglob("*.txt"))

        image_labels = {_image_to_label(image, image_dir, label_dir).resolve() for image in images} if image_dir.is_dir() else set()
        actual_labels = {path.resolve() for path in labels}
        objects = 0

        for image in images:
            label_path = _image_to_label(image, image_dir, label_dir)
            if not label_path.is_file():
                report.issues.append(Issue("warning", "image_without_label", "Image has no matching label file; confirm whether it is an intentional negative sample.", str(image)))
                continue
            objects += _validate_label_file(label_path, len(class_names), report)

        for label in labels:
            if label.resolve() not in image_labels:
                report.issues.append(Issue("warning", "label_without_image", "Label file has no matching image.", str(label)))

        report.splits[split] = {"images": len(images), "labels": len(labels), "objects": objects}

    return report
