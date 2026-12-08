# Reproducing the exploratory run

The included first-party source is limited to the **fixed synthetic classification experiment**. No application automation, model-driven tool calls, private-data ingestion, server provisioning or deployment code is included. Predicted states are never executed. The scripts are open under MIT; third-party model and runtime licenses apply independently.

- `benchmark.py`: original synthetic text fixture generator and finite local classification calls; output goes to the git-ignored `.local/reproduce`. Existing compatible local decision service required. Never expose the service to the public internet or send real data.
- `render_ocr.py`: renders fixed synthetic text fixtures using Pillow; documented system font on macOS, no screenshots of the actual desktop.
- `rules.py`: post-hoc deterministic comparison on the archived synthetic OCR output (not an independent validation).
- `pipeline.py`: classifier on the archived OCR result; its elapsed metric is separated from OCR, not live GUI latency.
- `replay.py`: finite offline classification batches and simulated file-level continuation only; no actual operation resume or crash recovery.

Start by running `python3 tools/analyze.py` and `python3 reproduce/rules.py`; these require no model service. The original model artifact and runtime versions are in `results/2026-12-08/environment.txt`. Measurement settings and limitations are in `docs/round-1.md`. Results from different hardware/runtime configurations must be labelled independently. The original timings cannot be guaranteed on other hardware.

The archived OCR evidence is provided; reproducing OCR itself requires macOS Vision and the supplied fixed synthetic images. Private source paths and full process logs are excluded from the public repository.

Model comparison scripts: `compare_models.py` uses the fixed repository fixture and an already installed local runtime; `laya-multilingual` or `laya-typed` plus the model-folder root are required for MLX tests. `model_localized.py` and `model_order_probe.py` take that same local model-folder root. `model_summarize.py` summarizes the generated local result records. No model downloads, real-world actions, or application control are performed. See model provenance and limitations in docs/model-comparison-r1b.md.
