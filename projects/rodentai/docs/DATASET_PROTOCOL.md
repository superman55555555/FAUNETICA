# RodentAI Dataset Protocol

## Purpose

This protocol defines the minimum evidence required before a dataset snapshot is used for training or cited in a model evaluation.

## Expected layout

```text
rodent-dataset/
├── data.yaml
├── images/
│   ├── train/
│   ├── val/
│   └── test/
└── labels/
    ├── train/
    ├── val/
    └── test/
```

Images and labels share relative paths and filenames. Labels use YOLO detection rows:

`class_id x_center y_center width height`

Coordinates and dimensions are normalized to 0..1. Width and height must be positive. Class IDs start at zero and match the class names in the dataset YAML.

## Required procedure

1. Confirm source, license, attribution, permitted use, and privacy conditions.
2. Freeze the dataset version and split membership.
3. Run the [dataset audit](DATASET_AUDIT.md) and save its JSON report.
4. Investigate every error and warning. An image without a label may be an intentional negative sample, but this must be explicit.
5. Check exact duplicates automatically and review near-duplicates or shared recording sources manually.
6. Inspect a representative random sample of images and annotations.
7. Record counts, class balance, collection conditions, and known gaps in a dataset card.
8. Preserve a checksum or manifest so the exact snapshot can be identified later.

## Split discipline

Use training data to fit parameters and validation data to select models and tune hyperparameters. Keep the test split untouched until final evaluation. If test data is inspected to guide changes, it is no longer a clean final holdout.

When images come from the same animal, video, camera, session, or location, consider whether the split must be grouped by that source to prevent leakage. Exact file-hash checks alone cannot detect all forms of leakage.

## Current baseline note

The project has historical notes listing 228 training, 21 validation, and 11 test images for one class, `Mouse`. These counts are not verified. Confirm them against the actual source dataset and a versioned manifest before treating them as a reproducible dataset release.
