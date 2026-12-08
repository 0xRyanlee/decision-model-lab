# Practical research scenarios / 實際需求場景
All datasets are synthetic or explicitly authorized and de-identified. This is a classification benchmark, not an execution engine. Labels are evidence states, not commands.
| Scenario | Observable evidence | Independent ground truth |
|---|---|---|
| Task management / 待辦 | checklist, ambiguous status | fixture state and receipt |
| Document organization / 文件整理 | file listing, processing status | expected fixture count and checksum |
| Calendar / 日程 | event text, missing decision | fixture schedule and explicit simulated confirmation |
| CRM / 客戶資料整理 | synthetic record, status summary | fixture facts and required fields |
| UI quality / UI驗收 | rendered screenshot, placeholder or error | annotated visual fact and expected result |
| Research evidence / 研究核對 | source excerpts and missing evidence | verified synthetic source matrix |
| Development reports / 開發狀態 | test log and completion receipt | expected test result; no vulnerability testing |
 
Include Traditional Chinese, Simplified Chinese, English, negation, missing facts, contradictory status, and OCR degradation. Treat uncertainty as an evidence gap, not an invitation for automatic action. Each scenario is separately evaluated on held-out data. Never use model confidence to authorize real operations or submit external requests.
