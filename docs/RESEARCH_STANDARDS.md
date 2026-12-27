# Research Standards

These standards make results understandable, reproducible, and appropriately limited. They apply to every FAUNETICA project.

## 1. Record each meaningful experiment

An experiment record should identify:

- The research question and hypothesis.
- Dataset name, version, source, license, and checksum or manifest reference.
- Exact train, validation, and test split identifiers.
- Code commit and complete training configuration.
- Model architecture and pretrained weights, including their source and license.
- Python, framework, dependency, driver, and relevant hardware versions.
- Random seeds and determinism settings.
- Training duration, stopping conditions, and selected checkpoint.
- Evaluation command, split, metrics, and thresholds.
- Error examples, known limitations, and reproduction steps.

If essential details are missing, call the result exploratory—not reproducible or validated.

## 2. Protect split independence

- **Training data** is used to fit model parameters.
- **Validation data** is used to select checkpoints and tune settings.
- **Test data** is held back for final evaluation.

Do not repeatedly tune against the test set. If test results influence model choices, that test set is no longer an untouched final holdout.

File-level duplicate checks are useful but insufficient. Where metadata permits, also check near-duplicates and shared animals, recording sessions, cameras, locations, or video sequences across splits. Split by the underlying independent subject or collection unit when that is necessary to prevent leakage.

## 3. Validate data before training

Before a run:

1. Verify source, license, attribution, permitted use, and privacy conditions.
2. Freeze the dataset version and split manifest.
3. Run the project-specific structural and annotation audit.
4. Investigate every error and warning.
5. Inspect a representative sample of images and annotations.
6. Record class balance, collection conditions, and known gaps.

Automated checks cannot establish that an animal was labeled correctly. Human review remains necessary.

## 4. Report metrics with context

For object detection, report relevant measures such as:

- Precision and recall.
- mAP at stated IoU thresholds (for example, mAP50 and mAP50-95).
- Per-class results when multiple classes exist.
- Confusion or error summaries where the task supports them.

Always state dataset version, split, image size, confidence and IoU thresholds, averaging method, and evaluation implementation. Do not compare numbers produced under materially different settings as if they were directly equivalent.

For speed claims, include hardware, runtime, image dimensions, batch size, warm-up policy, and measurement method.

## 5. Analyze failures

Review false positives and missed objects, not just aggregate scores. Where possible, group failures by lighting, object size, pose, occlusion, background, image quality, camera, environment, and species or class.

A high aggregate score can hide systematic failures in a small but important subgroup.

## 6. Make claims proportional to evidence

Do not claim universal animal, breed, or species recognition from a narrow dataset. Do not call a model validated because software tests pass or a demo looks convincing.

Keep these states distinct:

- Idea or planned scope.
- Working software.
- Experimental model run.
- Measured result on a named dataset and split.
- Independently evaluated result with error analysis.
- Released model with version, license, instructions, and limitations.

## 7. Preserve negative results

Record failed runs, unexpected behavior, and changes to data or configuration when they affect interpretation. Do not selectively publish only favorable experiments while presenting them as the complete evidence.
