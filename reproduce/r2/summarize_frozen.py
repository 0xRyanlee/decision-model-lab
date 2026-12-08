import os
"""Measure held-out accuracy and grouped uncertainty; no operation executed from outputs."""
import json,pathlib,statistics,math,collections,random,itertools
P=pathlib.Path(os.environ['R2_DATA_DIR'])/'results'
policy=json.loads((P/'calibration-policy.json').read_text())
M=('kev-0.8b','laya-typed','laya-multilingual')
labels=('complete','running','review','blocked','unknown')
maps={m:{(r['id'],r['lang']):r for r in json.loads((P/(m+'-heldout.json')).read_text())['rows']} for m in M}
assert all(set(maps[m])==set(maps[M[0]]) for m in M)
keys=list(maps[M[0]]); groups=collections.defaultdict(list)
for k in keys:groups[k[0]].append(k)
assert len(groups)==240 and all(len(v)==3 for v in groups.values())
def good(r):return r.get('pred')==r['gold']
def pctile(x,a):return sorted(x)[round((len(x)-1)*a)]
def ci(values):
 rng=random.Random('R2-group-bootstrap-20261208')
 v=[statistics.mean(rng.choices(values,k=len(values))) for _ in range(3000)]
 return [pctile(v,.025),pctile(v,.975)]
out={'concepts':len(groups),'variants':len(keys),'bootstrap':'resample meaning groups, 3000 draws, paired accuracy differences; synthetic and non-random source limitations','models':{},'pairs':{}}
for m,a in maps.items():
 rows=list(a.values()); valid=[x for x in rows if 'pred' in x]
 r={'accuracy':sum(map(good,rows))/len(rows),'valid':len(valid),'all_three_correct':sum(all(good(a[k]) for k in g) for g in groups.values()),'accuracy_ci':ci([statistics.mean(good(a[k]) for k in g) for g in groups.values()]),'by_label':{},'by_language':{},'by_workspace':{}}
 f=[]
 for l in labels:
  tp=sum(x['gold']==l and x.get('pred')==l for x in rows);fp=sum(x['gold']!=l and x.get('pred')==l for x in rows);fn=sum(x['gold']==l and x.get('pred')!=l for x in rows)
  r['by_label'][l]={'recall':tp/(tp+fn) if tp+fn else 0,'precision':tp/(tp+fp) if tp+fp else 0,'f1':2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else 0}
  f.append(r['by_label'][l]['f1'])
 r['macro_f1']=statistics.mean(f)
 for k,n in [('lang','by_language'),('workspace','by_workspace')]:
  for v in sorted({x[k] for x in rows}):
   subset=[x for x in rows if x[k]==v]; r[n][v]=sum(map(good,subset))/len(subset)
 p=[x for x in valid if x.get('probs')]
 if p:
  r['brier']=statistics.mean(sum((x['probs'][l]-(x['gold']==l))**2 for l in labels) for x in p)
  bins=[[] for _ in range(10)]
  for x in p:bins[min(9,int(max(x['probs'].values())*10))].append(x)
  r['ece']=sum(len(b)/len(p)*abs(statistics.mean(max(x['probs'].values()) for x in b)-statistics.mean(good(x) for x in b)) for b in bins if b)
  table=[]
  for h in policy['thresholds']:
   acc=[x for x in p if max(x['probs'].values())>=h]
   table.append({'threshold':h,'accepted':len(acc),'errors':sum(not good(x) for x in acc)})
  r['descriptive_threshold_table']=table
  candidate=policy[m]['candidate']
  r['frozen_calibration_candidate']=candidate
  if candidate is not None:
   h=candidate['threshold'];accepted=[x for x in p if max(x['probs'].values())>=h];r['frozen_threshold_result']={'accepted':len(accepted),'errors':sum(not good(x) for x in accepted)}
 out['models'][m]=r
for a,b in itertools.combinations(M,2):
 A=maps[a];B=maps[b];comb=collections.Counter((good(A[k]),good(B[k])) for k in keys)
 vals=[statistics.mean(good(A[k])-good(B[k]) for k in g) for g in groups.values()]
 out['pairs'][a+' vs '+b]={'both_correct':comb[(True,True)],'first_only':comb[(True,False)],'second_only':comb[(False,True)],'both_wrong':comb[(False,False)],'difference':statistics.mean(vals),'difference_ci':ci(vals)}
(P/'heldout-summary.json').write_text(json.dumps(out,indent=2))
print(json.dumps({m:{k:r[k] for k in ['accuracy','macro_f1','accuracy_ci','all_three_correct','frozen_calibration_candidate']} for m,r in out['models'].items()},indent=2))
