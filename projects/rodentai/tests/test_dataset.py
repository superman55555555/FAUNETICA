from pathlib import Path

import yaml

from rodentai.dataset import audit_yolo_dataset


def make_dataset(root: Path, *, include_test: bool = False) -> None:
    splits = ("train", "val", "test") if include_test else ("train", "val")
    for split in splits:
        (root / "images" / split).mkdir(parents=True)
        (root / "labels" / split).mkdir(parents=True)
        (root / "images" / split / "sample.png").write_bytes(
            b"\x89PNG\r\n\x1a\n" + b"\x00" * 64
        )
        # A valid empty label file represents an intentional negative image.
        (root / "labels" / split / "sample.txt").write_text("", encoding="utf-8")
    (root / "data.yaml").write_text(
        yaml.safe_dump({"nc": 1, "names": ["Mouse"]}), encoding="utf-8"
    )


def write_valid_png(path: Path, color: tuple[int, int, int] = (20, 40, 60)) -> None:
    from PIL import Image
    Image.new("RGB", (12, 12), color).save(path)


def test_valid_dataset_and_negative_samples_pass(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    write_valid_png(tmp_path / "images/train/sample.png")
    write_valid_png(tmp_path / "images/val/sample.png", (70, 80, 90))
    report = audit_yolo_dataset(tmp_path)
    assert report.passed
    assert report.splits["train"] == {"images": 1, "labels": 1, "objects": 0}
    assert report.to_dict()["schema_version"] == 1


def test_missing_root_is_reported(tmp_path: Path) -> None:
    report = audit_yolo_dataset(tmp_path / "missing")
    assert not report.passed
    assert report.issues[0].code == "dataset_root_missing"


def test_missing_yaml_is_reported(tmp_path: Path) -> None:
    (tmp_path / "images").mkdir()
    report = audit_yolo_dataset(tmp_path)
    assert report.issues[0].code == "dataset_yaml_missing"


def test_out_of_range_class_is_reported(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    (tmp_path / "labels/train/sample.txt").write_text(
        "2 0.5 0.5 0.2 0.3\n", encoding="utf-8"
    )
    report = audit_yolo_dataset(tmp_path)
    assert any(issue.code == "class_id_out_of_range" for issue in report.issues)


def test_non_positive_box_is_reported(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    (tmp_path / "labels/val/sample.txt").write_text(
        "0 0.5 0.5 0 0.3\n", encoding="utf-8"
    )
    report = audit_yolo_dataset(tmp_path)
    assert any(issue.code == "non_positive_box" for issue in report.issues)


def test_nan_and_infinity_are_rejected(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    (tmp_path / "labels/train/sample.txt").write_text(
        "0 nan 0.5 inf 0.2\n", encoding="utf-8"
    )
    report = audit_yolo_dataset(tmp_path)
    codes = {issue.code for issue in report.issues}
    assert "coordinate_out_of_range" in codes


def test_wrong_column_count_is_reported(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    (tmp_path / "labels/train/sample.txt").write_text("0 0.5 0.5\n", encoding="utf-8")
    report = audit_yolo_dataset(tmp_path)
    assert any(issue.code == "invalid_column_count" for issue in report.issues)


def test_corrupt_image_is_reported(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    report = audit_yolo_dataset(tmp_path)
    assert any(issue.code == "image_unreadable" for issue in report.issues)


def test_duplicate_image_across_splits_is_error(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    write_valid_png(tmp_path / "images/train/sample.png")
    write_valid_png(tmp_path / "images/val/sample.png")
    report = audit_yolo_dataset(tmp_path)
    assert any(issue.code == "duplicate_across_splits" for issue in report.issues)
    assert not report.passed


def test_non_contiguous_yaml_class_ids_are_rejected(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    (tmp_path / "data.yaml").write_text(
        "names:\n  0: Mouse\n  2: Rat\n", encoding="utf-8"
    )
    report = audit_yolo_dataset(tmp_path)
    assert any(issue.code == "non_contiguous_class_ids" for issue in report.issues)


def test_missing_test_split_is_warning_not_error(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    write_valid_png(tmp_path / "images/train/sample.png")
    write_valid_png(tmp_path / "images/val/sample.png", (70, 80, 90))
    report = audit_yolo_dataset(tmp_path)
    assert report.passed
    assert any(issue.code == "split_directory_missing" for issue in report.issues)
