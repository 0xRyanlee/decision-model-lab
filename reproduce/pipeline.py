import json,pathlib,time,statistics,re,collections
import benchmark as b
P=pathlib.Path(__file__).resolve().parents[1]/".local"/"reproduce"
P.mkdir(parents=True,exist_ok=True)
data=json.loads((pathlib.Path(__file__).resolve().parents[1]/'results/2026-12-08/ocr-summary.json').read_text())
m={r['id']:r for r in b.rows}
rows=[]
# Classification-only pipeline; already captured synthetic OCR, no desktop control.
for item in data:
 r=m[item['file'].removesuffix('.png')]
 txt=item['text'].removeprefix('TEST WORKSPACE').strip()
 rows.append({**r,'state':txt,'ocr_ms':item['ms'],'ocr_exact':item['exact']})
out=[]
t=time.perf_counter()
for row in rows:
 a=b.ask(row);a['staged_total_ms']=a['ms']+a['ocr_ms'];out.append(a)
s=b.summary(out,time.perf_counter()-t)
for l in ('en','zh'):
 z=[x for x in out if x['lang']==l]
 s[l+'_staged_p50_ms']=statistics.median(x['staged_total_ms'] for x in z)
 s[l+'_staged_p95_ms']=sorted(x['staged_total_ms'] for x in z)[56]
s['note']='Staged measurements, OCR run separately; sum of measured per-image OCR + request, excludes screenshot capture/GUI/verifier. Not concurrent pipeline.'
(P/'pipeline.json').write_text(json.dumps({'summary':s,'rows':out},ensure_ascii=False,indent=2))
print(json.dumps(s),flush=True)
