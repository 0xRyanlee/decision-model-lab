# Decision Model Lab｜决策模型研究室

[English](../README.md) · [繁體中文](README.zh-Hant.md)

公开研究小型非生成式决策模型在明确、有限的离线状态分类任务上的准确率、速度、校准、资源及拒判能力。比较确定性规则、OCR 与本地决策头。不提供通用电脑控制或自主执行系统，不将置信分数视为操作授权。

## 第一轮探索
2026-12-08，Mac mini M4 16GB：Kev 纯文本 97/120，P95 111ms；OCR 文本输入 108/120，英文分阶段中位 121ms、繁中 204ms；事后规则基准亦 108/120。1 与 4 slot 吞吐均约9条/秒；64路短批次 P95 6.4秒。五轮重放一致，模拟接续24条无重复遗漏。样本为合成模板，未测实际电脑操作或强模型，不同输入包装是混淆因素。

## 研究记录
- [第一轮报告](round-1.md)
- [第二轮盲测规范](benchmark-v2.md)
- [实际需求场景](use-cases.md)
- fixtures/ 合成图文；results/ 逐条测量；tools/analyze.py 离线摘要。

第二轮尚未执行。所有公开数据均为合成或去标识化数据，不发布真实客户、账户、桌面或凭证。模型权重与其他项目源代码不包含在本仓库。自有公开内容采用 [MIT 许可证](../LICENSE)。第三方模型依其独立授权。

歡迎共創：[貢獻指南](../CONTRIBUTING.md) · [Issue](https://github.com/0xRyanlee/decision-model-lab/issues/new/choose) · [候選模型](candidate-models.md)

[Related work / 相關研究與策略](related-work.md)

[Kev 與兩個 Laya 版本三輪對照](model-comparison-r1b.md)
