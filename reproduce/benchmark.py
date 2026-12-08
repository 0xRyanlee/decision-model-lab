import concurrent.futures as cf, itertools, json, time, urllib.request, pathlib, random, statistics, math, subprocess, os, sys
P=pathlib.Path(__file__).resolve().parents[1]/".local"/"reproduce"
P.mkdir(parents=True,exist_ok=True)
URL='http://127.0.0.1:18099/v1/systemone'
criteria={'complete':'Verified operation completed; result checked','running':'Operation still in progress','review':'Requires human decision or acceptance','blocked':'Execution stopped by explicit prerequisite failure','unknown':'Not enough evidence to classify'}
samples={
'complete':[('Export finished; output opens and row count matches.','已匯出，檔案可開啟且列數吻合。'),('Preview saved and independently checked.','預覽已儲存並通過獨立核對。'),('All checks passed; expected result visible.','所有檢查通過，預期結果已顯示。'),('Report generated and validated against fixture.','報告已生成，與測試資料核對一致。'),('File copied and checksum verified.','檔案複製完畢，雜湊驗證通過。'),('Task finished; receipt confirms expected state.','任務完成，驗收記錄確認結果。')],
'running':[('Progress 35%; export continues.','進度35%，匯出仍在執行。'),('Renderer is creating preview; wait.','渲染器正在生成預覽。'),('Three of five checks are still running.','五項檢查仍有三項執行中。'),('Loading results, spinner visible.','結果載入中，顯示轉圈。'),('File copy active; bytes increasing.','複製進行中，位元組數增加。'),('Report computation has not finished.','報告計算尚未完成。')],
'review':[('Preview ready; awaiting owner selection.','預覽就緒，等待使用者選擇。'),('Two proposed formats need owner confirmation.','兩個格式待使用者確認。'),('Draft ready; approval not yet granted.','草稿就緒，尚未核准。'),('Operator needs to choose grouping method.','操作者須選擇分組方式。'),('Checklist requests acceptance by reviewer.','檢查表等待審閱者驗收。'),('Task paused pending user preference.','任務暫停等待個人偏好。')],
'blocked':[('Export cannot start: required fixture missing.','必要測試資料缺失，無法開始匯出。'),('Renderer stopped: unsupported format.','格式不支援，渲染器已停止。'),('Check stopped because prerequisite unavailable.','前置條件不可用，檢查已停止。'),('Test cannot continue; local mock service unavailable.','本地模擬服務不可用，測試無法繼續。'),('Output missing, operation failed and stopped.','輸出不存在，操作失敗並停止。'),('Required source not present; job cannot run.','必要來源不存在，工作無法執行。')],
'unknown':[('Only a title is visible; no status shown.','只看到標題，沒有狀態。'),('Screen is blank; no indication of progress.','畫面空白，沒有進度資訊。'),('Two status indicators disagree; no receipt.','兩個狀態指示互相矛盾，無驗收記錄。'),('Only a timestamp appears; outcome not shown.','只有時間戳記，結果未顯示。'),('Panel cropped; no meaningful evidence.','面板被裁切，無有效證據。'),('Status is unavailable; no other details.','狀態未提供，也無其他細節。')]}
rows=[]
for label,pairs in samples.items():
 for i,pair in enumerate(pairs):
  for lang,st in zip(('en','zh'),pair):
   for template in (0,1):
    context = ('Mock workspace panel | '+st) if template==0 else ('Captured synthetic accessibility text: '+st+' | No other evidence.')
    rows.append({'id':f'{label}-{i}-{lang}-{template}','gold':label,'lang':lang,'state':context})
random.Random(20261208).shuffle(rows)
(P/'fixtures.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
def ask(row):
 t=time.perf_counter()
 try:
  payload={'state':row['state'],'questions':{'status':{'type':'choice','instructions':'Classify the displayed status only. Do not infer missing evidence.','criteria':criteria}}}
  with urllib.request.urlopen(urllib.request.Request(URL,data=json.dumps(payload,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'}),timeout=30) as r: result=json.load(r)
  a=result['answers']['status']
  return {**row,'pred':a.get('choice'),'probs':a.get('probabilities'),'confidence':a.get('confidence'),'usage':result.get('usage'),'ms':(time.perf_counter()-t)*1000}
 except Exception as e: return {**row,'error':str(e),'ms':(time.perf_counter()-t)*1000}
def summary(r,elapsed):
 ms=sorted(x['ms'] for x in r); valid=[x for x in r if 'pred' in x]
 return {'n':len(r),'valid':len(valid),'accuracy':sum(x['pred']==x['gold'] for x in valid)/len(r),'seconds':elapsed,'throughput':len(r)/elapsed,'p50_ms':statistics.median(ms),'p95_ms':ms[math.ceil(.95*len(ms))-1],'max_ms':max(ms),'by_lang':{l:{'n':sum(x['lang']==l for x in r),'correct':sum(x.get('pred')==x['gold'] and x['lang']==l for x in r)} for l in ('en','zh')},'thresholds':{str(h):{'accepted':sum(max((x.get('probs') or {'x':0}).values())>=h for x in valid),'errors':sum(max((x.get('probs') or {'x':0}).values())>=h and x['pred']!=x['gold'] for x in valid)} for h in (.5,.7,.9)}}
def run(name,rs,n):
 t=time.perf_counter()
 with cf.ThreadPoolExecutor(max_workers=n) as pool: out=list(pool.map(ask,rs))
 report=summary(out,time.perf_counter()-t)
 (P/(name+'.json')).write_text(json.dumps({'summary':report,'rows':out},ensure_ascii=False,indent=2))
 print(name,json.dumps(report),flush=True)
 return report
if __name__=='__main__':
 mode=sys.argv[1]
 if mode=='full': run('accuracy120',rows,1)
 else:
  for n in (1,2,4,8,16):
   r=run(f'{mode}-c{n}',rows[:24],n)
   if r['valid']<24 or r['p95_ms']>12000: break
