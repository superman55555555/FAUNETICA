# RodentAI Experiment Workflow

This workflow connects a dataset snapshot to a reproducible training and evaluation result.

## 1. Before training

- Confirm dataset provenance, license, attribution, and permitted use.
- Freeze a dataset version and split manifest.
- Run the [dataset audit](DATASET_AUDIT.md) and save the JSON report.
- Resolve errors and review warnings.
- Inspect labels visually and check for split leakage, including related animals or recording sessions.
- Copy and review a training configuration; give the experiment a unique name.

## 2. Install

From `projects/rodentai`:

```bash
python -m pip install -e ".[train,dev]"
```

This installs the project, dataset-audit dependencies, tests, lint tools, and optional Ultralytics training framework.

## 3. Audit the dataset

```bash
rodentai audit-dataset \
  --root /path/to/rodent-dataset \
  --json reports/dataset-audit.json
```

Use `--fail-on-warnings` when a release gate requires every warning to be resolved.

## 4. Train

Review `configs/train.baseline.yaml` and replace its placeholder dataset path:

```bash
python scripts/train.py --config configs/train.baseline.yaml
```

Record the exact config, dataset version, code commit, environment, hardware, and output checkpoint. Do not overwrite or silently edit a completed experiment record.

## 5. Evaluate

Use validation data during development. Use the held-out test split only for final evaluation:

```bash
python scripts/evaluate.py \
  --weights path/to/best.pt \
  --data /path/to/rodent-dataset/data.yaml \
  --split test
```

Report the split, dataset version, image size, thresholds, metrics, and evaluation environment. Inspect false positives and missed detections before making performance claims.

## 6. Reproducibility caveats

A fixed seed does not guarantee bit-for-bit determinism across hardware, drivers, libraries, or runtime versions. Record the environment and hardware. Do not compare results unless evaluation settings are compatible.

A successful training process is not proof of useful model performance. A valid software test run is not proof that the dataset or model has been scientifically validated.
