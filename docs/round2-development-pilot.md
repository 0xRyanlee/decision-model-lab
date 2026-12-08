# Round 2: development pilot (not a held-out benchmark)

2026-12-08. This is a development-only progress release, not the preregistered final 600-group test. 150 distinct authored synthetic situations across six ordinary office/household workspaces, five observation labels, and three language renderings per concept (450 variants). 90 of the concepts use deterministic traditional-to-simplified script conversion: these are not native Simplified Chinese localization; locale review and semantic deduplication remain pending. These are synthetic, not measured live applications. Gold labels and rationales were authored outside the evaluated models; independent human review remains pending.

| Model | Correct / 450 | P95 per observation | All three languages correct / 150 |
|---|---:|---:|---:|
| Kev 0.8B Q8_0 | 320 (71.1%) | 121.04 ms | 84 |
| Laya Typed 421M | 283 (62.9%) | 59.28 ms | 55 |
| Laya Multilingual 322M | 184 (40.9%) | 23.17 ms | 35 |

Class recall (90 language variants per class):

| Model | Complete | Running | Review | Blocked | Unknown |
|---|---:|---:|---:|---:|---:|
| Kev | 48 | 45 | 65 | 74 | 88 |
| Laya Typed | 43 | 51 | 79 | 59 | 51 |
| Laya Multilingual | 17 | 18 | 9 | 81 | 59 |

Paired correctness: Kev and Typed both correct 217; Kev only 103; Typed only 66; both wrong 64. The 169 disagreements are more informative than the aggregate difference. These variants are clustered, not 450 independent samples.

Kev max option probability >= 0.7 accepted 24/450 variants, no observed errors. Tiny and post-hoc subset, not a validated operating threshold; 0 errors does not imply zero error probability. Typed returned no predictions >=0.7. Multilingual accepted 134 at >=0.7 with 55 errors. Raw probabilities are not comparable calibration or approval signals.

English / Traditional / Simplified correct (150 each): Kev 109/100/111; Typed 117/80/86; Multi 67/54/63. Transliterated/script-converted Chinese is not independent and does not establish native-language performance.

## Reproduction and resource notes

See [fixture TSVs](../fixtures/r2-dev/) and [per-observation raw results](../results/2026-12-08-r2-dev/) and [model provenance](model-comparison-r1b.md). Each model was loaded sequentially; the process fully exited before the next model. Warm classification latency includes the local HTTP call for Kev and in-process prediction for Laya. Laya cold-load approximately 1.0–1.2 seconds; Kev third batch launch-to-health upper bound 2.10 seconds (poll interval includes setup). Peak process RSS excludes the Kev service for client-only metrics; do not compare these figures as like-for-like. M4 16GB unified memory, ordinary background workstation activity; internal disk free 16 GiB for batches 2–3; swapout counter unchanged during batch 2, increased by 1,568 pages during batch 3 (16 KiB pages, ~24.5 MiB). These are whole-system measurements, not causal allocations.

No real desktop actions, tool execution, sensitive data, or production integration. The models classify supplied evidence only. The remaining work is an independently reviewed, semantically diversified corpus and pre-registered calibration/held-out split. Never tune a hidden split after viewing scores.
