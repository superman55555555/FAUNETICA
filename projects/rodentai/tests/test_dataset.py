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


def make_readable_images(root: Path) -> None:
    write_valid_png(root / "images/train/sample.png")
    write_valid_png(root / "images/val/sample.png", (70, 80, 90))


def test_valid_dataset_and_negative_samples_pass(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    make_readable_images(tmp_path)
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
    make_readable_images(tmp_path)
    report = audit_yolo_dataset(tmp_path)
    assert report.passed
    assert any(issue.code == "split_directory_missing" for issue in report.issues)


def test_yaml_must_be_a_mapping(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    (tmp_path / "data.yaml").write_text("[]", encoding="utf-8")
    report = audit_yolo_dataset(tmp_path)
    assert any(issue.code == "yaml_not_mapping" for issue in report.issues)


def test_invalid_yaml_is_reported(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    (tmp_path / "data.yaml").write_text("[broken", encoding="utf-8")
    report = audit_yolo_dataset(tmp_path)
    assert any(issue.code == "yaml_read_failed" for issue in report.issues)


def test_contiguous_mapping_class_names_are_supported(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    make_readable_images(tmp_path)
    (tmp_path / "data.yaml").write_text(
        "nc: 2\nnames:\n  0: Mouse\n  1: Rat\n", encoding="utf-8"
    )
    report = audit_yolo_dataset(tmp_path)
    assert report.passed


def test_non_integer_mapping_class_key_is_rejected(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    (tmp_path / "data.yaml").write_text(
        "names:\n  mouse: Mouse\n", encoding="utf-8"
    )
    report = audit_yolo_dataset(tmp_path)
    assert any(issue.code == "invalid_class_names" for issue in report.issues)


def test_class_count_mismatch_is_rejected(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    (tmp_path / "data.yaml").write_text(
        "nc: 2\nnames: [Mouse]\n", encoding="utf-8"
    )
    report = audit_yolo_dataset(tmp_path)
    assert any(issue.code == "class_count_mismatch" for issue in report.issues)


def test_non_numeric_label_value_is_rejected(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    make_readable_images(tmp_path)
    (tmp_path / "labels/train/sample.txt").write_text(
        "mouse 0.5 0.5 0.2 0.3\n", encoding="utf-8"
    )
    report = audit_yolo_dataset(tmp_path)
    assert any(issue.code == "non_numeric_value" for issue in report.issues)


def test_non_integer_class_id_is_rejected(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    make_readable_images(tmp_path)
    (tmp_path / "labels/train/sample.txt").write_text(
        "0.5 0.5 0.5 0.2 0.3\n", encoding="utf-8"
    )
    report = audit_yolo_dataset(tmp_path)
    assert any(issue.code == "non_integer_class" for issue in report.issues)


def test_unreadable_label_encoding_is_reported(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    make_readable_images(tmp_path)
    (tmp_path / "labels/train/sample.txt").write_bytes(b"\xff")
    report = audit_yolo_dataset(tmp_path)
    assert any(issue.code == "label_read_failed" for issue in report.issues)


def test_orphan_label_is_reported_as_warning(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    make_readable_images(tmp_path)
    (tmp_path / "labels/train/orphan.txt").write_text("", encoding="utf-8")
    report = audit_yolo_dataset(tmp_path)
    assert report.passed
    assert any(issue.code == "label_without_image" for issue in report.issues)


def test_image_without_label_is_reported_as_warning(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    make_readable_images(tmp_path)
    (tmp_path / "labels/train/sample.txt").unlink()
    report = audit_yolo_dataset(tmp_path)
    assert report.passed
    assert any(issue.code == "image_without_label" for issue in report.issues)


def test_empty_required_split_is_an_error(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    make_readable_images(tmp_path)
    (tmp_path / "images/train/sample.png").unlink()
    report = audit_yolo_dataset(tmp_path)
    assert not report.passed
    assert any(issue.code == "split_empty" for issue in report.issues)


def test_invalid_yaml_encoding_is_reported(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    (tmp_path / "data.yaml").write_bytes(b"\xff")
    report = audit_yolo_dataset(tmp_path)
    assert any(issue.code == "yaml_read_failed" for issue in report.issues)


def test_bounding_box_outside_image_is_rejected(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    make_readable_images(tmp_path)
    (tmp_path / "labels/train/sample.txt").write_text(
        "0 0.1 0.5 0.4 0.2\n", encoding="utf-8"
    )
    report = audit_yolo_dataset(tmp_path)
    assert any(issue.code == "bounding_box_out_of_bounds" for issue in report.issues)


def test_duplicate_normalized_class_ids_are_rejected(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    (tmp_path / "data.yaml").write_text(
        'names:\n  0: Mouse\n  "0": Rat\n', encoding="utf-8"
    )
    report = audit_yolo_dataset(tmp_path)
    assert any(issue.code == "invalid_class_names" for issue in report.issues)


def test_non_integer_class_map_keys_are_rejected(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    (tmp_path / "data.yaml").write_text(
        "names:\n  0.5: Mouse\n", encoding="utf-8"
    )
    report = audit_yolo_dataset(tmp_path)
    assert any(issue.code == "invalid_class_names" for issue in report.issues)



def test_duplicate_yaml_mapping_keys_are_rejected(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    (tmp_path / "data.yaml").write_text(
        "names:\\n  0: Mouse\\n  0: Rat\\n", encoding="utf-8"
    )
    report = audit_yolo_dataset(tmp_path)
    assert any(issue.code == "yaml_duplicate_key" for issue in report.issues)
