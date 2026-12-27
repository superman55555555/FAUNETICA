# RodentAI

<sub>FAUNETICA · Animal Intelligence Lab</sub>

**RodentAI is the first active FAUNETICA research project**, focused on detecting rodents in images and building a reliable path toward broader rodent recognition.

## Mission

Develop a reproducible computer-vision pipeline for rodent detection, evaluate it honestly, and improve robustness across real-world conditions.

## Current baseline

The currently recorded dataset snapshot contains one class, `Mouse`:

| Split | Images | Labels |
|---|---:|---:|
| Train | 228 | 228 |
| Validation | 21 | 21 |
| Test | 11 | 11 |
| **Total** | **260** | **260** |

This is a small initial dataset. It is not sufficient evidence of broad generalization. Dataset provenance, license, class scope, and annotation quality must be documented before making public performance claims.

## Research priorities

1. Audit image and annotation quality.
2. Check duplicates and split leakage.
3. Freeze and identify the baseline dataset version.
4. Establish repeatable training and evaluation.
5. Report precision, recall, mAP with explicit IoU thresholds, and inference speed.
6. Analyze false positives and false negatives across lighting, scale, pose, occlusion, and background.
7. Expand dataset diversity before claiming robust performance.

## Project structure

- `docs/` — task definition, dataset notes, and evaluation protocol.
- `configs/` — versioned training and evaluation configurations.
- `src/` — implementation, added when the pipeline is ready.
- `tests/` — automated checks for implemented behavior.
- `experiments/` — experiment records based on the shared template.

## Status

**Experimental / baseline stage.** No production-readiness or broad accuracy claim is made here.

## Research records

Use the shared [dataset card](../../templates/dataset-card.md), [experiment record](../../templates/experiment-record.md), and [model card](../../templates/model-card.md) templates.
