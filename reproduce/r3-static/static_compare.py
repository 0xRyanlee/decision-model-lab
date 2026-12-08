"""Static synthetic image retrieval comparison. No actions, no real screenshots."""
import pathlib,sys,time,hashlib,json,resource,math,statistics,os
import numpy as np
from PIL import Image
import mlx.core as mx
P=pathlib.Path(os.environ['R3_WORK_DIR'])
sys.path.insert(0,str(P/'vjepa2.1-mlx'/'src'))
from vjepa2_1_mlx.models.vision_transformer import build_vjepa2_1_model
weight=P/'vjepa2.1-base-encoder-fp16.safetensors'
with weight.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
assert h=='60de5fc3e6bdcb026b00c7e5d4c0f485f634dc42bb2397296ec45341a62de7e8'
data=json.loads((P/'static-manifest.json').read_text());model_start=time.perf_counter();model=build_vjepa2_1_model('vjepa2_1_vit_base_384')
weights={}
for k,v in mx.load(str(weight)).items():
 if v.ndim==5 and k.endswith('weight'):v=v.transpose(0,2,3,4,1)
 elif v.ndim==4 and k.endswith('weight'):v=v.transpose(0,2,3,1)
 weights[k]=v
model.load_weights(list(weights.items()),strict=True);mx.eval(model.parameters())
load_s=time.perf_counter()-model_start
def norm(x):
 x=x.astype(np.float32).ravel();return x/(np.linalg.norm(x)+1e-12)
features={};pixels={};times={}
for i,r in enumerate(data):
 im=Image.open(P/'static-fixtures'/r['file']).convert('RGB')
 t=time.perf_counter(); pixels[r['file']]=np.asarray(im.resize((32,32),Image.Resampling.BILINEAR),dtype=np.float32)/255.;pix_ms=(time.perf_counter()-t)*1000
 t=time.perf_counter()
 x=np.asarray(im,dtype=np.float32)/255.;x=(x-np.array([.485,.456,.406],dtype=np.float32))/np.array([.229,.224,.225],dtype=np.float32)
 z=model(mx.array(x.transpose(2,0,1)[None,:,None,:,:],dtype=mx.float16));mx.eval(z);v=np.asarray(z,dtype=np.float32)[0]
 assert v.shape==(576,768) and np.isfinite(v).all()
 vec1=norm(v.mean(axis=0));vec2=norm(v.reshape(4,6,4,6,768).mean(axis=(1,3)))
 features[r['file']]=(vec1,vec2);times[r['file']]={'embed_ms':(time.perf_counter()-t)*1000,'pixel_preprocess_ms':pix_ms}
 if (i+1)%22==0:print('encoded',i+1,'/',len(data),flush=True)
rows=[]
for r in data:
 if r['split']!='query':continue
 refs=[rr for rr in data if rr['suite']==r['suite'] and rr['split']=='reference']
 t=time.perf_counter();px=min(refs,key=lambda q:np.abs(pixels[q['file']]-pixels[r['file']]).mean());pixel_search=(time.perf_counter()-t)*1000
 t=time.perf_counter();a=max(refs,key=lambda q:float(features[q['file']][0]@features[r['file']][0]));global_search=(time.perf_counter()-t)*1000
 t=time.perf_counter();b=max(refs,key=lambda q:float(features[q['file']][1]@features[r['file']][1]));grid_search=(time.perf_counter()-t)*1000
 rows.append({**r,'pixel_pred':px['label'],'global_pred':a['label'],'grid_pred':b['label'],'pixel_ms':times[r['file']]['pixel_preprocess_ms']+pixel_search,'global_ms':times[r['file']]['embed_ms']+global_search,'grid_ms':times[r['file']]['embed_ms']+grid_search})
summary={'n_images':len(data),'references':sum(r['split']=='reference' for r in data),'queries':len(rows),'model_load_s':load_s,'encoder_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'first_embedding_ms':times[data[0]['file']]['embed_ms'],'encoder_weight_sha256':h,'encoder_dtype':str(next(iter(weights.values())).dtype),'by_suite':{},'notes':'Single-image features only; predeclared nearest reference (L1 pixels, mean pooled cosine, 4x4 pooled spatial cosine); no trained probes, no generalization claim.'}
for suite in ('shapes','text'):
 a=[r for r in rows if r['suite']==suite];summary['by_suite'][suite]={}
 for arm in ('pixel','global','grid'):
  ms=sorted(r[arm+'_ms'] for r in a);summary['by_suite'][suite][arm]={'correct':sum(r[arm+'_pred']==r['label'] for r in a),'n':len(a),'p50_ms':statistics.median(ms),'p95_ms':ms[math.ceil(.95*len(ms))-1]}
(P/'static-results.json').write_text(json.dumps({'summary':summary,'rows':rows,'per_file_timing':times},indent=2))
print(json.dumps(summary,indent=2),flush=True)
