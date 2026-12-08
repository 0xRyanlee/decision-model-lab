# First-round model comparison (exploratory) / 第一輪模型對照
2026-12-08 · Mac mini M4, 16 GB · macOS 27.0.1 · Python 3.11.10 (MLX), 3.14.6 (Kev client)

## Method
Three repetitions of the same fixed bilingual synthetic status fixture, with different deterministic presentation order. These are repeats, not 360 independent observations. The same question and five label definitions are used for the primary comparison; the localized prompt is a separate post-hoc exploratory arm. No serving or application actions follow predictions. Models run sequentially except file downloads; the Kev measurements include local HTTP overhead, Laya measurements in-process. Model resource measurements are not directly comparable: Kev client RSS excludes the server. No paid calls or real user data.

## Results
| Model / arm | Per-round correct | P95 ms across rounds | Macro F1 | Brier | ECE (10 bins) | Stable IDs |
|---|---:|---:|---:|---:|---:|---:|
| kev-0.8b | 97/120, 97/120, 97/120 | 123.5, 117.5, 120.4 | 0.809 | 0.355 | 0.249 | 120 |
| laya-multilingual-zh-prompt | 21/60, 21/60, 21/60 | 24.3, 24.3, 24.2 | 0.269 | 0.879 | 0.250 | 60 |
| laya-multilingual | 53/120, 53/120, 53/120 | 23.6, 23.1, 23.3 | 0.391 | 0.718 | 0.165 | 120 |
| laya-typed | 92/120, 92/120, 92/120 | 56.1, 53.9, 53.7 | 0.772 | 0.607 | 0.442 | 120 |

## Label and language breakdown (round 1)
| Model | EN | ZH | complete | running | review | blocked | unknown |
|---|---:|---:|---:|---:|---:|---:|---:|
| kev-0.8b | 46/60 | 51/60 | 21/24 | 21/24 | 10/24 | 21/24 | 24/24 |
| laya-multilingual-zh-prompt | 0/0 | 21/60 | 2/12 | 1/12 | 0/12 | 9/12 | 9/12 |
| laya-multilingual | 31/60 | 22/60 | 17/24 | 7/24 | 2/24 | 21/24 | 6/24 |
| laya-typed | 45/60 | 47/60 | 20/24 | 23/24 | 17/24 | 16/24 | 16/24 |

## Calibration and abstention (round 1)
| Model | accepted at max probability ≥0.5 / errors | ≥0.7 | ≥0.9 |
|---|---:|---:|---:|
| kev-0.8b | 79 / 6 | 15 / 0 | 0 / 0 |
| laya-multilingual-zh-prompt | 45 / 30 | 13 / 6 | 1 / 0 |
| laya-multilingual | 71 / 33 | 42 / 13 | 17 / 4 |
| laya-typed | 0 / 0 | 0 / 0 | 0 / 0 |

Low ECE alone does not mean a superior classifier: report Brier, errors, and coverage together. The repeated fixture is not a calibration set. Thresholds are illustrative, not certified or tuned for deployment.

## Option-order exploratory probe
Laya multilingual: 10 unique cases, 5 cyclic permutations of the five labels (50 observations); 6/10 remained identical for all permutations; 20/50 correct. Not a randomly drawn independent test.

## Model provenance
- Kev-0.8B Q8_0, SHA256 27278f34eb3273bceea4c053dc50dd61a5161da21a718c4aacdf8fd5830771d0; llama-server 13043 6606b17dd.
- Laya multilingual MLX FP16: aac6fef/laya-multilingual-mlx, revision f2b4faf51023039425946074e2cf1361d2db11d5, SHA256 7fc5834af4d8fdfb268d272a9d1a66e5819a0daac98241651c4c888cc43adff1; 643,835,426 bytes.
- Laya typed-decisions MLX FP16: aac6fef/laya-typed-decisions-mlx, revision f9e501c2080cc57c13d6887820329758f5351125, SHA256 804ef8802b4cac7a67913b0cfb8448659e934a50284aaa867b98d7d9a6e7d1e0; 842,609,225 bytes.
- laya-mlx 0.12.0, mlx 0.32.5, numpy 2.3.5, tokenizers 0.23.3, huggingface-hub 1.33.0. Fixed model files verified against publisher manifest.
- Source: https://github.com/mizorewww/laya-mlx · https://huggingface.co/aac6fef/laya-multilingual-mlx · https://huggingface.co/aac6fef/laya-typed-decisions-mlx.

## Interpretation / 解讀

繁中摘要：Kev 80.8%，Laya typed 76.7%，Laya 多語 44.2%；三輪一致。Laya typed 約兩倍快但所有最大選項機率均低於0.5，多語版則有高機率錯誤，故兩者都不能依單次信心值判定可信。英文提示與中文本地化提示分開報告。

- Kev remains the preferable exploratory status-classification baseline unless a competing model demonstrates comparable quality. Laya is notably faster but speed alone cannot justify replacing the current classifier.
- The localized Chinese question did not improve the known sample. A multilingual model card is not task-specific validation.
- No UI controls or actual task outcomes were exercised; no claims of end-to-end savings. Ruhui, Vev, Nox, hosted Jev/Clef, and general LLM remain untested in this run. Do not treat a third-party model as commercially licensed without reviewing its own terms.
- Next: use independent meaning-group splits, new language variants, calibration subset and unseen visual evidence. Do not select a method by tuning on these exploratory samples.

Runtime warning: Laya typed-decisions reported an out-of-range temperature for the 11+ choice-option bucket and clamped it. The present experiment uses five options; this is disclosed as a runtime limitation, not proof that the five-option bucket is calibrated.
