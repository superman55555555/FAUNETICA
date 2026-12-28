# FAUNETICA Documentation

Start with the guide that matches what you want to do. You do not need to read every document.

## I'm new here

1. [Project homepage](../README.md) — what FAUNETICA is and what currently exists.
2. [Vision](VISION.md) — research purpose and principles.
3. [Roadmap](ROADMAP.md) — completed engineering, current priorities, and future work.
4. [Architecture](ARCHITECTURE.md) — repository structure and boundaries between projects.

## I want to use FAUNETICA from a phone

- [Mobile workflow and support status](MOBILE_WORKFLOW.md) — what can be done from a phone, what requires a cloud runtime or computer, and what is not yet supported.

## I want to use or contribute code

- [Contributing](../CONTRIBUTING.md) — setup expectations and pull-request checklist.
- [RodentAI quick start](../projects/rodentai/README.md) — install, test, audit, train, and evaluate.
- [RodentAI dataset audit](../projects/rodentai/docs/DATASET_AUDIT.md) — exact checks, commands, exit codes, and limitations.
- [RodentAI dataset protocol](../projects/rodentai/docs/DATASET_PROTOCOL.md) — required checks before training or publishing results.
- [Experiment workflow](../projects/rodentai/docs/EXPERIMENT_WORKFLOW.md) — how to run and document an experiment.

## I am reviewing research quality

- [Research standards](RESEARCH_STANDARDS.md) — split discipline, metrics, error analysis, and claim boundaries.
- [Data governance](DATA_GOVERNANCE.md) — provenance, licenses, privacy, and storage.
- [Dataset and experiment templates](../templates/) — consistent records for research artifacts.
- [Decision records](decisions/README.md) — durable technical decisions and their rationale.

## Which source should I trust?

- **Implementation:** current source code and tests show what the software does.
- **Research claims:** experiment records, dataset versions, and evaluation reports provide evidence.
- **Roadmap:** describes intended work; it is not proof of implementation.
- **Policies:** describe the standards contributors are expected to follow.

If documentation and code disagree, the implementation determines current behavior. Open an issue with the mismatch rather than assuming an undocumented feature exists.
