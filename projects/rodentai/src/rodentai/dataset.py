"""Strict, read-only validation for YOLO object-detection datasets.

The audit checks dataset structure, YAML class definitions, image readability,
label syntax, and exact image duplicates across data splits. It never edits data.
"""

from __future__ import annotations

import math
from dataclasses import asdict, dataclass, field
from hashlib import sha256
from pathlib import Path
from typing import Any

import yaml
from PIL import Image
from yaml.nodes import MappingNode

IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".tif", ".tiff"}
SPLITS = ("train", "val", "test")


class DuplicateKeyError(yaml.constructor.ConstructorError):
    """Raised when a YAML mapping contains the same key more than once."""


class _UniqueKeyLoader(yaml.SafeLoader):
    """Safe YAML loader that rejects duplicate mapping keys instead of silently overwriting them."""


def _construct_unique_mapping(
    loader: _UniqueKeyLoader, node: MappingNode, deep: bool = False
) -> dict[Any, Any]:
    loader.flatten_mapping(node)
    mapping: dict[Any, Any] = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        try:
            duplicate = key in mapping
        except TypeError as exc:
            raise yaml.constructor.ConstructorError(
                "while constructing a mapping",
                node.start_mark,
                "found an unhashable key",
                key_node.start_mark,
            ) from exc
        if duplicate:
            raise DuplicateKeyError(
                "while constructing a mapping",
                node.start_mark,
                f"found duplicate key {key!r}",
                key_node.start_mark,
            )
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


_UniqueKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
    _construct_unique_mapping,
)


@dataclass(frozen=True)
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
            "schema_version": 1,
            "dataset_root": self.dataset_root,
            "passed": self.passed,
            "error_count": self.errors,
            "warning_count": self.warnings,
            "splits": self.splits,
            "issues": [asdict(issue) for issue in self.issues],
        }


def _issue(
    report: DatasetReport,
    severity: str,
    code: str,
    message: str,
    path: Path | None = None,
    line: int | None = None,
) -> None:
    report.issues.append(Issue(severity, code, message, str(path) if path else None, line))


def _image_to_label(image: Path, image_dir: Path, label_dir: Path) -> Path:
    return (label_dir / image.relative_to(image_dir)).with_suffix(".txt")


def _read_class_names(data_yaml: Path, report: DatasetReport) -> list[str] | None:
    try:
        loader = _UniqueKeyLoader(data_yaml.read_text(encoding="utf-8"))
        try:
            payload = loader.get_single_data()
        finally:
            loader.dispose()
    except DuplicateKeyError as exc:
        _issue(
            report,
            "error",
            "yaml_duplicate_key",
            f"Dataset YAML contains a duplicate mapping key: {exc.problem}",
            data_yaml,
        )
        return None
    except (OSError, UnicodeError, yaml.YAMLError) as exc:
        _issue(report, "error", "yaml_read_failed", f"Cannot read dataset YAML: {exc}", data_yaml)
        return None

    if not isinstance(payload, dict):
        _issue(
            report,
            "error",
            "yaml_not_mapping",
            "Dataset YAML must contain a mapping.",
            data_yaml,
        )
        return None

    names = payload.get("names")
    if isinstance(names, dict):
        try:
            indexed = {}
            for key, value in names.items():
                if isinstance(key, bool) or not (
                    isinstance(key, int)
                    or (isinstance(key, str) and key.strip().lstrip("-").isdigit())
                ):
                    raise ValueError("Class IDs must be integers or integer strings.")
                class_id = int(key)
                if class_id in indexed:
                    raise ValueError(f"Duplicate class ID after normalization: {class_id}.")
                indexed[class_id] = value
        except (ValueError, TypeError):
            _issue(
                report,
                "error",
                "invalid_class_names",
                "Class-name keys must be unique integer IDs.",
                data_yaml,
            )
            return None
        if sorted(indexed) != list(range(len(indexed))):
            _issue(
                report,
                "error",
                "non_contiguous_class_ids",
                "Class IDs must be contiguous and start at 0.",
                data_yaml,
            )
            return None
        names = [indexed[index] for index in range(len(indexed))]

    if (
        not isinstance(names, list)
        or not names
        or not all(isinstance(name, str) and name.strip() for name in names)
    ):
        _issue(
            report,
            "error",
            "invalid_class_names",
            "'names' must be a non-empty list of non-empty strings.",
            data_yaml,
        )
        return None

    declared = payload.get("nc")
    if declared is not None and (
        isinstance(declared, bool) or not isinstance(declared, int) or declared != len(names)
    ):
        _issue(
            report,
            "error",
            "class_count_mismatch",
            f"'nc' must equal the {len(names)} entries in 'names'.",
            data_yaml,
        )
        return None
    return names


