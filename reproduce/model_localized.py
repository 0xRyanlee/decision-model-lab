import compare_models as c, importlib, time, json, pathlib
import laya_mlx as lm
c.data=[r for r in c.data if r['lang']=='zh']
c.q={'status':{'type':'choice','instructions':'只依畫面提供的證據判斷狀態，不推測未提供的資訊。','criteria':{'complete':'操作已完成且結果已核對驗收','running':'操作仍在執行中，尚未完成','review':'需要使用者確認或審閱','blocked':'明確前置條件失敗導致工作停止','unknown':'資訊不足，無法判斷狀態'}}}
t=time.perf_counter();model=lm.load(str(pathlib.Path(__import__('sys').argv[1])/'laya-multilingual'));c.evaluate('laya-multilingual-zh-prompt',model.predict,time.perf_counter()-t)
