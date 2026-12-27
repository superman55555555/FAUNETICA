# Dataset and Data Governance

A dataset is not automatically safe or legal to use just because it can be downloaded. Before using or publishing animal images, understand where they came from and what permissions apply.

## 1. Check permissions first

For every dataset, record:

- Name, version, source, and date accessed.
- Creator or maintainer, when known.
- License and allowed uses.
- Whether commercial use or redistribution is allowed.
- Required attribution and citation.
- Any restrictions, removal rules, or access conditions.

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

For important files, record a version and checksum so that users can verify they have the intended data.

## 5. Keep licenses separate

The repository's software license does not automatically apply to datasets, images, pretrained models, or third-party assets. Each resource must follow its own license and attribution requirements.
