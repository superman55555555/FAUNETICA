# RodentAI Dataset Protocol

## Purpose

This protocol defines the minimum checks required before a dataset snapshot is used for training or cited in a model evaluation.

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

Images and labels must share relative paths and filenames; label files use the YOLO detection format:

`class_id x_center y_center width height`

Coordinates and dimensions are normalized to the range 0..1. Width and height must be positive. Class IDs are zero-based and must match `names` in the dataset YAML.

## Required checks

1. Confirm the dataset source, license, attribution, and permitted use.
2. Freeze the exact dataset version and split membership.
3. Run `rodentai audit-dataset --root /path/to/dataset`.
4. Investigate every error and warning. An image without a label may be an intentional negative sample, but this must be explicit.
5. Check duplicates and near-duplicates across train, validation, and test.
6. Review a random sample of images and annotations visually.
7. Record counts, class balance, and known gaps in the dataset card.

## Split discipline

Use training data to fit parameters and validation data to select models and tune hyperparameters. Keep the test split untouched until final evaluation. If test data is inspected to guide changes, it is no longer a clean final holdout.

## Current baseline note

The project has a recorded initial count of 228 training, 21 validation, and 11 test images for one class, `Mouse`. These counts must be confirmed against the actual source dataset and a versioned manifest before being treated as a reproducible dataset release.
