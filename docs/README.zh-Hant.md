# Decision Model Lab｜決策模型研究室

[English](../README.md) · [简体中文](README.zh-Hans.md)

公開研究小型非生成式決策模型在明確、有限的離線狀態分類任務上的準確率、速度、校準、資源及拒判能力。比較確定性規則、OCR 與本地決策頭。不提供通用電腦控制或自主執行系統，不將信心分數視為操作授權。

## 第一輪探索
2026-12-08，Mac mini M4 16GB：Kev 純文字 97/120，P95 111ms；OCR 文字輸入 108/120，英文分階段中位 121ms、繁中 204ms；事後規則基準亦 108/120。1 與 4 slot 吞吐均約 9筆/秒；64 路短批次 P95 6.4 秒。五輪重放一致，模擬接續24筆無重複遺漏。樣本是合成模板，未測真實 Computer Use 或強模型，同樣本不同包裝造成混淆因素。

## 研究紀錄
- [第一輪報告](round-1.md)
- [第二輪盲測規格](benchmark-v2.md)
- [實際需求場景](use-cases.md)
- fixtures/ 合成圖文；results/ 逐筆量測；tools/analyze.py 離線摘要。

第二輪尚未執行。所有公開資料均為合成或去識別化資料，不發布真實客戶、帳戶、桌面或憑證。模型權重與其他專案原始碼不包含在本倉庫。自有公開內容採 [MIT 授權](../LICENSE)。第三方模型依其獨立授權。

歡迎共創：[貢獻指南](../CONTRIBUTING.md) · [Issue](https://github.com/0xRyanlee/decision-model-lab/issues/new/choose) · [候選模型](candidate-models.md)

[Related work / 相關研究與策略](related-work.md)

[Kev 與兩個 Laya 版本三輪對照](model-comparison-r1b.md)
