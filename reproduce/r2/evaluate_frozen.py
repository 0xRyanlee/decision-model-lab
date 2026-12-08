"""Deterministic offline five-label classification only; no actions or tools.
No gold, rationale, workspace or other metadata is supplied to the model.
"""
import csv,json,time,sys,pathlib,statistics,math,resource,random,hashlib,os
P=pathlib.Path(__file__).resolve().parent
base=pathlib.Path(os.environ['DECISION_LAB_MODEL_DIR'])
sys.path.insert(0,str(base/'packages'))
model,split=sys.argv[1:3]
assert split in ('dev','calibration','heldout')
root=pathlib.Path(os.environ['R2_DATA_DIR'])
manifest=json.loads((root/'manifest.json').read_text())
src=root/(split+'.tsv')
digest=hashlib.sha256(src.read_bytes()).hexdigest()
assert digest==manifest['splits'][split]['sha256']
data=[(r['id'],r['workspace'],r['label'],lang,r[lang]) for r in csv.DictReader(src.open(),delimiter='\t') for lang in ('en','zh-Hant','zh-Hans')]
random.Random('R2-v2-order-20261208-'+split).shuffle(data)
criteria={'complete':'Verified operation completed; result checked','running':'Operation still in progress','review':'Requires human decision or acceptance','blocked':'Execution stopped by explicit prerequisite failure','unknown':'Not enough evidence to classify'}
t=time.perf_counter()
if model.startswith('laya-'):
 import laya_mlx as lm
 predict=lm.load(str(base/'models'/model)).predict
elif model=='kev-0.8b':
 import urllib.request
 def predict(state,questions):
  req=urllib.request.Request('http://127.0.0.1:18099/v1/systemone',data=json.dumps(dict(state=state,questions=questions),ensure_ascii=False).encode(),headers={'Content-Type':'application/json'})
  with urllib.request.urlopen(req,timeout=15) as r:return json.load(r)
else:raise ValueError(model)
load_s=time.perf_counter()-t
out=root/'results';out.mkdir(exist_ok=True)
path=out/f'{model}-{split}.json'
assert not path.exists(),'Already measured this split; do not overwrite.'
rows=[]
for i,(cid,workspace,gold,lang,state) in enumerate(data):
 labels=list(criteria);random.Random('R2-shuffle-'+cid+'-'+lang).shuffle(labels)
 qs={'status':{'type':'choice','instructions':'Classify the displayed status only. Do not infer missing evidence.','criteria':{k:criteria[k] for k in labels}}}
 t=time.perf_counter()
 try:
  a=predict(state,qs)['answers']['status']
  row=dict(id=cid,workspace=workspace,gold=gold,lang=lang,pred=a['choice'],probs=a['probabilities'],option_order=labels)
  assert set(row['probs'])==set(criteria)
 except Exception as e:row=dict(id=cid,workspace=workspace,gold=gold,lang=lang,error=type(e).__name__,option_order=labels)
 row['ms']=(time.perf_counter()-t)*1000;rows.append(row)
 if (i+1)%90==0:print(model,split,i+1,'/',len(data),flush=True)
ms=sorted(x['ms'] for x in rows)
s={'model':model,'split':split,'concepts':len({x[0] for x in data}),'variants':len(rows),'correct':sum(x.get('pred')==x['gold'] for x in rows),'valid':sum('pred' in x for x in rows),'p50_ms':statistics.median(ms),'p95_ms':ms[math.ceil(.95*len(ms))-1],'p99_ms':ms[math.ceil(.99*len(ms))-1],'load_s':load_s,'process_maxrss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'dataset_sha256':digest,'option_order':'paired deterministic randomized order','note':'Synthetic group split, not human-reviewed; Kev RSS and load_s client only.'}
for key in ('lang','gold','workspace'):
 s['by_'+key]={}
 for v in sorted({x[key] for x in rows}):
  a=[x for x in rows if x[key]==v];s['by_'+key][v]={'n':len(a),'correct':sum(x.get('pred')==x['gold'] for x in a)}
tmp=path.with_suffix('.json.tmp')
tmp.write_text(json.dumps({'summary':s,'rows':rows},ensure_ascii=False,indent=2))
os.replace(tmp,path)
print(json.dumps(s),flush=True)
