# How FAUNETICA Is Organized

This document explains where things belong and why. The goal is to keep the project understandable and easy to maintain.

## 1. One lab, separate research projects

FAUNETICA is the overall research initiative. Each project has its own purpose and should only contain work that supports that purpose.

| Project | Purpose | Status |
|---|---|---|
| [RodentAI](../projects/rodentai/README.md) | Rodent detection and recognition | First active project |
| [CanineAI](../projects/canineai/README.md) | Canine detection and recognition | Planned |
| [FelineAI](../projects/felineai/README.md) | Feline detection and recognition | Planned |
| [FaunaVision](../projects/faunavision/README.md) | Research across animal groups | Long-term direction |

Only RodentAI currently has an implementation workflow in this repository. The other project pages describe intended research, not working products.

## 2. Where to find things

- `.github/` — issue forms, pull-request guidance, and automated checks.
- `docs/` — rules and explanations that apply to the whole lab.
- `projects/<name>/` — code, tests, settings, and instructions for one project.
- `research/` — research material relevant to more than one project.
- `templates/` — starting points for dataset, experiment, and model records.

A folder is not a feature. We add structure when there is real material to put there, not just to make the repository look bigger.

## 3. How a result should be traceable

A model result is meaningful only when someone can follow the evidence behind it:

**Data source → dataset version → data split → training settings → code version → training run → evaluation → model file → release.**

If an important link is missing, the result must be described as incomplete or exploratory.

## 4. Datasets and large files

GitHub is for source code and small, useful documentation—not a dumping ground for image collections or model weights.

- Keep dataset descriptions, small manifests, and checksums in the repository when safe to publish.
- Store large datasets and model files in an approved location with controlled access.
- Record the version, license, source, and checksum for external files.
- Never upload private data, credentials, or material without permission.
- Do not assume that the repository's MIT license also covers datasets or third-party assets.

## 5. When shared code belongs in `shared/`

Do not move code there just because it might be useful one day. First, at least two active projects must need the same behavior. Then extract it only if a stable interface and tests make maintenance easier.

## 6. Project maturity

Use these terms consistently:

- **Planned:** an idea or defined scope; implementation is not available.
- **In development:** implementation work is underway.
- **Experimental:** a prototype or run exists, but reliability is not established.
- **Tested:** specified software checks pass for a stated revision.
- **Validated:** the intended task has been evaluated using an appropriate, documented method.
- **Released:** a versioned artifact is available with instructions, license information, and limitations.

Passing CI means the tested code paths passed. It does not validate a dataset or prove model accuracy.
