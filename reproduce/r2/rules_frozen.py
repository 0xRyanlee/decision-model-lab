import os
"""Unmodified R1 rule heuristic, offline static evidence classification."""
import pathlib,ast,re,csv,json,time,math,statistics,hashlib
P=pathlib.Path(__file__).resolve().parent
src=P.parent/'rules.py'
code=src.read_text()
patterns=next(ast.literal_eval(n.value) for n in ast.parse(code).body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='patterns' for t in n.targets))
root=pathlib.Path(os.environ['R2_DATA_DIR']);out=root/'results'
for split in ('calibration','heldout'):
 rows=[]
 for r in csv.DictReader((root/(split+'.tsv')).open(),delimiter='\t'):
  for lang in ('en','zh-Hant','zh-Hans'):
   t=time.perf_counter_ns(); found=[k for k,v in patterns.items() if re.search(v,r[lang],re.I)]
   pred=found[0] if len(found)==1 else 'unknown'
   rows.append(dict(id=r['id'],workspace=r['workspace'],gold=r['label'],lang=lang,pred=pred,ms=(time.perf_counter_ns()-t)/1e6))
 ms=sorted(r['ms'] for r in rows)
 s={'model':'r1-fixed-rules','split':split,'n':len(rows),'correct':sum(r['pred']==r['gold'] for r in rows),'p50_ms':statistics.median(ms),'p95_ms':ms[math.ceil(.95*len(ms))-1],'source_sha256':hashlib.sha256(code.encode()).hexdigest(),'note':'Unchanged original rule baseline; no training or action.'}
 (out/f'r1-fixed-rules-{split}.json').write_text(json.dumps(dict(summary=s,rows=rows),indent=2))
 print(s)
