import os
"""Predeclared conservative calibration on calibration split only.
Confidence is informational, never an authorization or execution decision.
"""
import json,math,pathlib,collections
P=pathlib.Path(os.environ['R2_DATA_DIR'])/'results'
def upper(k,n,z=1.645):
 if not n:return 1.0
 p=k/n;return (p+z*z/(2*n)+z*math.sqrt(p*(1-p)/n+z*z/(4*n*n)))/(1+z*z/n)
out={'thresholds':[.2,.3,.4,.5,.6,.7,.8,.9,.95,.99],'method':'one-sided Wilson upper endpoint for group-level any-error among accepted language variants, 95% approximate; fixed 5% bound and at least 30 distinct accepted concepts; no threshold if none qualifies; synthetic not calibrated deployment'}
for model in ['kev-0.8b','laya-typed','laya-multilingual']:
 data=json.loads((P/(model+'-calibration.json')).read_text())['rows']; allgroups={r['id'] for r in data}
 table=[]
 for h in out['thresholds']:
  accepted=[r for r in data if r.get('probs') and max(r['probs'].values())>=h];bys=collections.defaultdict(list)
  for r in accepted:bys[r['id']].append(r)
  errors=sum(any(r['pred']!=r['gold'] for r in a) for a in bys.values())
  n=len(bys)
  table.append({'threshold':h,'accepted_variants':len(accepted),'accepted_groups':n,'group_any_errors':errors,'upper95':upper(errors,n),'variant_coverage':len(accepted)/len(data),'group_coverage':n/len(allgroups)})
 valid=[x for x in table if x['accepted_groups']>=30 and x['upper95']<=.05]
 out[model]={'candidate':max(valid,key=lambda x:x['accepted_variants']) if valid else None,'table':table}
q=P/'calibration-policy.json'
assert not q.exists(),'Calibration already frozen.'
q.write_text(json.dumps(out,indent=2))
print(json.dumps({m:out[m]['candidate'] for m in ('kev-0.8b','laya-typed','laya-multilingual')}))
