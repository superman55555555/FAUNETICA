# RodentAI

<sub>FAUNETICA · Animal Intelligence Lab</sub>

**RodentAI is the first active FAUNETICA project.** Its initial task is to detect rodents in images using bounding boxes. The immediate goal is a trustworthy, reproducible baseline—not an impressive but unverified accuracy number.

## Current status

**Early development.** The repository contains a dataset auditor, command-line interface, automated tests, and starter scripts for YOLO training and evaluation.

The original dataset has not yet been independently audited in this repository. Its provenance and license still require confirmation. No trained-model score, species-level recognition capability, or real-world reliability is claimed.

## What is implemented

- Dataset structure and YAML class-definition checks.
- Image decoding checks, so corrupt image files are detected.
- YOLO label validation, including finite values, class IDs, normalized coordinates, and positive box dimensions.
- Exact image-duplicate detection across train, validation, and test splits.
- Warnings for missing image-label pairs and orphan labels.
- Human- and machine-readable audit output, including JSON.
- Synthetic unit tests and automated Python 3.10–3.15 CI checks.
- Ruff formatting and lint checks.
- Wheel/source build checks and an installed CLI smoke test.
- Windows and macOS smoke tests, Bandit static scanning, and pip-audit dependency checks.
- Starter scripts for Ultralytics training and checkpoint evaluation.

The auditor checks file integrity and annotation format. It cannot judge whether an annotation is semantically correct or whether the dataset represents real-world conditions.

## Quick start

Run commands from `projects/rodentai`.

Install the package and development tools:

```bash
python -m pip install -e ".[dev]"
```

Run automated tests and code-quality checks:

```bash
pytest
ruff format --check src tests scripts
ruff check src tests scripts
```

Audit a dataset:

```bash
rodentai audit-dataset --root /path/to/rodent-dataset --json audit-report.json
```

Reject warnings as well as errors when preparing a release:

```bash
rodentai audit-dataset --root /path/to/rodent-dataset --fail-on-warnings
```

For the full list of checks, severity rules, limitations, and examples, read the [Dataset Audit guide](docs/DATASET_AUDIT.md).

## Dataset notes

The currently recorded snapshot is 228 training, 21 validation, and 11 test images (260 total), with one recorded class, `Mouse`. These are historical project notes—not a verified dataset report. Confirm the actual files, source, license, split membership, and annotations before relying on these figures.

## Training and evaluation

Install the optional training dependency:

```bash
python -m pip install -e ".[train]"
```

Review `configs/train.baseline.yaml`, then start a run:

```bash
python scripts/train.py --config configs/train.baseline.yaml
```

Evaluate a checkpoint:

```bash
python scripts/evaluate.py --weights /path/to/best.pt --data /path/to/data.yaml --split test
```

Use validation data while developing. Keep the test split untouched until final evaluation. Record the dataset version, code revision, training configuration, environment, metrics, and error analysis for every reported experiment.

## Project layout

- `src/rodentai/` — validation library and command-line interface.
- `scripts/` — training, evaluation, and audit entry points.
- `configs/` — example dataset and training settings.
- `tests/` — automated checks using synthetic fixtures.
- `docs/` — dataset and experiment instructions.
- `data/` — dataset documentation; raw images are not stored in Git.

## Next milestones

1. Confirm the dataset source, license, and permitted use.
2. Run the audit on the real dataset and inspect representative annotations.
3. Check near-duplicates and split leakage by animal, camera, or recording session.
4. Freeze a versioned dataset manifest and dataset card.
5. Train a reproducible baseline and evaluate the untouched test split.
6. Analyze false positives, missed detections, and failure conditions.
7. Publish a model only with documented evidence and limitations.

## What RodentAI does not claim

- It does not claim to identify every rodent species.
- It does not claim reliable performance in every environment.
- It does not publish an accuracy score without a documented evaluation.
- Passing software tests does not validate the dataset or the model.
