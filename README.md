# FAUNETICA

<p align="center">
  <strong>Animal Intelligence Lab</strong><br>
  <em>Building AI that understands the animal world.</em>
</p>

<p align="center">Computer Vision · Machine Learning · Animal Research</p>

---

**FAUNETICA is an independent research project exploring how computer vision can help detect and study animals.** We build software, test ideas, and publish results with clear explanations of what has—and has not—been proven.

Our rule is simple: **show the evidence, explain the limits, never promise what has not been built.**

## Projects

| Project | What it studies | Current status |
|---|---|---|
| 🐭 [RodentAI](projects/rodentai/README.md) | Detecting rodents in images | **Active first project** |
| 🐶 [CanineAI](projects/canineai/README.md) | Dog detection and recognition | Planned |
| 🐱 [FelineAI](projects/felineai/README.md) | Cat detection and recognition | Planned |
| 🧬 [FaunaVision](projects/faunavision/README.md) | Research into computer vision across animal groups | Long-term research direction |

These names describe areas of research. They do not mean that finished or production-ready AI models are available.

## What exists today?

The first working engineering tools are being developed in RodentAI:

- A tool that checks whether a YOLO-format dataset is structured correctly.
- Checks for missing image/label pairs and invalid bounding-box annotations.
- A command that can save an audit report as JSON.
- Starter scripts for model training and evaluation.
- Automated tests for common dataset-format errors.

**Important:** these tools have not yet been independently verified against the original RodentAI dataset in this repository session. No model accuracy, real-world reliability, or production readiness is claimed.

## Start here

- New to FAUNETICA? Read this page, then [our vision](docs/VISION.md).
- Want to understand how the repository is organized? Read [the architecture](docs/ARCHITECTURE.md).
- Want to see what is planned next? Open [the roadmap](docs/ROADMAP.md).
- Want to work on the first project? Follow the [RodentAI guide](projects/rodentai/README.md).
- Want to contribute? Read [CONTRIBUTING.md](CONTRIBUTING.md).

## Repository layout

```text
FAUNETICA/
├── .github/       GitHub issue templates and automated checks
├── docs/          Lab-wide documentation and research rules
├── projects/      RodentAI, CanineAI, FelineAI, and FaunaVision
├── research/      Research notes and benchmark methodology
├── templates/     Templates for documenting datasets and experiments
└── README.md      Project homepage
```

Only directories with a current purpose are maintained. Project-specific code and instructions live inside that project's folder.

## How we work

1. **Understand the data.** Find its source, license, limitations, and annotation rules.
2. **Check its quality.** Inspect labels, duplicates, and possible overlap between data splits.
3. **Build a baseline.** Keep the training setup and code version reproducible.
4. **Test honestly.** Evaluate on data that was not used to tune the model.
5. **Explain the result.** Publish metrics, examples of failures, and known limitations.
6. **Release carefully.** Provide clear usage instructions and licensing information.

A passing software test does not prove that an AI model is accurate. A good-looking demo does not prove that it works reliably in the real world.

## Research integrity

- Dataset sources, licenses, and restrictions must be documented.
- Training, validation, and test data must be kept separate.
- Metrics must include enough context to be understood and reproduced.
- Private data, credentials, and unlicensed material must not be published.
- Planned work must never be presented as an existing feature.

Read our [research standards](docs/RESEARCH_STANDARDS.md) and [data governance rules](docs/DATA_GOVERNANCE.md).

## Contributing

Useful contributions include code, tests, documentation, dataset-quality work, and careful research. Start with [CONTRIBUTING.md](CONTRIBUTING.md). Please do not upload private or restricted animal imagery without checking its permissions first.

## License

Repository software and documentation are provided under the [MIT License](LICENSE), unless a file says otherwise. **Datasets, images, pretrained weights, and third-party assets may have separate licenses.** The repository license does not grant rights to those materials.

---

<p align="center"><strong>One vision. Every species.</strong></p>
