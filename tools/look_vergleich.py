# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow"]
# ///
# Bilder-Vergleich für Kev: env ZEILEN = JSON [["A · Titel",["hf-pfad.jpg",…]],…] · ZIEL (HF-Pfad jpg) · RAW (für die Schrift)
import os,io,json,requests
from PIL import Image,ImageDraw,ImageFont
from huggingface_hub import HfApi
g=lambda u:(lambda r:(r.raise_for_status(),r.content)[1])(requests.get(u,timeout=120)); DS='kevrsztorm/fitmitkev-bilder'
open('f.ttf','wb').write(g(os.environ['RAW']+'/tools/fonts/Poppins-Bold.ttf')); f=ImageFont.truetype('f.ttf',46); Z=json.loads(os.environ['ZEILEN']); W,H,K=640,800,80
s=Image.new('RGB',(max(len(p) for _,p in Z)*W,len(Z)*(H+K)),'white'); d=ImageDraw.Draw(s)
for j,(t,P) in enumerate(Z):
    d.text((14,j*(H+K)+10),t,font=f,fill=(0,0,0))
    for i,p in enumerate(P): s.paste(Image.open(io.BytesIO(g(f'https://huggingface.co/datasets/{DS}/resolve/main/{p}'))).convert('RGB').resize((W,H),Image.LANCZOS),(i*W,j*(H+K)+K))
b=io.BytesIO(); s.save(b,'JPEG',quality=88); HfApi(token=os.environ['HF_TOKEN']).upload_file(path_or_fileobj=b.getvalue(),path_in_repo=os.environ['ZIEL'],repo_id=DS,repo_type='dataset'); print('OK')
