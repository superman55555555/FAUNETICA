# RodentAI

<sub>FAUNETICA · Animal Intelligence Lab</sub>

**RodentAI is the first active FAUNETICA project.** Its initial task is to detect rodents in images using bounding boxes. The first target is a trustworthy baseline—not an impressive but unverified accuracy number.

## Current status

**Early development.** The repository contains starter tools for checking a dataset, running tests, training a YOLO model, and evaluating a saved checkpoint.

**Not yet verified:** the original dataset has not been independently audited here; its source and license still need confirmation; no trained model score or real-world reliability claim is published.

## Dataset notes

The currently recorded snapshot is:

| Split | Images |
|---|---:|
| Training | 228 |
| Validation | 21 |
| Test | 11 |
| **Total** | **260** |

The recorded class list contains only `Mouse`. These are historical project notes, not an independently verified dataset report. Check the actual files before relying on these counts.

## What you can do with the current code

- Check whether a YOLO dataset has the expected folder structure.
- Find missing image/label pairs and invalid bounding-box values.
- Save a machine-readable audit report.
- Run the included synthetic tests.
- Start a training run from a YAML configuration.
- Evaluate a checkpoint on validation or test data.

The validator checks file structure and annotation format. It cannot decide whether an image is labeled correctly or whether the dataset represents real-world conditions.

## Quick start

Run these commands from the `projects/rodentai` directory.

Install the package and development tools:

```bash
python -m pip install -e ".[dev]"
```

Run the automated tests:

```bash
pytest
```

Audit a dataset in YOLO detection format:

```bash
rodentai audit-dataset --root /path/to/rodent-dataset --json audit-report.json
```

If the dataset YAML file is stored elsewhere:

```bash
rodentai audit-dataset --root /path/to/rodent-dataset --yaml /path/to/data.yaml
```

To install the optional training dependency:

```bash
python -m pip install -e ".[train]"
```

Review `configs/train.baseline.yaml` before starting a training run:

```bash
python scripts/train.py --config configs/train.baseline.yaml
```

Evaluate a checkpoint:

```bash
python scripts/evaluate.py --weights /path/to/best.pt --data /path/to/data.yaml --split test
```

Do not use the test split to tune the model. Use validation data while developing, and keep the test split for a final evaluation.

## Project files

- `src/rodentai/` — dataset validation package and command-line interface.
- `scripts/` — training, evaluation, and audit entry points.
- `configs/` — example dataset and training settings.
- `tests/` — automated checks using synthetic sample data.
- `docs/` — dataset and experiment instructions.
- `data/` — documentation and manifests; the raw dataset is not included.

## What happens next

1. Confirm the exact dataset source, license, and usage permissions.
2. Audit the real images and annotations.
3. Inspect a representative sample by eye.
4. Check for duplicate images across the data splits.
5. Save a versioned dataset manifest.
6. Train and evaluate a reproducible baseline.
7. Study missed detections and false alarms before changing the model.

## What RodentAI does not claim

- It does not claim to identify every rodent species.
- It does not claim reliable performance in every environment.
- It does not publish an accuracy score without a documented evaluation.
- Passing software tests does not mean the model itself has been validated.
