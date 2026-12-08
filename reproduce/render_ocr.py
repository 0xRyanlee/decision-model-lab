from PIL import Image, ImageDraw, ImageFont
import json, pathlib
P=pathlib.Path(__file__).resolve().parents[1]/".local"/"reproduce"
P.mkdir(parents=True,exist_ok=True)
data=json.loads((P/'fixtures.json').read_text())
(P/'images').mkdir(exist_ok=True)
font='/Library/Fonts/Arial Unicode.ttf'
for r in data:
 text=r['state'].split(' | ')[1] if 'Mock workspace panel | ' in r['state'] else r['state'].removeprefix('Captured synthetic accessibility text: ').removesuffix(' | No other evidence.')
 im=Image.new('RGB',(1200,320),'#f0f4fa');d=ImageDraw.Draw(im)
 d.rounded_rectangle((20,20,1180,300),20,fill='white',outline='#918fa3',width=2)
 d.text((50,45),'TEST WORKSPACE',font=ImageFont.truetype(font,30),fill='#222222')
 d.text((50,120),text,font=ImageFont.truetype(font,28),fill='#202020')
 im.save(P/'images'/(r['id']+'.png'))
 r['expected_text']=text
(P/'image_truth.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))
