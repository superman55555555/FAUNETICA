# Contributing to FAUNETICA

Thanks for considering a contribution. FAUNETICA is an early-stage research project. We value small, reviewable changes, reproducible evidence, and honest limitations.

## Before you start

1. Read the [project overview](README.md).
2. Open the relevant project guide.
3. Check existing issues and pull requests.
4. For a substantial change, open an issue first and explain the problem and proposed approach.

## Local development: RodentAI

From `projects/rodentai`:

```bash
python -m pip install -e ".[dev]"
ruff format --check src tests scripts
ruff check src tests scripts
pytest --cov=rodentai --cov-report=term-missing
```

The CI workflow checks Python 3.10–3.15 with Ruff formatting, Ruff lint, and pytest coverage (80% minimum). It also includes Windows and macOS smoke-test jobs, Bandit static analysis, pip-audit dependency scanning, and source/wheel packaging checks. A local pass on one interpreter is useful, but the pull request must pass the complete workflow.

## What makes a good contribution?

- A focused change that solves a clear problem.
- Tests for new behavior and regression cases.
- Documentation that matches the actual implementation.
- Dataset-quality work with source and license information.
- Reproducible experiments with complete settings and limitations.

Prefer readable, maintainable code over clever shortcuts. Avoid adding dependencies unless they provide clear value.

## Data and model contributions

Before using or uploading images, datasets, pretrained weights, or other assets, verify their source and license. Do not commit credentials, private data, restricted datasets, or model weights without an approved distribution plan.

For research changes, record the dataset version, split, configuration, evaluation method, and known limitations. Never use a held-out test split to tune a model.

## Pull request checklist

- [ ] The change has a clear purpose and a focused scope.
- [ ] Tests cover new behavior and relevant failure cases.
- [ ] `ruff format --check src tests scripts` passes for RodentAI changes.\n- [ ] `ruff check src tests scripts` passes for RodentAI changes.
- [ ] Documentation and examples match the implementation.
- [ ] No secrets, private data, or unlicensed assets are included.
- [ ] Research claims are supported by reproducible evidence.

## License

Unless a different written agreement applies, contributions to repository software and documentation are provided under the repository's MIT License.
