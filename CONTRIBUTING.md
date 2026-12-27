# Contributing to FAUNETICA

Thanks for your interest in improving FAUNETICA. The project is early-stage, so clear evidence, careful documentation, and small reviewable changes matter more than volume.

## Before opening a change

1. Read the project README and the relevant documentation in `docs/`.
2. Check existing issues and pull requests to avoid duplicate work.
3. For substantial changes, open an issue first and describe the problem, proposed approach, and trade-offs.
4. Never commit credentials, private data, restricted datasets, or model weights without explicit approval and a documented distribution plan.

## Development principles

- Keep changes focused and explain why they are needed.
- Prefer readable, maintainable code over clever shortcuts.
- Add tests when behavior can be tested.
- Record dataset versions, experiment settings, and evaluation methodology.
- Do not present unmeasured performance as fact.
- Update documentation when interfaces, workflows, or project status change.

## Pull request checklist

- [ ] The change has a clear purpose and scope.
- [ ] Documentation is updated where needed.
- [ ] Tests or validation steps are included, or the reason they are not applicable is stated.
- [ ] No secrets, private data, or unlicensed assets are included.
- [ ] Claims and metrics are reproducible and properly contextualized.

## Research contributions

For dataset, training, or evaluation changes, include the dataset version, split, configuration, evaluation method, and relevant limitations. Never tune against the held-out test set.

## License

By contributing, you agree that your contributions are provided under the repository's MIT License unless a different written agreement applies.
