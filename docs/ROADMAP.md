# FAUNETICA Roadmap

This roadmap separates completed repository engineering from research outcomes that still require evidence. A checked item means the corresponding work exists; it does not imply that a model is accurate or ready for deployment.

**Current priority: make RodentAI's data and baseline trustworthy before expanding into additional animal groups.**

## 1. Repository and engineering foundation

- [x] Public project overview and beginner-oriented documentation.
- [x] Monorepo structure and project status definitions.
- [x] Data governance, research standards, contribution, and security guidance.
- [x] RodentAI dataset-audit package and CLI.
- [x] Image readability, label-format, class-map, and exact cross-split duplicate checks.
- [x] Synthetic tests for common valid and invalid dataset cases.
- [x] GitHub Actions checks across Python 3.10, 3.11, and 3.12.
- [x] Ruff lint checks and pytest coverage reporting.
- [ ] Wheel build and installed CLI smoke test in CI (workflow added; awaiting successful run).
- [x] Weekly dependency update proposals for Python packages and GitHub Actions.
- [ ] Add release automation after package behavior and versioning stabilize.
- [ ] Review public documentation whenever implementation behavior changes.

## 2. Establish trustworthy RodentAI data

- [ ] Locate and confirm the exact source dataset and version.
- [ ] Verify license, attribution, permitted use, and redistribution terms.
- [ ] Run the auditor against the real dataset and archive the JSON report.
- [ ] Visually inspect representative images and annotations.
- [ ] Check near-duplicates and leakage by animal, camera, location, and recording session.
- [ ] Record class balance, collection conditions, and known gaps.
- [ ] Publish a versioned dataset card and split manifest.

Historical notes list 260 images (228 train, 21 validation, 11 test) and one class, `Mouse`. These counts remain unverified until matched to the actual dataset files.

## 3. Produce a reproducible baseline

- [ ] Pin the experiment environment and record hardware/software versions.
- [ ] Select a baseline appropriate to available compute.
- [ ] Save the complete training configuration and source revision.
- [ ] Train on train data and select settings using validation data.
- [ ] Evaluate once on the held-out test split.
- [ ] Report precision, recall, mAP, evaluation settings, and uncertainty where appropriate.
- [ ] Review false positives, false negatives, and failure conditions.

No accuracy target should be invented before a trustworthy baseline exists.

## 4. Make RodentAI useful

- [ ] Define supported input formats and output contract.
- [ ] Add a reproducible inference interface and example.
- [ ] Measure inference speed on stated hardware.
- [ ] Document known limitations and unsupported conditions.
- [ ] Release a model only when evaluation, licensing, and documentation are ready.

## 5. Expand only when there is evidence and capacity

- [ ] Define a concrete task and data requirements for CanineAI.
- [ ] Define a concrete task and data requirements for FelineAI.
- [ ] Reassess FaunaVision after specialized projects provide useful evidence.
- [ ] Extract shared code only when at least two active projects need the same stable behavior.
