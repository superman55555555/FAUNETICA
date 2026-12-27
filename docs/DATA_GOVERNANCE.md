# Data Governance

Animal imagery and annotations must be handled with the same care as any other research asset.

## Before using a dataset

Record:
- Dataset name, version, source, and access date.
- License and permitted uses, including redistribution and commercial-use limits.
- Required attribution and citation.
- Collection method and known collection limitations.
- Classes, annotation format, and split definitions.
- Whether images may contain people, addresses, vehicle plates, or other personal information.
- Known consent, privacy, or removal constraints.

## Dataset quality

- Check annotation consistency and class definitions.
- Check duplicates and near-duplicates across splits.
- Document class imbalance and missing coverage.
- Keep a versioned manifest and change log.
- Do not silently replace data used by a published experiment.

## Storage

Do not commit large datasets to the repository by default. Keep metadata and reproducibility manifests in Git; store data in an appropriately permissioned location. Use checksums where practical.

## Privacy and takedown

Do not publish personal or sensitive information. If a valid removal request or licensing concern is received, pause affected distribution and investigate before continuing to use or redistribute the material.

## Model outputs

Predictions can be wrong. Clearly communicate confidence limitations and unsupported conditions. Do not present animal identification as certain when the model has not been validated for that task.
