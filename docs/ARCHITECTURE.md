# FAUNETICA Architecture

## 1. System overview

FAUNETICA is organized as a research-oriented monorepo. The root repository contains shared governance and documentation; each animal-focused project owns its own task definition, data records, experiments, implementation, and releases.

### Project boundaries

| Area | Responsibility | Current maturity |
|---|---|---|
| RodentAI | Rodent detection and recognition | First active research project |
| CanineAI | Canine detection and recognition | Planned |
| FelineAI | Feline detection and recognition | Planned |
| FaunaVision | General animal-vision research | Long-term direction |

These names describe project scopes. They do not imply that trained, validated, or production-ready models exist.

## 2. Repository boundaries

- `docs/`: lab-wide architecture, standards, governance, and decisions.
- `projects/<project>/`: project-specific code, configs, tests, dataset records, experiments, and model documentation.
- `shared/`: reusable components only after multiple projects demonstrate a real need.
- `research/`: cross-project literature notes and benchmark methodology.
- `tools/`: maintainer utilities for dataset inspection and annotation workflows.
- `.github/`: issue and pull-request workflows and repository automation.

Do not create abstractions merely to fill folders. A component belongs in `shared/` only when reuse is demonstrated and its interface is stable.

## 3. Evidence chain

Every published result should be traceable:

**Source → dataset version → split → configuration → training run → evaluation → artifact → release.**

Identifiers should be stable and human-readable. Experiment records must point to the exact dataset and configuration used.

## 4. Data and artifact strategy

- Keep small metadata, schemas, manifests, and documentation in Git.
- Do not commit raw or processed datasets by default.
- Do not commit model checkpoints or generated training artifacts by default.
- Use external storage or Git LFS only after evaluating access, cost, licensing, and repository limits.
- Store checksums and version references so artifacts can be verified.

## 5. Implementation strategy

Build the first complete, reproducible workflow in RodentAI before extracting shared infrastructure. Add CI when executable code and stable checks exist; avoid workflows that are decorative or permanently failing.

## 6. Status vocabulary

- **Planned:** intended, not implemented.
- **Experimental:** implementation exists but is not yet validated.
- **Validated:** evaluated using documented, appropriate data and methodology.
- **Released:** versioned artifact with usage instructions, license information, and limitations.
