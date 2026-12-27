# Changelog

All notable repository and project changes are documented here.

This file tracks repository and engineering changes. A tooling or documentation update does not, by itself, mean that an AI model has been trained, validated, or released.

## [Unreleased]

### Added
- Added Windows and macOS compatibility smoke tests on Python 3.12, alongside the six-version Linux matrix.
- Added Bandit static security scanning and pip-audit dependency vulnerability checks.
- Pinned the Ruff formatter/linter to 0.17.8 so formatting does not drift with unreviewed upstream releases.
- Expanded the RodentAI CI matrix to Python 3.10–3.15 while preserving the declared Python 3.10 minimum.
- Added Ruff formatting enforcement alongside linting.
- Added source-distribution validation with Twine, clean wheel installation, dependency consistency checks, and CLI smoke testing.
- Pinned GitHub Actions to verified full-length upstream commit SHAs.
- Added job timeouts to keep CI failures bounded and visible.
- Added regression coverage for bounding boxes extending beyond image boundaries, ambiguous YAML class IDs, and duplicate YAML mapping keys.
- Added weekly Dependabot update checks for Python dependencies and GitHub Actions.
- Added strict YOLO dataset auditing for duplicate YAML keys, image decoding, class-map consistency, annotation values, split structure, and exact cross-split duplicate images.
- Added JSON audit reports and an optional fail-on-warnings mode.
- Expanded RodentAI synthetic regression tests to 30 cases, including CLI behavior, bounding-box geometry, duplicate YAML keys, and dataset-audit edge cases.
- Added a dedicated dataset-audit guide with commands, exit codes, severity rules, and explicit limitations.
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
