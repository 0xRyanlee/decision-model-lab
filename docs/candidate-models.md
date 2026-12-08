# Candidate models — research status (2026-12-08)

| Candidate | Evidence | License / platform | Status |
|---|---|---|---|
| Kev 0.8B | Existing exploratory local results; English validated by publisher | See [model card](https://github.com/jaredpalmer/kev/blob/main/docs/model-cards/kev-0.8b.md) | Baseline; no tool routing |
| Ruhui 322M / 0.8B | Developer describes multilingual encoder and Qwen pointer-head variants | [Apache-2.0 model repo](https://huggingface.co/anyforge/ruhui); actual Mac compatibility not tested | First candidate for independent bilingual status classification |
| Vev 4B v2 | Developer describes text/image classification, EN/ZH, and GPU measurements | [Project](https://github.com/Xiaooolong/vev): source Apache-2.0, model weights CC BY-NC 4.0; documented serving requires NVIDIA/CUDA, no validated Apple Silicon route | Research-only image evidence classification; no claim of Mac support, commercial licensing, or performance |
| Nox 4B | [Publisher's benchmark](https://huggingface.co/vllm-sr/Decision-1.0-Nox-4B), not our results | Apache-2.0 model card | Optional later comparison; larger and runtime to verify |
| OpenJev 9B | [Publisher's evaluation](https://huggingface.co/iFurySt/openjev); no fresh same-item Jev comparison | Apache-2.0; BF16 full weights, no confirmed suitable quantization here | Not a lightweight default for a 16 GB Mac |
| Hosted decision model / general LLM | Comparable only with the same held-out samples | Provider-specific terms, approved budget and synthetic data only | Not measured |

The project's MIT license covers our original public materials; it does not grant rights to third-party weights, models, libraries or trademarks. Publisher measurements are not independent measurements of this benchmark. A public model label does not establish reliability, safety, or authorization.
