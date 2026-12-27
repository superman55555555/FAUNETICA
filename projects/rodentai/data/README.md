# RodentAI Data

This directory contains dataset metadata and manifests only—not raw image archives by default.

## Current recorded baseline

The initial recorded snapshot has one class, `Mouse`, with 228 training images, 21 validation images, and 11 test images (260 images total; 260 corresponding labels were recorded).

This count is a project note, not a complete dataset card. The source, license, permitted use, collection details, annotation quality, and exact version still need to be verified and documented.

## Required before publishing results

- Create a versioned dataset card using [the shared template](../../../templates/dataset-card.md).
- Record source, license, attribution, and allowed uses.
- Freeze split membership and check for duplicate/near-duplicate leakage.
- Record class definitions, annotation format, and quality checks.
- Keep test data held out from model and threshold tuning.

Do not upload dataset images here unless redistribution rights and storage strategy have been reviewed.
