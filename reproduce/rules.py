import json,time,re,pathlib,statistics,math
P=pathlib.Path(__file__).resolve().parents[1]/".local"/"reproduce"
P.mkdir(parents=True,exist_ok=True)
# Hand-written conservative educational baseline, defined after viewing fixture design.
# It is not a held-out generalization estimate; no action follows labels.
patterns={
'blocked':r'cannot (start|continue|run)|failed and stopped|stopped because|unavailable|缺失|無法|不可用|已停止|停止',
'review':r'awaiting|pending user|needs owner|need owner|approval not yet|reviewer|等待使用者|待使用者|尚未核准|操作者須|審閱者|個人偏好',
'running':r'continues|still running|loading|is creating|copy active|not finished|仍在執行|正在|執行中|載入中|進行中|尚未完成',
'complete':r'verified|independently checked|checks passed|validated|receipt confirms|核對一致|驗證通過|檢查通過|列數吻合|驗收記錄確認|通過獨立核對'}
def classify(s):
 found=[k for k,v in patterns.items() if re.search(v,s,re.I)]
 return found[0] if len(found)==1 else 'unknown'
truth={r['id']:r for r in json.loads((pathlib.Path(__file__).resolve().parents[1]/'fixtures/fixtures.json').read_text())}
# Test the same raw OCR text as the model pipeline.
out=[]
for x in json.loads((pathlib.Path(__file__).resolve().parents[1]/'results/2026-12-08/ocr-summary.json').read_text()):
 r=truth[x['file'].removesuffix('.png')];t=time.perf_counter_ns();guess=classify(x['text']);dt=(time.perf_counter_ns()-t)/1e6;out.append({**r,'ocr_text':x['text'],'pred':guess,'ms':dt})
s={'n':len(out),'correct':sum(x['pred']==x['gold'] for x in out),'p50_ms':statistics.median(x['ms'] for x in out),'p95_ms':sorted(x['ms'] for x in out)[math.ceil(.95*len(out))-1],'note':'Fixture-aware post-hoc heuristic; not independent or generalizable.'}
(P/'rules.json').write_text(json.dumps({'summary':s,'rows':out},ensure_ascii=False,indent=2))
print(s)
