# RodentAI

<sub>FAUNETICA · Animal Intelligence Lab</sub>

**RodentAI is the first active FAUNETICA research project.** Its initial task is single-class rodent detection using YOLO-format bounding-box annotations. The first goal is not to claim high accuracy; it is to establish a trustworthy, repeatable baseline and understand where it fails.

## Current recorded dataset snapshot

| Split | Images | Label files |
|---|---:|---:|
| Train | 228 | 228 |
| Validation | 21 | 21 |
| Test | 11 | 11 |
| **Total** | **260** | **260** |

The recorded class list contains only `Mouse`. These counts are project notes and must be checked against the actual data before a formal dataset release. Dataset source, license, attribution, collection details, annotation quality, and split leakage have not yet been independently verified.

## Working capabilities in this repository

- **YOLO dataset audit:** checks the dataset YAML, split directories, image/label pairing, class IDs, numeric values, normalized coordinates, and bounding-box dimensions.
- **Command-line interface:** emits a machine-readable JSON report and returns a non-zero exit code when errors are found.
- **Training entry point:** loads a versioned YAML configuration and starts an Ultralytics YOLO training run.
- **Evaluation entry point:** evaluates a checkpoint on an explicitly selected validation or test split.
- **Automated tests:** cover valid labels and common annotation errors.

These tools are an initial engineering baseline. They have not yet been run against the private/original RodentAI dataset in this repository session, and no model score is claimed.

## Quick start

From this directory:

```bash
python -m pip install -e ".[dev]"
pytest
```

Audit a dataset arranged in YOLO detection format:

```bash
rodentai audit-dataset --root /path/to/rodent-dataset --json audit-report.json
```

If the dataset YAML is stored elsewhere:

```bash
rodentai audit-dataset --root /path/to/rodent-dataset --yaml /path/to/data.yaml
```

Install the optional training dependency:

```bash
python -m pip install -e ".[train]"
```

Review and edit `configs/train.baseline.yaml` before training:

```bash
python scripts/train.py --config configs/train.baseline.yaml
```

Evaluate a trained checkpoint:

```bash
python scripts/evaluate.py --weights /path/to/best.pt --data /path/to/data.yaml --split test
```

Do not use the test split for model selection or repeated tuning.

## Project map

- `src/rodentai/` — importable package and dataset validation logic.
- `scripts/` — training, evaluation, and maintenance entry points.
- `configs/` — example dataset and baseline training configuration.
- `data/` — dataset documentation and manifests; raw data is not committed.
- `docs/` — dataset protocol and experiment workflow.
- `experiments/` — records for individual runs.
- `tests/` — automated checks using synthetic fixtures.

## Research priorities

1. Verify dataset provenance, license, and permitted use.
2. Audit labels and visually inspect representative samples.
3. Check duplicates and near-duplicate leakage between splits.
4. Freeze a versioned dataset manifest.
5. Run and record a reproducible baseline.
6. Analyze false positives and false negatives by lighting, scale, pose, occlusion, and background.
7. Expand data diversity based on measured failure modes.
8. Publish a model card only when evaluation evidence is available.

## Status

**Early experimental baseline.** The dataset-audit utility and starter workflow are implemented in the repository. Training results, generalization claims, and production readiness remain unverified.
