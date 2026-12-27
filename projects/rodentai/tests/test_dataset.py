from pathlib import Path
import yaml

from rodentai.dataset import audit_yolo_dataset


def make_dataset(root: Path) -> None:
    for split in ("train", "val"):
        (root / "images" / split).mkdir(parents=True)
        (root / "labels" / split).mkdir(parents=True)
        (root / "images" / split / "sample.jpg").write_bytes(b"fixture")
        (root / "labels" / split / "sample.txt").write_text("0 0.5 0.5 0.2 0.3\n", encoding="utf-8")
    (root / "data.yaml").write_text(
        yaml.safe_dump({"nc": 1, "names": ["Mouse"]}),
        encoding="utf-8",
    )


def test_valid_yolo_dataset_passes(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    report = audit_yolo_dataset(tmp_path)
    assert report.passed
    assert report.splits["train"]["images"] == 1
    assert report.splits["train"]["objects"] == 1


def test_out_of_range_class_is_reported(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    (tmp_path / "labels" / "train" / "sample.txt").write_text(
        "2 0.5 0.5 0.2 0.3\n", encoding="utf-8"
    )
    report = audit_yolo_dataset(tmp_path)
    assert not report.passed
    assert any(issue.code == "class_id_out_of_range" for issue in report.issues)


def test_invalid_box_dimensions_are_reported(tmp_path: Path) -> None:
    make_dataset(tmp_path)
    (tmp_path / "labels" / "val" / "sample.txt").write_text(
        "0 0.5 0.5 0 0.3\n", encoding="utf-8"
    )
    report = audit_yolo_dataset(tmp_path)
    assert not report.passed
    assert any(issue.code == "non_positive_box" for issue in report.issues)
