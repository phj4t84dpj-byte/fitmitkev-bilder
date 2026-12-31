# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow", "numpy"]
# ///
# Vergleicht den Hintergrund der Rezeptbilder mehrerer Tage. env TAGE = JSON [["Di 29.12.","g139"],…], RAW, ZIEL (HF-Pfad jpg), JE (Bilder je Tag)
# Zeile je Tag; dazu Mittelwert Wand (oben Mitte rechts) und Tisch (unten links neben dem Foto) als Farbfeld und Zahl.
import os,io,json,requests,numpy as np
from PIL import Image,ImageDraw,ImageFont
from huggingface_hub import HfApi
RAW=os.environ['RAW']; T=json.loads(os.environ['TAGE']); JE=int(os.environ.get('JE','6')); N=lambda s:s[1:]
g=lambda u:(lambda r:(r.raise_for_status(),r.content)[1])(requests.get(u,timeout=120))
open('f.ttf','wb').write(g(f'{RAW}/tools/fonts/Poppins-Bold.ttf')); f=ImageFont.truetype('f.ttf',26)
W,H=300,375; s=Image.new('RGB',(230+JE*W,len(T)*H),'white'); d=ImageDraw.Draw(s)
for j,(name,ser) in enumerate(T):
    P=json.loads(g(f'{RAW}/tools/{ser}/{ser}_posts.json')); step=max(1,len(P)//JE); P=P[::step][:JE]; wa=[];ti=[]
    for i,p in enumerate(P):
        u=p['media'].replace('boards155/G156','boards156/G156')
        im=Image.open(io.BytesIO(g(u))).convert('RGB').resize((1080,1350)); a=np.asarray(im,dtype=float)
        wa.append(np.median(a[620:680,300:420].reshape(-1,3),0)); ti.append(np.median(a[1315:1345,300:420].reshape(-1,3),0))
        s.paste(im.resize((W,H)),(230+i*W,j*H))
    d.text((8,j*H+8),name,font=f,fill=(0,0,0))
    for k,(t,v) in enumerate((('Mitte',wa),('Tisch',ti))):
        m=tuple(int(x) for x in np.median(np.array(v),0)); d.text((8,j*H+60+k*150),t,font=f,fill=(0,0,0)); d.rectangle((8,j*H+95+k*150,210,j*H+190+k*150),fill=m); print(name,t,m)
b=io.BytesIO(); s.save(b,'JPEG',quality=86); HfApi(token=os.environ['HF_TOKEN']).upload_file(path_or_fileobj=b.getvalue(),path_in_repo=os.environ['ZIEL'],repo_id='kevrsztorm/fitmitkev-bilder',repo_type='dataset'); print('OK')
