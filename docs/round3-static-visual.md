# R3 — Static visual evidence: V-JEPA 2.1 vs pixels and OCR

2026-12-08, Apple Silicon Mac mini M4 16GB. Separate visual task, not comparable to the R2 text benchmark.

## Method
88 synthetic 384×384 RGB cards, 22 reference cards and 66 queries (36 shape/count queries across six classes and 30 text queries across five labels). Eight visual styles; reference styles 0–1, query styles 2–7. Variants change layout, color, typeface, and position. No real UI, no user data, no live action. Evaluation compares nearest reference for downsampled 32×32 pixel L1, mean pooled encoder cosine, and 4×4 spatial pooled encoder cosine. OCR reads text labels directly; it has no text target in the shape-only suite. Repeated same inputs with three independently loaded encoder processes measure reproducibility, not independent examples.

Model: V-JEPA2.1 ViT-B/16, official size class ~80M, community conversion states 86,833,152 parameters. FP16 encoder only (174MB decimal /166MiB), SHA validated 60de5fc3e6bdcb026b00c7e5d4c0f485f634dc42bb2397296ec45341a62de7e8. Local MLX port commit ebce58a0e6bd00bbce1379e0fadc629262a50099, HF revision ee3ee8b2a67ed07ca2aa0eb1b95593e1bc16613d. Direct strict loading after axis conversion of conv tensors; output smoke 1×576×768 finite. Preprocessing ImageNet RGB normalization, single-frame image input, 384 fixed. No predictor loaded, no PyTorch package installation. Published conversion/parity claim is external; we didn't independently repeat upstream tensor parity.

## Results
| Arm | Shape/count correct /36 | Text label correct /30 | Shape P95 warm (ms, across 3 runs) |
|---|---:|---:|---:|
| Pixel L1 |12 (33.3%)|11 (36.7%)|.68–1.55|
| V-JEPA global mean |32 (88.9%)|10 (33.3%)|90.76–98.66|
| V-JEPA spatial 4×4 |36 (100%)|11 (36.7%)|90.79–98.73|
| Native Apple Vision fast OCR |n/a|26 (86.7%)|n/a|

All three encoder runs made the same predictions on these 66 queries. OCR text-query P95 25.47ms. V-JEPA text-query P95 94–345ms (run1 noisy), indicating resource variability. Shape global median 84.8–87.7ms. First encoder call ~90–130ms in repeated processes; initial two-image smoke call ~827ms (kernel/OS caches differ). Model initialization reported .028–.047s in repeats, excludes prior weight hash and initial kernel warm-up. First run footprint process max RSS ~255MB (not total unified/Metal memory); no inference process resident afterwards. Whole system swapout increased 26,420 pages (~413MiB) in first batch, unchanged during repeats, memory free%~36–43 afterwards, startup disk 16GiB free. Not controlled idle lab.

## Interpretation
A compact vision encoder is promising for coarse *visual information* where OCR cannot help; spatial pooled representation separated these simple shapes despite style changes. Raw pixels were fastest but style-sensitive. This did not test arbitrary image understanding, full UI perception, interaction policy, or fine-grained text recognition. OCR is the better text path here. Tiny synthetic tests and repeated templates make the 100% result provisional. Compare against simple shape/image segmentation and genuinely independently authored visual samples in a further test. Do not infer that a model can verify arbitrary software tasks or execute actions from these measurements.

Sources: [Meta V-JEPA2.1](https://github.com/facebookresearch/vjepa2) (MIT project with specified Apache-2 portions), [unofficial encoder conversion/source hash](https://huggingface.co/mnmly/vjepa2.1-vit-base-384), [MLX encoder port](https://github.com/lukasugar/vjepa2.1-mlx), [Apple Vision](https://developer.apple.com/documentation/vision/vnrecognizetextrequest). Third-party weights remain local and are not redistributed. [Synthetic images](../fixtures/r3-static/), [raw results](../results/2026-12-08-r3-static/), [offline reproduction](../reproduce/r3-static/).
