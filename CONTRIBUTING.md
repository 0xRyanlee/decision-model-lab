# Contributing / 共創指南 / 贡献指南

Everyone is welcome to collaborate, whether you are a researcher, developer, translator, accessibility specialist, or curious learner. We welcome failed and negative results as much as improvements.

## What we need
- Independently authored multilingual synthetic examples and visual facts (Traditional Chinese, Simplified Chinese, English, and other languages).
- Reproducible comparison results with a complete environment, model version and checksum, dataset split and timing methodology.
- Calibration and statistical analysis, label corrections, accessibility/OCR observations and documentation translations.
- New bounded personal-assistant research scenarios, with an independent observable ground truth.

Start with an [issue](https://github.com/0xRyanlee/decision-model-lab/issues/new/choose) or submit a pull request. For a result, include versions, hardware, exact split, sample count, error counts, wall time, p50/p95/p99, cold/warm conditions, and limitations. Distinguish an inference-only measurement from end-to-end task latency. Keep held-out data separate; never tune on the test set. Do not submit model-generated labels as independent ground truth.

Only submit original or properly licensed material. Do not upload credentials, private customer or account information, unapproved screenshots, proprietary weights, or third-party code without permission. Contributions should remain offline bounded evidence classification, not a tool for autonomous execution or real-world actions. The benchmark does not authorize actions based on a score.

Original repository contributions are accepted under MIT. Third-party model weights and code are governed by their own terms and are not redistributed here. By contributing, you confirm the material is yours to contribute under the repository license.

## 中文
歡迎透過 Issue 提交多語合成樣本、視覺事實樣本、模型量測、失敗案例與方法建議。請提供可獨立核實的真值、環境/版本、樣本數、延遲分位數、錯誤及限制，而不是只貼單一分數。不要提交含真實客戶、私密資料或未授權圖片。所有高風險操作均不屬本研究。

欢迎通过 Issue 提交多语言合成样本、模型测量、失败案例和方法建议。保留独立真值与完整环境，禁止测试集泄漏。不提交私密、未授权资料，不提供自动执行系统。
