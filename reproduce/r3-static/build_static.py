"""First party synthetic visual facts, no screenshots from real apps."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json,math,os
P=Path(os.environ['R3_WORK_DIR'])
D=P/'static-fixtures';D.mkdir(exist_ok=True)
pal=[('#f6f8fc','#172033','#5078cc'),('#182030','#e7effa','#e8a94e'),('#fff6ec','#372b23','#578c6c'),('#f0f1f7','#202438','#936ec2'),('#173033','#e4f1ed','#eba77e'),('#f8f9ef','#282f2a','#3c6b9b'),('#302036','#f7e8ff','#8bcbb8'),('#e8f1f9','#172535','#b75973')]
pos=[(192,192),(192,192),(190,161),(148,209),(238,185),(192,215),(181,149),(208,226)]
fonts=['/System/Library/Fonts/Supplemental/Arial.ttf','/System/Library/Fonts/Supplemental/Helvetica.ttc','/System/Library/Fonts/Supplemental/Georgia.ttf','/System/Library/Fonts/Supplemental/Verdana.ttf']
fallback='/System/Library/Fonts/Supplemental/Arial.ttf'
fonts=[x if Path(x).exists() else fallback for x in fonts]
manifest=[]
for style in range(8):
 bg,fg,accent=pal[style]
 for shape in ('circle','square','triangle'):
  for count in (1,2):
   label=f'{count}-{shape}'
   im=Image.new('RGB',(384,384),bg);d=ImageDraw.Draw(im)
   if style%3==1:d.rounded_rectangle((25,26,359,357),radius=20,outline=accent,width=3)
   if style%3==2:d.line((27,325,358,325),fill=accent,width=4)
   cx,cy=pos[style]; half=42+style%3*7
   for i in range(count):
    ox=cx if count==1 else cx+(i*2-1)*(half+8)
    if shape=='circle':d.ellipse((ox-half,cy-half,ox+half,cy+half),fill=fg)
    elif shape=='square':d.rectangle((ox-half,cy-half,ox+half,cy+half),fill=fg)
    else:d.polygon([(ox,cy-half),(ox-half,cy+half),(ox+half,cy+half)],fill=fg)
   name=f'shape-{label}-{style}.png';im.save(D/name)
   manifest.append({'file':name,'suite':'shapes','label':label,'style':style,'split':'reference' if style<2 else 'query'})
 for label in ('DRAFT','APPROVED','REVIEW','RUNNING','UNAVAILABLE'):
  im=Image.new('RGB',(384,384),bg);d=ImageDraw.Draw(im)
  if style%2==0:d.rounded_rectangle((20,40,364,340),radius=18,outline=accent,width=3)
  else:d.line((25,101,359,101),fill=accent,width=4)
  font=ImageFont.truetype(fonts[style%4],31 if label=='UNAVAILABLE' else 37)
  box=d.textbbox((0,0),label,font=font);x=(384-(box[2]-box[0]))//2
  cy=pos[style][1];d.text((x,cy),label,font=font,fill=fg)
  name=f'text-{label.lower()}-{style}.png';im.save(D/name)
  manifest.append({'file':name,'suite':'text','label':label,'style':style,'split':'reference' if style<2 else 'query'})
(P/'static-manifest.json').write_text(json.dumps(manifest,indent=2))
print(len(manifest),'images',sum(r['split']=='query' for r in manifest),'queries')
