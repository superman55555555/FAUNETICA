# Dataset and Data Governance

A dataset is not automatically safe or legal to use just because it can be downloaded. Before using or publishing animal images, understand where they came from and what permissions apply.

## 1. Check permissions first

For every dataset, record:
- Name, version, source, and date accessed.
- Creator or maintainer, when known.
- License and allowed uses.
- Whether commercial use or redistribution is allowed.
- Required attribution and citation.
- Restrictions, removal rules, or access conditions.

If the license is missing or unclear, do not assume the data can be redistributed or used commercially.

## 2. Describe what the data contains

Record:
- Animal classes and their exact meanings.
- Annotation format and labeling instructions.
- Number of images and annotations in each split.
- How training, validation, and test splits were created.
- Known gaps, class imbalance, and collection limitations.
- Changes made between dataset versions.

Do not silently replace images or labels used in a published experiment.

## 3. Check quality and privacy

- Look for incorrect, inconsistent, or missing labels.
- Check for duplicate images across data splits.
- Document image-quality problems and missing conditions.
- Check whether images contain people, faces, addresses, license plates, or other personal information.
- Do not publish personal or sensitive information.

If a privacy or licensing concern is reported, pause the affected publication or distribution while it is investigated.

## 4. Store data responsibly

Do not put large datasets or model weights into ordinary Git history by default. Use storage with suitable access controls and document where the files live.

For important files, record a version and checksum so users can verify they have the intended data.

## 5. Keep licenses separate

The repository's software license does not automatically apply to datasets, images, pretrained models, or third-party assets. Each resource must follow its own license and attribution requirements.


## 6. Protect credentials and notebook outputs

- Never hard-code API keys, access tokens, passwords, or private URLs in notebooks, source files, screenshots, or experiment manifests.
- Use environment variables or the notebook platform's secret manager (for example, Colab Secrets).
- Do not print credentials in cell output. Clear outputs before sharing or archiving a notebook.
- Rotate any credential that has been embedded in a notebook or otherwise exposed beyond its intended secret store.
- Check both notebook source cells and saved outputs; secrets can remain in either.
- Keep private experiment logs and notebook exports out of the public repository unless they have been reviewed and sanitized.
