import asyncio, json, time, pathlib, statistics, collections
import benchmark as b
P=pathlib.Path(__file__).resolve().parents[1]/".local"/"reproduce"
P.mkdir(parents=True,exist_ok=True)
# Fixed synthetic record processing; no UI actions, no routing, no external data.
async def batch(rows,limit):
 sem=asyncio.Semaphore(limit)
 async def one(row):
  async with sem:return await asyncio.to_thread(b.ask,row)
 t=time.perf_counter(); out=await asyncio.gather(*(one(r) for r in rows))
 return out,b.summary(out,time.perf_counter()-t)
async def main():
 report={}
 for n in (1,2,4,8,16,32):
  out,s=await batch(b.rows[:64],n);report[f'async-{n}']=s
  (P/f'async-{n}.json').write_text(json.dumps({'summary':s,'rows':out},ensure_ascii=False,indent=2))
  print('async',n,s['throughput'],s['p95_ms'],flush=True)
  if s['valid']<64 or s['p95_ms']>6000:break
 # Independent replay samples: identical inputs, repeat five times.
 loops=[]
 for i in range(5):
  out,s=await batch(b.rows[:12],2);loops.append(out)
 report['repeat']={'rounds':5,'requests':60,'all_valid':all('pred' in x for z in loops for x in z),'consistent_items':sum(len({z[i].get('pred') for z in loops})==1 for i in range(12))}
 (P/'repeat.json').write_text(json.dumps(loops,ensure_ascii=False,indent=2))
 # File checkpoint restart: simulated interruption between completed batches, not crash or durability proof.
 start=time.perf_counter()
 out,s=await batch(b.rows[:12],2)
 cp=P/'checkpoint.json';cp.write_text(json.dumps(out,ensure_ascii=False))
 seen={r['id'] for r in json.loads(cp.read_text()) if 'pred' in r}
 remaining=[r for r in b.rows[:24] if r['id'] not in seen]
 out2,s2=await batch(remaining,2); merged=json.loads(cp.read_text())+out2
 report['resume']={'completed_before_pause':len(seen),'remaining':len(remaining),'unique':len(set(x['id'] for x in merged)),'total':len(merged),'valid':sum('pred' in x for x in merged),'elapsed_s':time.perf_counter()-start,'simulated_pause':True}
 (P/'resume.json').write_text(json.dumps(merged,ensure_ascii=False,indent=2))
 (P/'replay-summary.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
 print(report['repeat'],report['resume'],flush=True)
asyncio.run(main())
