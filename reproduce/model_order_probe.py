import compare_models as c, time, json, itertools, collections, pathlib
import laya_mlx as lm
# Exploratory stress probe, preselect one per category/language pair and no action.
groups={}
for r in c.data:groups.setdefault((r['gold'],r['lang']),r)
samples=list(groups.values())
agent=lm.load(str(pathlib.Path(__import__('sys').argv[1])/'laya-multilingual'))
keys=list(c.criteria)
results=[]
for offset in range(5):
 order=keys[offset:]+keys[:offset]
 question={'status':{'type':'choice','instructions':c.q['status']['instructions'],'criteria':{k:c.criteria[k] for k in order}}}
 for r in samples:
  t=time.perf_counter();a=agent.predict(r['state'],question)['answers']['status']
  results.append({'id':r['id'],'gold':r['gold'],'order':order,'pred':a['choice'],'probs':a['probabilities'],'ms':(time.perf_counter()-t)*1000})
by=collections.defaultdict(list)
for r in results:by[r['id']].append(r)
out={'n':len(results),'unique':len(by),'stable':sum(len({r['pred'] for r in v})==1 for v in by.values()),'correct':sum(r['pred']==r['gold'] for r in results),'rows':results}
(c.D/'laya-order-probe.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print({k:v for k,v in out.items() if k!='rows'})
