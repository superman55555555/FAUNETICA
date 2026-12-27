# Changelog

All notable repository and project changes are documented here.

This file tracks repository and engineering changes. A tooling or documentation update does not, by itself, mean that an AI model has been trained, validated, or released.

## [Unreleased]

### Added
- Added regression coverage for bounding boxes extending beyond image boundaries and ambiguous YAML class IDs.
- Added a wheel-build and installed-CLI smoke test to GitHub Actions.
- Added weekly Dependabot update checks for Python dependencies and GitHub Actions.
- Added strict YOLO dataset auditing for image decoding, class-map consistency, annotation values, split structure, and exact cross-split duplicate images.
- Added JSON audit reports and an optional fail-on-warnings mode.
- Expanded RodentAI synthetic regression tests to 28 cases, including CLI behavior, bounding-box geometry, and dataset-audit edge cases.
- Added a dedicated dataset-audit guide with commands, exit codes, severity rules, and explicit limitations.
- Added a Python 3.10/3.11/3.12 CI matrix with Ruff linting and pytest coverage reporting with an enforced 80% minimum.
- Training and evaluation scripts now run the dataset audit before starting a model operation.

### Changed
- Tightened YOLO box geometry validation and reject duplicate class IDs after YAML key normalization.
- Evaluation now reports a clear installation command when the optional Ultralytics dependency is missing.
- Improved RodentAI onboarding, dataset protocol, experiment workflow, contribution instructions, documentation navigation, and roadmap.
- Added Pillow as a direct dependency for image integrity checks and aligned the package version at 0.2.0.
- Clarified that exact file duplicates are checked automatically, while near-duplicates and subject/session leakage still need additional review.

### Current project status
- RodentAI has stronger dataset-audit and software-quality tooling, but its original dataset and model performance are not yet independently verified.
- CanineAI and FelineAI are planned research tracks.
- FaunaVision is a long-term research direction.
- No production-ready model is claimed.
