# Research and Evaluation Standards

## Reproducibility

Every experiment should record:
- Research question and hypothesis.
- Code revision or commit.
- Dataset identifier, version, provenance, and split.
- Model architecture and configuration.
- Dependency and runtime environment.
- Random seed where applicable.
- Training procedure and stopping criteria.
- Evaluation script version and metrics.
- Known limitations and reproduction instructions.

## Dataset separation

- Training data is used to fit model parameters.
- Validation data is used for model selection and iteration.
- Test data is held out for final evaluation.
- Do not tune thresholds, hyperparameters, or preprocessing against the test set.
- Check for duplicate or near-duplicate leakage across splits.

## Detection metrics

When relevant, report precision, recall, and mean average precision with the IoU thresholds and averaging convention stated. Include per-class results where meaningful. Report inference speed with hardware, batch size, image dimensions, and measurement method.

A metric without its evaluation context is incomplete.

## Error analysis

Inspect false positives and false negatives. Where possible, group failures by lighting, scale, pose, occlusion, background, image quality, and class. Include representative examples only when their licenses and privacy constraints permit publication.

## Claims

Distinguish measured results from hypotheses and aspirations. Never imply broad real-world performance from a small or narrow dataset.
