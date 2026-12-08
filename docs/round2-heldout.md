# Round 2 — Frozen synthetic held-out evaluation

2026-12-08 | Apple Silicon M4, 16 GB unified memory.

## Executive finding
A fixed, cheaply trained character n-gram Naive Bayes baseline outperformed three pretrained non-generative models at this narrowly defined task. That is evidence for choosing the simplest sufficient technique, not evidence that classical models beat general AI on real-world tasks.

| Arm | Heldout correct / 720 | Accuracy | Group bootstrap 95% interval | Macro F1 | P95 warm ms |
|---|---:|---:|---:|---:|---:|
| Character 2–4 gram NB, dev-trained | 624 | 86.7% | 83.5–89.6% | .868 | .550 |
| Kev 0.8B Q8_0 | 381 | 52.9% | 47.9–58.1% | .542 | 113.14 |
| Laya Typed 421M | 335 | 46.5% | 41.9–51.1% | .470 | 84.65 |
| Laya multilingual 322M | 228 | 31.7% | 26.9–36.7% | .268 | 26.66 |
| Old R1 post-hoc rules (unchanged) | 180 | 25.0% | 20.0–30.0% | .187 | .028 |

## Dataset and method
600 authored, fictional meaning groups × 3 language renderings = 1,800 variants, spanning task/document/calendar/mock CRM/static UI evidence/data整理, balanced across five labels (complete, running, review, blocked, unknown), 20 per workspace×label. 240 dev /120 calibration/240 heldout groups, 8/4/8 per cell. The 210 groups previously evaluated in development were kept exclusively in dev. Exact IDs and per-language texts unique; a within-cell English trigram Jaccard screen (numeric tokens normalized, ≥.25) found no flagged pairs, but this does not establish semantic independence. A non-author of the later batches spot-checked 60 sampled scenarios for gold/evidence coherence; no independent human annotation or native-language audit has been completed. Most Simplified variants were deterministic ICU script conversions rather than independent localization. All language renderings of a meaning group remain together. Data split and hashes frozen before inference, no heldout tuning. The authors knew labels, and models had no gold, workspace metadata, or gold rationale in the supplied observation. Option order was deterministically shuffled per variant, shared across models. Earlier fixed-order development scores are not directly comparable; distribution shift and randomization are confounded.

The pretrained checkpoints and version provenance are in [R1b](model-comparison-r1b.md). Each model was loaded separately and completely exited before the next. Laya in-process vs Kev localhost HTTP makes latency comparison indicative, not controlled transport parity. Calibration 360 variants and heldout 720 variants per model; all 100% valid responses. NB trained solely on dev text; no pretrained model. All five arms classify supplied static evidence only, never execute or choose tools.

## Subgroups and calibration
Class recall, heldout:
| Arm | Complete | Running | Review | Blocked | Unknown |
|---|---:|---:|---:|---:|---:|
| NB |90.97%|78.47%|90.28%|90.28%|83.33%|
| Kev |47.92%|40.97%|41.67%|34.03%|100%|
| Typed |35.42%|41.67%|75.69%|31.25%|48.61%|
| Multi |13.19%|9.72%|9.72%|54.86%|70.83%|

Per-language correct counts (240 each) EN/Hant/Hans: NB 191/218/215; Kev 143/120/118; Typed 125/103/107; Multi 73/73/82. All three variants correct per group: NB 173/240, Kev82, Typed48, Multi35. Confidence calibration Brier/ECE: Kev .584/.142; Typed .707/.159; Multi .872/.281. Calibration accuracy on 360 variants: Kev205, Typed167, Multi130, NB320, old rules96.

Predeclared calibration check: group-any-error among accepted language variants, one-sided approximate Wilson upper endpoint ≤5%, at least 30 accepted meaning groups, thresholds fixed before heldout. **No pretrained model met this criterion.** Thus no threshold was approved; high confidence is neither evidence of completed work nor an authorization signal. NB probabilities are uncalibrated and not approved.

Kev vs Typed paired correctness: both right211, Kev only170, Typed only124, both wrong215. Paired grouped difference +6.39 points, descriptive 95% interval +0.28 to +12.36 points. NB minus Kev +33.75 points (28.1–39.7). Resampling groups uses 3,000 draws; intervals quantify internal synthetic sample variability, not population generalization.

## Resource results
Cold loading Laya ~0.7–1.3s; Kev launch-to-health upper bound ~2.1s (includes health polling; client load field excludes server). Whole-system swap-out delta during calibration 62,124 pages and heldout 27,444 pages, with 16KiB pages; this was a normally used workstation, not an isolated idle lab. Disk free 16→15 GiB, swap total remained substantial; no attribution to a single model from whole-system counters. All inference processes exited; no concurrent model loads. Warm p95 reflects measured conditions, not theoretical hardware maximum. See telemetry; the actual baseline CPU timing and inference HTTP timing are distinct.

## Conclusions
- For a narrow labeled workflow, compare deterministic evidence checks and a tiny task-specific classifier before introducing a generic model. The surprisingly strong NB result may reflect shared phrase families in synthetic data; test on independently labeled real-world-like data before claiming transfer.
- Kev correctly identifies all unknowns here, but poor blocked/complete recall and lack of validated confidence threshold make it unsuitable as sole verification.
- Typed's review recall is comparatively better, not evidence of reliable automatic decisions.
- V-JEPA/Ruhui and genuine multimodal visual evaluation are separate pending research; Vev has no validated Apple Silicon deployment. No claimed end-to-end GUI performance, token saving, or real-world task success.
- The released holdout must not be reused as unseen test data after tuning. Further independent gold review, native localization, source diversity, and visual evidence evaluation are needed.

## Reproducibility
[Frozen dataset and manifest](../fixtures/r2-frozen/), [raw per-observation results, calibration and group summaries](../results/2026-12-08-r2-heldout/), and [offline evaluation scripts](../reproduce/r2/). All text is synthetic; no private data, credentials, model weights, or real desktop operations were published.
