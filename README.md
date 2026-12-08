# Decision Model Lab

[繁體中文](docs/README.zh-Hant.md) · [简体中文](docs/README.zh-Hans.md)

An open research notebook for evaluating small, non-generative decision models on **bounded, offline state classification**. We investigate whether deterministic rules, native OCR, and local decision heads can offer useful latency/quality tradeoffs for ordinary personal-assistant tasks. This is a benchmark, not a general-purpose computer-control agent or an autonomous execution system.

## Research questions
- How accurate and well-calibrated are small decision models on multilingual status classification?
- How do cold starts, input representation, concurrency and memory affect latency?
- When do simple rules outperform a model, and when should humans review ambiguous evidence?
- Can repeated offline classification produce consistent results, and can a batch be resumed without duplicate records?

## Exploratory findings (2026-12-08)
| Test | Observed result |
|---|---:|
| Kev-0.8B Q8_0, text | 97/120 correct; p95 111 ms |
| OCR text → Kev | 108/120 correct; staged median 121 ms EN / 204 ms ZH |
| Fixture-aware rule baseline | 108/120 correct; classifier p95 0.009 ms |
| 1 vs 4 inference slots | ~9 requests/s; no throughput gain |
| 64-client short burst | 64/64 responses; p95 6.4 s |
| Offline repeated classification | 12/12 items consistent across five runs |
| Simulated batch continuation | 24 unique valid records |

These are **exploratory synthetic fixtures**, not representative user-task benchmarks. The text input wrappers differed between the direct and OCR arms; do not attribute the accuracy difference to OCR. Rules were written after inspecting the fixture design. No live desktop actions, strong LLM/Jev comparison, or actual token savings were measured.

## Contents
- [Research report](docs/round-1.md) — methodology, results, caveats.
- [Next benchmark protocol](docs/benchmark-v2.md) — proposed independent held-out evaluation.
- [Use cases](docs/use-cases.md) — bounded scenarios and observable labels.
- `fixtures/` — synthetic bilingual texts, truth labels, 120 rendered images.
- `results/2026-12-08/` — de-identified per-item outputs, timing logs and environment.
- `tools/analyze.py` — offline summary of existing results; no model calls or application control.
- [`reproduce/`](reproduce/README.md) — first-party fixed synthetic experiment scripts; an existing local model service is required for inference.

Run: `python3 tools/analyze.py` (Python 3, standard library only). See the report for the original measurement configuration, versions and limitations. No weights or third-party code are redistributed.

## Status
Round 1 exploratory measurements are published. Round 2 protocol is proposed, not executed. We welcome reproducible comparisons and corrections. This repository does not claim that a prediction or confidence score is authorization for an action. Only synthetic/authorized, de-identified evidence belongs in public datasets.

Source references: [Kev model card](https://github.com/jaredpalmer/kev/blob/main/docs/model-cards/kev-0.8b.md), [OSWorld-Human](https://arxiv.org/abs/2506.16042), [Ruhui](https://huggingface.co/anyforge/ruhui), [Vev](https://github.com/Xiaooolong/vev). Third-party project names and model releases remain subject to their own licenses. Original repository material is available under the [MIT License](LICENSE). Third-party models remain under their own licenses.

## Join the research

We invite co-creators to propose use cases, contribute multilingual synthetic examples, reproduce measurements, and report negative results. See [CONTRIBUTING](CONTRIBUTING.md), [open an issue](https://github.com/0xRyanlee/decision-model-lab/issues/new/choose), or review the [candidate models](docs/candidate-models.md).

[Related work / 相關研究與策略](docs/related-work.md)

[First-round model comparison: Kev vs two Laya variants, three repetitions](docs/model-comparison-r1b.md)
