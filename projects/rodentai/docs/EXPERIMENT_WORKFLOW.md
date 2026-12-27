# RodentAI Experiment Workflow

## Before training

- Confirm dataset provenance and license.
- Freeze a dataset version and split manifest.
- Run the dataset audit and resolve errors.
- Review labels visually and check split leakage.
- Copy a baseline config and assign an experiment name.

## Training

Install the project and optional training dependencies:

```bash
python -m pip install -e ".[train,dev]"
```

Run the dataset audit:

```bash
rodentai audit-dataset --root /path/to/rodent-dataset --json audit-report.json
```

Start the baseline training run after confirming the config:

```bash
python scripts/train.py --config configs/train.baseline.yaml
```

## Evaluation

Use validation data during development. Use the held-out test split only for final evaluation:

```bash
python scripts/evaluate.py --weights path/to/best.pt --data /path/to/rodent-dataset/data.yaml --split test
```

Record the code commit, dataset version, config, environment, metrics, and error analysis using the shared experiment template.

## Reproducibility caveats

A fixed seed does not guarantee bit-for-bit determinism across different hardware, drivers, libraries, or runtime versions. Record the environment and hardware used. Do not compare results unless evaluation settings are compatible.
