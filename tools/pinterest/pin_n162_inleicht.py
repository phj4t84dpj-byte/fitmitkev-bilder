# Pin n162 (Mo 28.12.2026, 15:30): Überschrift und Titel mit „nur in leicht“ (Regel: „wie bei Oma“ nur zusammen mit „in leicht“).
# Baut nur dieses eine Pin-Bild neu (gleicher Look wie build_pins4.py) und ändert den Titel in pins4.json; alles andere bleibt, wie es ist.
import json, os, textwrap
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/fitmitkev-bilder'; F=f'{R}/tools/fonts/gf/ofl' if os.path.isdir(f'{R}/tools/fonts/gf/ofl') else '/tmp/claude-0/-home-claude/62a14d94-6bfc-5e5c-b2da-15988fbe030e/scratchpad/fonts/gf/ofl'
NAVY=(18,33,63); RED=(193,32,43)
fP=lambda n: ImageFont.truetype(f'{F}/poppins/Poppins-Bold.ttf',n)
fS=lambda n: ImageFont.truetype(f'{F}/poppins/Poppins-SemiBold.ttf',n)
def pin_image(fn,name,kcal,unit):
    src=Image.open(f"{R}/boards/{fn}").convert('RGB').resize((1000,1250),Image.LANCZOS)
    im=Image.new('RGB',(1000,1500),(233,219,199)); top=Image.new('RGB',(1000,250)); d=ImageDraw.Draw(top)
    for y in range(250):
        t=y/249; d.line([(0,y),(1000,y)],fill=(int(240-14*t),int(229-18*t),int(212-22*t)))
    im.paste(top,(0,0)); im.paste(src,(0,250)); d=ImageDraw.Draw(im); size=64
    while True:
        f=fP(size); lines=textwrap.wrap(name,width=max(8,int(1900/size)))
        if len(lines)<=2 and all(d.textlength(l,font=f)<=930 for l in lines): break
        size-=2
    lh=size*1.12; y0=(170-lh*len(lines))/2+12
    for i,l in enumerate(lines): d.text((500,y0+i*lh),l,font=f,fill=NAVY,anchor='mt')
    d.text((500,190),f"nur {kcal} kcal {unit} · leicht & lecker",font=fS(36),fill=RED,anchor='mt')
    return im
P=json.load(open(f'{R}/tools/pinterest/pins4.json',encoding='utf-8'))
p=[x for x in P if x['n']==162][0]; assert p['key']=='Eierlikoerkuchen' and p['kcal']==150
p['name']='Eierlikörkuchen wie bei Oma, nur in leicht'; p['title']='Eierlikörkuchen wie bei Oma, nur in leicht – 150 kcal pro Stück'
pin_image('G133-Eierlikoerkuchen-ohneBox.jpg',p['name'],150,'pro Stück').save(f"{R}/pins/{p['file']}",quality=90)
json.dump(P,open(f'{R}/tools/pinterest/pins4.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(p['title'],len(p['title']))
