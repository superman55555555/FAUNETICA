# How FAUNETICA Is Organized

This guide explains where work belongs, how projects relate, and which evidence is required before a result can be called validated.

## 1. One lab, separate projects

FAUNETICA is the research initiative. Each project owns its task, data protocol, implementation, tests, and experiment records.

| Project | Research scope | Status |
|---|---|---|
| [RodentAI](../projects/rodentai/README.md) | Rodent detection in images | First active implementation |
| [CanineAI](../projects/canineai/README.md) | Canine detection and recognition | Planned |
| [FelineAI](../projects/felineai/README.md) | Feline detection and recognition | Planned |
| [FaunaVision](../projects/faunavision/README.md) | Methods spanning animal groups | Long-term direction |

Only RodentAI currently has an implementation workflow. Project names and pages are not evidence that a trained model exists.

## 2. Repository map

- `.github/` — issue forms, pull-request guidance, and automated quality checks.
- `docs/` — lab-wide architecture, research standards, data governance, and roadmap.
- `projects/<name>/` — project-specific code, tests, configuration, and operating instructions.
- `research/` — research material shared across projects.
- `templates/` — consistent records for datasets, experiments, models, and decisions.

Do not create a directory until there is real content or a concrete implementation need for it. A folder is not a feature.

## 3. Source-of-truth rules

- Code and tests define current software behavior.
- Dataset cards and manifests identify the exact data used.
- Experiment records connect a result to data, code, settings, and environment.
- Evaluation reports support model-performance claims.
- The roadmap describes intended work, not completed functionality.
- Documentation must be corrected when it disagrees with implementation.

## 4. Traceability of a model result

A result should be traceable through this chain:

**Source and license → dataset version → split manifest → audit report → training configuration → code revision → training run → evaluation → error analysis → model artifact → release record.**

If a link is missing, label the result exploratory or incomplete. Do not silently fill gaps with assumptions.

## 5. Data and artifact storage

GitHub is for source code, tests, small manifests, and useful documentation—not large image collections or model weights by default.

- Keep safe-to-publish metadata, checksums, and dataset cards in the repository.
- Store large data and weights in approved storage with appropriate access controls.
- Record version, source, license, checksum, and retrieval instructions.
- Never commit credentials, private data, or assets without permission.
- The repository's MIT license does not automatically cover datasets, images, pretrained weights, or third-party assets.

## 6. Shared code

Do not create a shared package for hypothetical future reuse. Extract common code only when at least two active projects need the same behavior and a stable interface plus tests will reduce maintenance.

## 7. Engineering quality gates

RodentAI's current automated workflow tests Python 3.10–3.15. It runs Ruff formatting and lint checks, pytest with a coverage threshold, dependency and static-security checks, source/wheel packaging checks, and platform smoke tests. Linux and Windows have passed in the recorded baseline; macOS was still queued in the latest expanded run at the time of the last QA update. Check the latest GitHub Actions run before treating any platform as currently green.

These checks establish software behavior for the tested environments. They do not audit the original research dataset or validate model performance. Android and iOS are not currently in the compatibility matrix; see the [mobile workflow and support status](MOBILE_WORKFLOW.md).

Before a dataset is used for training, run the [RodentAI dataset audit](../projects/rodentai/docs/DATASET_AUDIT.md), inspect examples manually, verify provenance, and check for leakage beyond exact duplicate files.

## 8. Project maturity

- **Planned:** scope or idea exists; implementation is not available.
- **In development:** implementation work is underway.
- **Experimental:** a prototype or run exists, but reliability is not established.
- **Tested:** specified software checks pass for a stated revision.
- **Validated:** the intended task has been evaluated using an appropriate, documented method.
- **Released:** a versioned artifact is available with instructions, license information, evaluation evidence, and limitations.

Passing CI means the tested code paths passed. It does not validate a dataset or prove model accuracy.
