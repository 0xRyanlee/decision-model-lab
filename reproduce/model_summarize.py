import pathlib,collections,json,statistics,math
P=pathlib.Path(__file__).resolve().parents[1]/'.local'/'model-compare'
labels=['complete','running','review','blocked','unknown']
out={}
for f in sorted(P.glob('*.json')):
 if f.name=='summary.json':continue
 a=json.loads(f.read_text())
 if not isinstance(a,dict) or 'runs' not in a:continue
 s=[]
 for run in a['runs']:
  rows=[r for r in run['rows'] if 'pred' in r];n=len(rows)
  if not n:continue
  conf=[max(r['probs'].values()) for r in rows];ok=[r['pred']==r['gold'] for r in rows]
  ece=0
  for j in range(10):
   idx=[i for i,p in enumerate(conf) if j/10<=p<((j+1)/10 if j<9 else 1.01)]
   if idx:ece+=len(idx)/n*abs(statistics.mean(conf[i] for i in idx)-statistics.mean(ok[i] for i in idx))
  f1=[]
  for l in labels:
   tp=sum(r['pred']==l and r['gold']==l for r in rows); fp=sum(r['pred']==l and r['gold']!=l for r in rows);fn=sum(r['pred']!=l and r['gold']==l for r in rows)
   f1.append(2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else 0)
  s.append({**run['summary'],'macro_f1':statistics.mean(f1),'brier':statistics.mean(sum((r['probs'].get(l,0)-(l==r['gold']))**2 for l in labels) for r in rows),'ece_10':ece})
 pred=[{r['id']:r.get('pred') for r in run['rows']} for run in a['runs']]
 stable=sum(len({row.get(k) for row in pred})==1 for k in pred[0]) if pred else 0
 out[f.stem]={'cold_load_seconds':a['cold_load_seconds'],'maxrss_bytes':a['maxrss_bytes'],'stable_items':stable,'rounds':s}
(P/'summary.json').write_text(json.dumps(out,indent=2))
for name,a in out.items():
 print(name,[(s['correct'],round(s['p95_ms'],1),round(s['macro_f1'],3),round(s['brier'],3),round(s['ece_10'],3)) for s in a['rounds']], 'stable',a['stable_items'])
