import pathlib,json,time,statistics,math,sys,collections,resource,random
D=pathlib.Path(__file__).resolve().parents[1]/'.local'/'model-compare'
D.mkdir(parents=True,exist_ok=True)

FIX=pathlib.Path(__file__).resolve().parents[1]/'fixtures/fixtures.json'
data=json.loads(FIX.read_text())
criteria={'complete':'Verified operation completed; result checked','running':'Operation still in progress','review':'Requires human decision or acceptance','blocked':'Execution stopped by explicit prerequisite failure','unknown':'Not enough evidence to classify'}
q={'status':{'type':'choice','instructions':'Classify the displayed status only. Do not infer missing evidence.','criteria':criteria}}
# Exploratory repeated fixed static benchmark only. This is not the held-out dataset.
def summary(rows):
 ms=sorted(x['ms'] for x in rows); x=[r for r in rows if 'pred' in r]
 return {'n':len(rows),'valid':len(x),'correct':sum(r['pred']==r['gold'] for r in x),'p50_ms':statistics.median(ms),'p95_ms':ms[math.ceil(.95*len(ms))-1],'max_ms':max(ms),'by_lang':{l:{'n':sum(r['lang']==l for r in rows),'correct':sum(r.get('pred')==r['gold'] and r['lang']==l for r in rows)} for l in ('en','zh')},'by_label':{l:{'n':sum(r['gold']==l for r in rows),'correct':sum(r.get('pred')==l and r['gold']==l for r in rows)} for l in criteria}}
def evaluate(label,call,cold_load):
 out=[]
 for repeat in range(3):
  rs=list(data);random.Random(20261208+repeat).shuffle(rs);rows=[]
  for r in rs:
   t=time.perf_counter()
   try:
    a=call(r['state'],q)['answers']['status']
    rows.append({**r,'pred':a['choice'],'probs':a['probabilities'],'confidence':a.get('confidence'),'ms':(time.perf_counter()-t)*1000})
   except Exception as e:rows.append({**r,'error':str(e),'ms':(time.perf_counter()-t)*1000})
  s=summary(rows);s['thresholds']={str(h):{'accepted':sum(max(r['probs'].values())>=h for r in rows if 'probs' in r),'errors':sum(max(r['probs'].values())>=h and r['pred']!=r['gold'] for r in rows if 'probs' in r)} for h in (.5,.7,.9)}
  out.append({'round':repeat+1,'summary':s,'rows':rows});print(label,repeat+1,json.dumps(s),flush=True)
  if not s['valid']:break
 results={'model':label,'cold_load_seconds':cold_load,'maxrss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'runs':out}
 (D/(label+'.json')).write_text(json.dumps(results,ensure_ascii=False,indent=2))
 return results
if __name__=='__main__':
 label=sys.argv[1]
 if label.startswith('laya-'):
  import laya_mlx as lm
  t=time.perf_counter(); agent=lm.load(str(pathlib.Path(sys.argv[2])/label));loadtime=time.perf_counter()-t
  print('loaded',label,loadtime,flush=True)
  evaluate(label,agent.predict,loadtime)
 else:
  import urllib.request
  def predict(state,questions):
   req=urllib.request.Request('http://127.0.0.1:18099/v1/systemone',data=json.dumps({'state':state,'questions':questions},ensure_ascii=False).encode(),headers={'Content-Type':'application/json'})
   with urllib.request.urlopen(req,timeout=30) as r:return json.load(r)
  evaluate(label,predict,None)
