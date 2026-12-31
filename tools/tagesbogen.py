# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow"]
# ///
# Bogen für Kev mit Uhrzeit über jedem Bild. env LISTE = JSON [["06:30","hf-pfad.jpg"],…] · ZIEL (HF-Pfad jpg) · RAW · SPALTEN (4)
import os,io,json,requests
from PIL import Image,ImageDraw,ImageFont
from huggingface_hub import HfApi
g=lambda u:(lambda r:(r.raise_for_status(),r.content)[1])(requests.get(u,timeout=120)); DS='kevrsztorm/fitmitkev-bilder'
open('f.ttf','wb').write(g(os.environ['RAW']+'/tools/fonts/Poppins-Bold.ttf')); f=ImageFont.truetype('f.ttf',36); L=json.loads(os.environ['LISTE']); sp=int(os.environ.get('SPALTEN','4')); W,H,K=540,675,60
s=Image.new('RGB',(sp*W,((len(L)+sp-1)//sp)*(H+K)),'white'); d=ImageDraw.Draw(s)
for i,(t,p) in enumerate(L):
    x,y=(i%sp)*W,(i//sp)*(H+K); d.text((x+10,y+6),t,font=f,fill=(0,0,0)); s.paste(Image.open(io.BytesIO(g(f'https://huggingface.co/datasets/{DS}/resolve/main/{p}?v={os.environ.get("V","1")}'))).convert('RGB').resize((W,H),Image.LANCZOS),(x,y+K))
b=io.BytesIO(); s.save(b,'JPEG',quality=88); HfApi(token=os.environ['HF_TOKEN']).upload_file(path_or_fileobj=b.getvalue(),path_in_repo=os.environ['ZIEL'],repo_id=DS,repo_type='dataset'); print('OK',len(L))
