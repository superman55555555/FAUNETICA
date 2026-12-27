# Research Standards

These rules help readers understand whether a result is trustworthy and whether another person can reproduce it.

## 1. Record every meaningful experiment

An experiment record should include:

- What question the experiment tries to answer.
- Which dataset and exact version were used.
- Which data split was used.
- The code revision and complete training settings.
- Model architecture and pretrained weights, if any.
- Software environment, hardware, and random seed where relevant.
- How training was run and when it stopped.
- Which evaluation script and metrics were used.
- Results, failure examples, limitations, and reproduction steps.

If these details are missing, describe the result as exploratory—not reproducible or validated.

## 2. Keep data splits separate

- **Training data** teaches the model.
- **Validation data** helps choose settings and checkpoints.
- **Test data** is held back for a final, independent check.

Do not repeatedly tune a model against the test set. If test results influence model choices, that test set is no longer an untouched final check.

Check for duplicate and near-duplicate images across splits. Otherwise, a model may appear to perform well because it has effectively seen the same image before.

## 3. Report metrics with context

For object detection, report relevant measures such as:

- Precision: how many predicted detections were correct.
- Recall: how many real objects the model found.
- mAP: a summary of detection quality across confidence and overlap criteria.

Always state the IoU threshold or thresholds, averaging method, dataset version, split, image size, and evaluation settings. Include per-class results when there is more than one class.

When reporting speed, include hardware, runtime, image dimensions, batch size, and measurement method. A speed number without this context is not useful for comparison.

## 4. Study mistakes, not just scores

Review false positives and missed objects. Where possible, group failures by lighting, object size, pose, occlusion, background, image quality, and camera conditions.

A single overall score can hide important weaknesses.

## 5. Make careful claims

Do not claim that a model recognizes every animal, breed, or species based on a narrow dataset. Do not call a model validated because its code tests pass or a demo looks convincing.

Clearly separate:
- an idea or hypothesis;
- an early experiment;
- a measured result;
- an independently evaluated result;
- a released model with documented limitations.
