# Roadmap

This roadmap describes intended work. A checked item means the result exists and has been verified; it does not imply model performance or production readiness.

## Phase 1 — Lab foundation

- [x] Create the public FAUNETICA repository.
- [x] Publish the project overview and vision.
- [x] Establish repository architecture and project boundaries.
- [x] Add contribution, conduct, security, and citation guidance.
- [x] Add research, data-governance, and reusable record templates.
- [x] Add issue and pull-request templates.
- [ ] Review the public documentation for consistency and completeness.
- [ ] Define a durable dataset and experiment versioning convention.

## Phase 2 — RodentAI baseline

- [ ] Confirm dataset provenance, license, and permitted use.
- [ ] Audit labels, image quality, duplicates, and split leakage.
- [ ] Publish a complete dataset card and frozen baseline manifest.
- [ ] Establish a reproducible training and evaluation pipeline.
- [ ] Report precision, recall, mAP with explicit IoU thresholds, and inference speed.
- [ ] Analyze false positives and false negatives across relevant conditions.
- [ ] Expand data diversity based on measured failure modes.
- [ ] Publish a model card and reproducible inference example when validated.

## Phase 3 — Additional research tracks

- [ ] Define CanineAI task scope, data requirements, and evaluation protocol.
- [ ] Define FelineAI task scope, data requirements, and evaluation protocol.
- [ ] Evaluate whether shared FaunaVision research is justified by evidence.
- [ ] Extract shared components only after real reuse is demonstrated.

## Phase 4 — Engineering maturity

- [ ] Add automated tests for implemented code.
- [ ] Add CI checks that match the actual codebase.
- [ ] Publish versioned software/model releases with changelogs.
- [ ] Add reproducible examples and benchmark reports.

## Status policy

Planned, experimental, validated, and released are distinct states. Never present a planned capability as implemented or an experimental result as validated.
