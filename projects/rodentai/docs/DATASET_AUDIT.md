# RodentAI Dataset Audit

The audit is a read-only preflight check for the expected YOLO object-detection layout. It catches common structural and annotation problems before training. It does **not** determine whether an animal has been labeled correctly.

## Install

From `projects/rodentai`:

```bash
python -m pip install -e ".[dev]"
```

Pillow is installed as a core dependency because the audit verifies that image files can actually be decoded.

## Expected dataset layout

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

Training and validation directories are required. The test split is strongly recommended; if it is absent, the audit reports a warning. A missing label file is also a warning because YOLO datasets may intentionally contain negative images with no objects.

## Run an audit

```bash
rodentai audit-dataset --root /path/to/rodent-dataset
```

Use a separate YAML file and save a report:

```bash
rodentai audit-dataset \
  --root /path/to/rodent-dataset \
  --yaml /path/to/rodent-dataset/data.yaml \
  --json reports/dataset-audit.json
```

To make CI or a release checklist reject warnings too:

```bash
rodentai audit-dataset --root /path/to/rodent-dataset --fail-on-warnings
```

Exit codes: `0` means no errors (or no warnings when strict mode is enabled); `1` means errors were found, or strict mode rejected warnings. Invalid command-line usage is handled by argparse.

## What is checked

- Dataset root and YAML file exist and can be read.
- YAML mappings reject duplicate keys instead of silently overwriting earlier values.\n- `names` is a non-empty list, or a mapping with contiguous class IDs starting at zero.
- If `nc` is present, it matches the number of class names.
- Required train/validation image and label directories exist and contain images.
- Supported image files can be decoded by Pillow.
- Each non-empty YOLO label row has five numeric values.
- Class IDs are finite integers within the configured class range.
- Coordinates and dimensions are finite and normalized to 0..1.
- Bounding-box width and height are greater than zero.
- The complete bounding box stays within the normalized image boundaries (0..1).
- YAML class IDs remain unique after integer normalization; ambiguous keys are rejected.
- Exact duplicate image bytes are not shared across train, validation, and test.
- Missing image-label pairs and orphan label files are reported.

## Severity and limitations

Errors make the report fail. Warnings are findings that require human review but can be legitimate, such as a negative image without a label file or an absent optional test split.

The audit does not:
- verify that bounding boxes tightly or correctly cover the animal;
- identify mislabeled species or ambiguous examples;
- detect near-duplicates or visually similar frames;
- prove that splits are independent by animal, camera, location, or recording session;
- establish dataset provenance, license rights, consent, or privacy compliance;
- measure model accuracy or real-world performance.

Training and evaluation entry points also run this audit automatically and stop when errors are found. That preflight does not replace manual review. Inspect images and annotations, verify provenance and licensing, and record a dataset version before training. See [Data Governance](../../../docs/DATA_GOVERNANCE.md) and the [Dataset Protocol](DATASET_PROTOCOL.md).
