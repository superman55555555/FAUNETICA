import json
import sys
from pathlib import Path

from rodentai import cli
from rodentai.dataset import DatasetReport, Issue


def test_audit_cli_writes_json_report(
    tmp_path: Path, monkeypatch, capsys
) -> None:
    report = DatasetReport(dataset_root=str(tmp_path))
    monkeypatch.setattr(cli, "audit_yolo_dataset", lambda root, yaml_path: report)
    output = tmp_path / "reports" / "audit.json"
    monkeypatch.setattr(
        sys,
        "argv",
        ["rodentai", "audit-dataset", "--root", str(tmp_path), "--json", str(output)],
    )

    assert cli.main() == 0
    assert json.loads(output.read_text(encoding="utf-8"))["passed"] is True
    assert '"passed": true' in capsys.readouterr().out


def test_audit_cli_fails_on_errors_by_default(
    tmp_path: Path, monkeypatch
) -> None:
    report = DatasetReport(
        dataset_root=str(tmp_path),
        issues=[Issue("error", "bad_data", "Invalid fixture.")],
    )
    monkeypatch.setattr(cli, "audit_yolo_dataset", lambda root, yaml_path: report)
    monkeypatch.setattr(sys, "argv", ["rodentai", "audit-dataset", "--root", str(tmp_path)])

    assert cli.main() == 1


def test_audit_cli_can_fail_on_warnings(
    tmp_path: Path, monkeypatch
) -> None:
    report = DatasetReport(
        dataset_root=str(tmp_path),
        issues=[Issue("warning", "review_data", "Review this fixture.")],
    )
    monkeypatch.setattr(cli, "audit_yolo_dataset", lambda root, yaml_path: report)
    monkeypatch.setattr(
        sys,
        "argv",
        ["rodentai", "audit-dataset", "--root", str(tmp_path), "--fail-on-warnings"],
    )

    assert cli.main() == 1
