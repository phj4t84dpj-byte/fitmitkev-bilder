# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow"]
# ///
# Pins als HF-Job zeichnen (Boards liegen nur im HF-Datensatz). env RAW = Repo-Adresse mit Commit, PINS = pins7.json, VON/BIS = Pin-Nummern. Ergebnis: HF pins/<file>, Bogen pins/_bogen_<VON>.jpg
import os, io, json, re, textwrap, requests
from PIL import Image, ImageDraw, ImageFont
from huggingface_hub import HfApi, CommitOperationAdd
RAW=os.environ['RAW']; g=lambda u:(lambda r:(r.raise_for_status(),r.content)[1])(requests.get(u,timeout=90))
for f in ('Poppins-Bold','Poppins-SemiBold'): open(f+'.ttf','wb').write(g(f'{RAW}/tools/fonts/{f}.ttf'))
NAVY=(18,33,63); RED=(193,32,43); fP=lambda n: ImageFont.truetype('Poppins-Bold.ttf',n); fS=lambda n: ImageFont.truetype('Poppins-SemiBold.ttf',n)
P=[p for p in json.loads(g(f"{RAW}/tools/pinterest/{os.environ['PINS']}")) if int(os.environ['VON'])<=p['n']<=int(os.environ['BIS'])]
ops=[]; T=[]
for p in P:
    src=Image.open(io.BytesIO(g(p['board_url']))).convert('RGB').resize((1000,1250),Image.LANCZOS)
    im=Image.new('RGB',(1000,1500),(233,219,199)); top=Image.new('RGB',(1000,250)); d=ImageDraw.Draw(top)
    for y in range(250):
        t=y/249; d.line([(0,y),(1000,y)],fill=(int(240-14*t),int(229-18*t),int(212-22*t)))
    im.paste(top,(0,0)); im.paste(src,(0,250)); d=ImageDraw.Draw(im); size=64
    while True:
        f=fP(size); lines=textwrap.wrap(p['name'],width=max(8,int(1900/size)))
        if len(lines)<=2 and all(d.textlength(l,font=f)<=930 for l in lines): break
        size-=2
    lh=size*1.12; y0=(170-lh*len(lines))/2+12
    for i,l in enumerate(lines): d.text((500,y0+i*lh),l,font=f,fill=NAVY,anchor='mt')
    d.text((500,190),f"nur {p['kcal']} kcal {p['unit']} · leicht & lecker",font=fS(36),fill=RED,anchor='mt')
    b=io.BytesIO(); im.save(b,'JPEG',quality=90); ops.append(CommitOperationAdd(path_in_repo=f"pins/{p['file']}",path_or_fileobj=b.getvalue())); T.append(im.resize((400,600)))
s=Image.new('RGB',(400*6,600*((len(T)+5)//6)),'white')
for i,t in enumerate(T): s.paste(t,((i%6)*400,(i//6)*600))
b=io.BytesIO(); s.save(b,'JPEG',quality=85); ops.append(CommitOperationAdd(path_in_repo=f"pins/_bogen_{os.environ['VON']}.jpg",path_or_fileobj=b.getvalue()))
HfApi(token=os.environ['HF_TOKEN']).create_commit(repo_id='kevrsztorm/fitmitkev-bilder',repo_type='dataset',operations=ops,commit_message='Pins'); print('OK',len(P))
