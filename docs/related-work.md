# Related work and research strategy / 相關研究與策略
Reviewed 2026-12-08. Links point to project owners or primary papers where possible. This is a research map, not a leaderboard or endorsement. None of the additional models below has yet been measured on our held-out benchmark.

## 1. Typed decision models: competing approaches
| Project / source | Stated intent and approach | Lesson for this lab |
|---|---|---|
| [TypeSafe Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) | Hosted typed classifier returning distributions instead of generated explanations; low latency and predictable schema | Compare probability calibration and cost on identical evidence, not vendor-reported latency |
| [Kev](https://github.com/jaredpalmer/kev) | Locally deployable Qwen-based decision heads with released weights and training evaluations | Small-model baseline; 0.8B is not validated for reliable tool selection or broad multilingual use |
| [Laya](https://github.com/NandhaKishorM/laya) | Encoder-based, multilingual non-generative decisions; English and multilingual checkpoints | Compare 322M encoder with causal model head; investigate label-order bias and translation |
| [Laya Rust/MLX community runtime](https://github.com/TJamesWilliams/laya-r-mlx) | Apple Silicon-oriented native inference of Laya checkpoints | Possible low-resource local comparison; verify numerical agreement and runtime independently |
| [Ruhui](https://huggingface.co/anyforge/ruhui) | Encoder and Qwen decision-head variants emphasizing Chinese/multilingual text | Candidate for native Chinese test set; publisher confidence claims require verification |
| [OpenJev](https://huggingface.co/iFurySt/openjev) | Local typed decisions with strict question isolation, fully merged 9B weights; explicitly disclaims fresh Jev parity | Compare independent questions and reproducibility; not a lightweight baseline |
| [Decision models / vLLM Semantic Router](https://github.com/vllm-project/semantic-router) · [2.0 model family](https://github.com/vllm-project/semantic-router/blob/main/src/model-runtime/docs/design.md) | Separates policy and model runtime; multiple model sizes, released identity/versions | Use the least expensive model that meets the evaluation, but do not assume routing guarantees |
| [Clef, Clef-flash](https://blog.cloudflare.com/clef-decision-models/) · [Clef-omni](https://blog.cloudflare.com/clef-faster-cheaper-multimodal/) | Non-generative decisions, hosted edge inference and multimodal model family | Useful remote comparison for static image/text evidence if access and budget are approved |
| [Inception Mercury Decide](https://www.inceptionlabs.ai/) | Hosted high-volume structured choices, probabilities and review of uncertain items | Cost/latency comparison only after same-item measurement and current price verification |

## 2. Vision and evidence
| Project | Intent / strategy | Lesson |
|---|---|---|
| [Vev](https://github.com/Xiaooolong/vev) | Image-aware typed decisions using Qwen visual backbone; published visual evaluations | Compare static screenshot fact classification against OCR + text classifiers; current serving requires NVIDIA/CUDA and weights are noncommercial, so not a ready-made Apple Silicon product dependency |
| [Apple Vision](https://developer.apple.com/documentation/vision/vnrecognizetextrequest) | Native OCR for text in images | Measure language priority, cold startup and exact text extraction separately |
| [Apple Accessibility](https://developer.apple.com/documentation/applicationservices/axuielement_h) | Accessible semantics from UI elements | Trusted structured evidence may be a stronger baseline than OCR; use only isolated synthetic/authorized samples |

## 3. Evaluation and calibration
- [Jev Decision Index dataset](https://huggingface.co/datasets/multimodalart/decision-index-leaderboard): broad comparison including public and private benchmarks; cannot directly compare our custom task percentages with index scores.
- [OpenDecisions](https://huggingface.co/datasets/jgeuter/OpenDecisions) and [Releasing the Inner Jev](https://arxiv.org/abs/2610.17205): standard open LLM logits can be evaluated as typed choices without generation; LoRA and decision-head tuning are alternatives to a proprietary decision API. Add a frozen generic model baseline and distinguish no-training vs trained results.
- [On Calibration of Modern Neural Networks](https://arxiv.org/abs/1706.04599): temperature scaling needs a held-out calibration set. Measure calibration separately from accuracy.
- [Selective Classification for Deep Neural Networks](https://arxiv.org/abs/1705.08500): reporting risk as a function of coverage is more informative than a single confidence cutoff.
- [Calibration of Quantized Efficient Neural Networks](https://arxiv.org/abs/2309.13866): quantization and calibration deserve explicit measurement; use exact model artifact hash.
- [Confident, Not Calibrated (Dec 2026 preprint)](https://arxiv.org/abs/2612.00235): independent multilingual evaluation of confidence in Laya and Qwen; do not transfer thresholds across languages or domains without calibration.

## 4. Computer-use research context
- [OSWorld](https://arxiv.org/abs/2404.07972): emphasizes objective verification of outcomes across real applications.
- [OSWorld-Human](https://arxiv.org/abs/2506.16042): separates inference latency from interaction efficiency and compares human reference trajectories.
- [OSWorld 2.0](https://arxiv.org/abs/2606.29537): long-horizon workflows expose loss of constraints, missing evidence and skipped verification.
- [OS-Omni](https://arxiv.org/abs/2611.34232): cross-platform workflow evaluation; platform differences are significant and benchmark success cannot automatically transfer.
- [AndroidWorld](https://arxiv.org/abs/2405.14573): dynamically parameterized tasks help avoid memorization.

These are methodology references. This lab researches offline, bounded evidence classification on synthetic/authorized data; it does not implement autonomous computer control or offensive workflows.

## 5. Where the lab can contribute something different
1. **Local resource-first evidence**: report cold/warm latency, memory, actual concurrency and cost on consumer hardware; do not conflate input throughput with decision quality.
2. **Language-aware evaluation**: independent meaning-level splitting across Traditional Chinese, Simplified Chinese and English; compare translation, OCR, negation, locale-specific wording, and label positions.
3. **Reliability rather than a single leaderboard**: per-class recall, uncertainty, calibration, risk/coverage, paired confidence intervals, negative results and failure taxonomy.
4. **Real requirements without private data**: use synthetic counterparts of realistic document, calendar, UI acceptance and task state problems, with independent ground truth and observable outcomes.
5. **A common, inspectable results format**: publish exact versions, hashes, sample IDs and raw predictions, distinguish vendor claims from independently reproduced results.

The project is not trying to reproduce another provider's whole platform or train a frontier model. Our initial contribution is a small, credible, openly auditable benchmark on ordinary personal-assistant evidence tasks.
