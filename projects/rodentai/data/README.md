# RodentAI Data

This directory is for dataset metadata, version manifests, checksums, and dataset cards—not raw image archives by default.

## Current recorded notes

Historical project notes list one class, `Mouse`, and 260 images split into 228 training, 21 validation, and 11 test images.

These numbers have not been independently checked against the source files. No verified dataset manifest or complete dataset card is currently published here. Do not rely on the counts for a research claim until the exact dataset version has been audited.

## Required before publishing results

- Create a versioned dataset card using [the shared template](../../../templates/dataset-card.md).
- Record source, license, attribution, and permitted uses.
- Freeze split membership and check exact duplicates automatically.
- Review near-duplicates and possible leakage by animal, camera, or recording session.
- Record class definitions, annotation format, and quality-review results.
- Keep test data held out from model and threshold tuning.

Do not upload dataset images here unless redistribution rights and the storage strategy have been reviewed.
