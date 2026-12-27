# FAUNETICA Roadmap

This page shows the order of work. It is a plan, not a promise that every item is already implemented.

**Current focus: make the first RodentAI workflow trustworthy before starting more model projects.**

## 1. Repository foundation

- [x] Public repository and project overview.
- [x] Initial project pages and repository structure.
- [x] Lab-wide vision, architecture, and research guidance.
- [x] Contribution, security, and community guidance.
- [x] RodentAI starter package, dataset validator, training/evaluation scripts, and synthetic tests.
- [x] GitHub Actions workflow for the current RodentAI tests.
- [ ] Review all public documentation and remove outdated or duplicate guidance.
- [ ] Confirm the repository's licensing and attribution details.

## 2. Make the RodentAI dataset trustworthy

- [ ] Locate and confirm the exact dataset version.
- [ ] Verify its source, license, attribution, and permitted use.
- [ ] Run the validator against the real dataset.
- [ ] Visually inspect representative images and annotations.
- [ ] Check duplicate and near-duplicate images across train, validation, and test.
- [ ] Record a versioned dataset manifest and dataset card.

The previously recorded count is 260 images: 228 train, 21 validation, and 11 test, with one recorded class, `Mouse`. These figures are unverified notes until checked against the actual files.

## 3. Establish a reproducible baseline

- [ ] Pin and document the training environment.
- [ ] Choose a baseline model that fits the available hardware.
- [ ] Save the full configuration and code revision.
- [ ] Train using the training split and select settings using validation data.
- [ ] Evaluate on the held-out test split.
- [ ] Publish metrics with their evaluation settings and hardware context.
- [ ] Review false positives, false negatives, and failure conditions.

No accuracy target should be invented before a trustworthy baseline exists.

## 4. Make RodentAI useful and understandable

- [ ] Define supported input formats and model outputs.
- [ ] Add a simple, reproducible inference example.
- [ ] Measure speed on clearly stated hardware.
- [ ] Document known limitations and unsupported conditions.
- [ ] Release a model only when evaluation, licensing, and documentation are ready.

## 5. Expand research only when ready

- [ ] Define a concrete task and data requirements for CanineAI.
- [ ] Define a concrete task and data requirements for FelineAI.
- [ ] Assess FaunaVision only after specialized projects provide useful evidence.
- [ ] Extract shared code only when multiple active projects genuinely need it.

## How to read project status

A checked engineering task means the corresponding repository work exists. It does not mean a model is accurate or ready for real-world use. See [the project maturity definitions](ARCHITECTURE.md#6-project-maturity).
