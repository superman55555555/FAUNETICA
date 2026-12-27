# FAUNETICA

<p align="center">
  <strong>Animal Intelligence Lab</strong><br>
  <em>Building AI that understands the animal world.</em>
</p>

<p align="center">
  <strong>Computer Vision · Machine Learning · Animal Research</strong>
</p>

---

FAUNETICA is an independent research and engineering initiative exploring computer vision and machine learning for understanding the animal world.

We build useful, reproducible tools for animal detection, recognition, and visual research. The lab is organized as a focused monorepo: shared standards at the root, independent research tracks under `projects/`, and evidence-backed experiments throughout.

> **Our standard:** evidence over hype. We publish what has been built and measured, make limitations visible, and treat planned work as planned.

## Research projects

| Project | Focus | Status |
|---|---|---|
| 🐭 [RodentAI](projects/rodentai/README.md) | Rodent detection and recognition | **Active first project** |
| 🐶 [CanineAI](projects/canineai/README.md) | Canine detection and recognition | Planned |
| 🐱 [FelineAI](projects/felineai/README.md) | Feline detection and recognition | Planned |
| 🧬 [FaunaVision](projects/faunavision/README.md) | General animal-vision research | Long-term direction |

Project names define areas of work; they are not claims of finished or production-ready models.

## What we work on

- Computer vision and object detection
- Dataset quality, annotation, and governance
- Model training, evaluation, and error analysis
- Reproducible machine-learning experiments
- Animal-focused visual recognition research

## Repository map

```text
FAUNETICA/
├── .github/                 # Issue templates, pull requests, and CI
├── docs/                    # Lab-wide architecture and research standards
├── projects/                # Independent research tracks
│   ├── rodentai/             # Package, scripts, configs, tests, and docs
│   ├── canineai/
│   ├── felineai/
│   └── faunavision/
├── research/                # Cross-project literature and benchmarks
├── shared/                  # Reusable components, when justified
├── tools/                   # Maintainer utilities
├── templates/               # Dataset, experiment, model, and ADR templates
└── examples/                # Reproducible examples
```

See [the architecture](docs/ARCHITECTURE.md) for repository boundaries and [the roadmap](docs/ROADMAP.md) for planned milestones.

## First working research workflow: RodentAI

RodentAI now includes an initial Python package and working engineering entry points:

- YOLO dataset structure and annotation validator.
- JSON audit reports and non-zero exit status on validation errors.
- Config-driven Ultralytics training entry point.
- Checkpoint evaluation entry point.
- Synthetic unit tests and a GitHub Actions test workflow.

Start with the [RodentAI guide](projects/rodentai/README.md). The dataset audit can be run with:

```bash
cd projects/rodentai
python -m pip install -e ".[dev]"
pytest
rodentai audit-dataset --root /path/to/rodent-dataset --json audit-report.json
```

The starter workflow is implemented, but it has not yet been validated against the original RodentAI dataset in this repository session. No model accuracy or production-readiness claim is made.

## Research integrity

Every meaningful result should be traceable from its data source and dataset version through training configuration, evaluation, and released artifact.

- Keep train, validation, and test data separate.
- Report metrics with their dataset, split, thresholds, and evaluation method.
- Track dataset provenance, licenses, and known limitations.
- Do not commit secrets, restricted data, or large model artifacts.
- Distinguish planned, experimental, validated, and released work.

Read the [research standards](docs/RESEARCH_STANDARDS.md) and [data governance policy](docs/DATA_GOVERNANCE.md).

## Contributing

Contributions are welcome when they improve the research, engineering, documentation, or reproducibility of the project.

- [Contributing guide](CONTRIBUTING.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Security policy](SECURITY.md)
- [Citation information](CITATION.cff)

## License

Unless a file or dataset states otherwise, repository software and documentation are provided under the [MIT License](LICENSE). Dataset and third-party asset licenses remain separate and must be respected.

---

<p align="center"><strong>One vision. Every species.</strong></p>
