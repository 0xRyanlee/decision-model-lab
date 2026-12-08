import os
"""A cheap train/dev-only lexical baseline, no pretrained model or action output."""
import pathlib,csv,json,collections,math,time,statistics,hashlib
P=pathlib.Path(os.environ['R2_DATA_DIR'])
manifest=json.loads((P/'manifest.json').read_text())
labels=('complete','running','review','blocked','unknown')
def rows(split):
 p=P/(split+'.tsv');assert hashlib.sha256(p.read_bytes()).hexdigest()==manifest['splits'][split]['sha256']
 return [(r['id'],r['workspace'],r['label'],lang,r[lang]) for r in csv.DictReader(p.open(),delimiter='\t') for lang in ('en','zh-Hant','zh-Hans')]
def grams(s):
 s=' '.join(s.lower().split());return collections.Counter(s[i:i+n] for n in (2,3,4) for i in range(max(0,len(s)-n+1)))
train=rows('dev'); vocab=set();counts={l:collections.Counter() for l in labels};prior=collections.Counter()
for _,_,label,_,s in train:
 c=grams(s);vocab.update(c);counts[label].update(c);prior[label]+=1
alpha=1;den={l:sum(counts[l].values())+alpha*len(vocab) for l in labels}
def pred(s):
 c=grams(s);score={l:math.log(prior[l]/len(train))+sum(n*math.log((counts[l][w]+alpha)/den[l]) for w,n in c.items() if w in vocab) for l in labels}
 mid=max(score.values());ex={l:math.exp(score[l]-mid) for l in labels};total=sum(ex.values());return max(score,key=score.get),{l:v/total for l,v in ex.items()}
out=P/'results';out.mkdir(exist_ok=True)
for split in ('calibration','heldout'):
 data=rows(split);res=[]
 for cid,workspace,gold,lang,s in data:
  t=time.perf_counter_ns();guess,prob=pred(s);ms=(time.perf_counter_ns()-t)/1e6
  res.append(dict(id=cid,workspace=workspace,gold=gold,lang=lang,pred=guess,probs=prob,ms=ms))
 ms=sorted(r['ms'] for r in res)
 s={'model':'lexical-NB2-4gram','split':split,'concepts':len({r['id'] for r in res}),'n':len(res),'correct':sum(r['pred']==r['gold'] for r in res),'p50_ms':statistics.median(ms),'p95_ms':ms[math.ceil(.95*len(ms))-1],'note':'Trained only on development split; probabilities uncalibrated. Synthetic text classification only.'}
 path=out/f'lexical-NB-{split}.json';assert not path.exists()
 path.write_text(json.dumps({'summary':s,'rows':res},ensure_ascii=False,indent=2));print(s)