def _validate_label_file(label_path: Path, class_count: int, report: DatasetReport) -> int:
    try:
        lines = label_path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as exc:
        _issue(report, "error", "label_read_failed", f"Cannot read label file: {exc}", label_path)
        return 0

    objects = 0
    for line_number, raw in enumerate(lines, start=1):
        line = raw.strip()
        if not line:
            continue
        parts = line.split()
        if len(parts) != 5:
            _issue(
                report,
                "error",
                "invalid_column_count",
                "Expected 5 values: class_id x_center y_center width height.",
                label_path,
                line_number,
            )
            continue
        try:
            values = [float(part) for part in parts]
        except ValueError:
            _issue(
                report,
                "error",
                "non_numeric_value",
                "Every label value must be numeric.",
                label_path,
                line_number,
            )
            continue

        class_value, *coords = values
        if not math.isfinite(class_value) or not class_value.is_integer():
            _issue(
                report,
                "error",
                "non_integer_class",
                "Class ID must be a finite integer.",
                label_path,
                line_number,
            )
        elif not 0 <= int(class_value) < class_count:
            _issue(
                report,
                "error",
                "class_id_out_of_range",
                f"Class ID must be in the range 0..{class_count - 1}.",
                label_path,
                line_number,
            )

        if not all(math.isfinite(value) and 0.0 <= value <= 1.0 for value in coords):
            _issue(
                report,
                "error",
                "coordinate_out_of_range",
                "Coordinates and dimensions must be finite and between 0 and 1.",
                label_path,
                line_number,
            )
        elif coords[2] <= 0 or coords[3] <= 0:
            _issue(
                report,
                "error",
                "non_positive_box",
                "Bounding-box width and height must be greater than zero.",
                label_path,
                line_number,
            )
        elif (
            coords[0] - coords[2] / 2 < 0
            or coords[1] - coords[3] / 2 < 0
            or coords[0] + coords[2] / 2 > 1
            or coords[1] + coords[3] / 2 > 1
        ):
            _issue(
                report,
                "error",
                "bounding_box_out_of_bounds",
                "The bounding box must stay entirely inside the normalized image area.",
                label_path,
                line_number,
            )
        objects += 1
    return objects


def _image_digest(path: Path) -> str:
    digest = sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def audit_yolo_dataset(
    dataset_root: str | Path, data_yaml: str | Path | None = None
) -> DatasetReport:
    """Audit the expected images/{train,val,test} and labels/{train,val,test} layout."""
    root = Path(dataset_root).expanduser().resolve()
    report = DatasetReport(dataset_root=str(root))
    if not root.is_dir():
        _issue(
            report, "error", "dataset_root_missing", "Dataset root directory does not exist.", root
        )
        return report

    yaml_path = Path(data_yaml).expanduser().resolve() if data_yaml else root / "data.yaml"
    if not yaml_path.is_file():
        _issue(
            report,
            "error",
            "dataset_yaml_missing",
            "Dataset YAML does not exist; pass --yaml or place data.yaml in the root.",
            yaml_path,
        )
        return report

    class_names = _read_class_names(yaml_path, report)
    if class_names is None:
        return report

    digests: dict[str, tuple[str, Path]] = {}
    for split in SPLITS:
        image_dir = root / "images" / split
        label_dir = root / "labels" / split
        required = split in ("train", "val")

        if not image_dir.is_dir() or not label_dir.is_dir():
            severity = "error" if required else "warning"
            _issue(
                report,
                severity,
                "split_directory_missing",
                f"Both images/{split} and labels/{split} directories are expected.",
                root,
            )
            report.splits[split] = {"images": 0, "labels": 0, "objects": 0}
            continue

        images = sorted(
            p for p in image_dir.rglob("*") if p.is_file() and p.suffix.lower() in IMAGE_SUFFIXES
        )
        labels = sorted(label_dir.rglob("*.txt"))
        if not images:
            _issue(
                report,
                "error" if required else "warning",
                "split_empty",
                f"No supported images found in images/{split}.",
                image_dir,
            )

        expected_labels = {
            _image_to_label(image, image_dir, label_dir).resolve() for image in images
        }
        objects = 0

        for image in images:
            label_path = _image_to_label(image, image_dir, label_dir)
            try:
                with Image.open(image) as opened:
                    opened.load()
            except (OSError, ValueError) as exc:
                _issue(
                    report, "error", "image_unreadable", f"Image cannot be decoded: {exc}", image
                )
            try:
                digest = _image_digest(image)
                if digest in digests and digests[digest][0] != split:
                    previous_split, previous_path = digests[digest]
                    _issue(
                        report,
                        "error",
                        "duplicate_across_splits",
                        f"Exact duplicate also exists in {previous_split}: {previous_path}.",
                        image,
                    )
                else:
                    digests[digest] = (split, image)
            except OSError as exc:
                _issue(
                    report, "error", "image_read_failed", f"Cannot read image bytes: {exc}", image
                )

            if not label_path.is_file():
                _issue(
                    report,
                    "warning",
                    "image_without_label",
                    "No matching label; confirm this is an intentional negative sample.",
                    image,
                )
            else:
                objects += _validate_label_file(label_path, len(class_names), report)

        for label in labels:
            if label.resolve() not in expected_labels:
                _issue(
                    report,
                    "warning",
                    "label_without_image",
                    "Label file has no matching image.",
                    label,
                )

        report.splits[split] = {"images": len(images), "labels": len(labels), "objects": objects}
    return report
