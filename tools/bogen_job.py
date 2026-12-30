# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow"]
# ///
# Übersichts-Bögen für Kev als HF-Job. env RAW = Repo-Adresse mit Commit · SERIE = g153 · NAME = Sonntag-10-Januar · EXTRA = JSON [["14:00","mehrwert/MW43….jpg"]] (Repo-Pfad)
# Liest tools/<serie>/<serie>_posts.json und modelle.json. Ergebnis: HF boards<Nr>/<NAME>-Teil-1.jpg und -Teil-2.jpg (je 12, Uhrzeit · Modell, C rot)
import os,io,json,requests
from PIL import Image,ImageDraw,ImageFont
from huggingface_hub import HfApi,CommitOperationAdd
RAW=os.environ['RAW']; S=os.environ['SERIE']; N=S[1:]; NAME=os.environ['NAME']; DS='kevrsztorm/fitmitkev-bilder'
g=lambda u:(lambda r:(r.raise_for_status(),r.content)[1])(requests.get(u,timeout=120))
open('f.ttf','wb').write(g(f'{RAW}/tools/fonts/Poppins-Bold.ttf')); f=ImageFont.truetype('f.ttf',36)
M=json.loads(g(f'{RAW}/tools/{S}/modelle.json')); L=[]
for p in json.loads(g(f'{RAW}/tools/{S}/{S}_posts.json')): L.append((p['date'][11:16],'C' if 'seedream' in M[p['key']] else 'A',f"https://huggingface.co/datasets/{DS}/resolve/main/boards{N}/G{N}-{p['key']}-ohneBox.jpg?v={os.environ.get('V','1')}"))
for t,x in json.loads(os.environ.get('EXTRA') or '[]'): L.append((t,'',f'{RAW}/{x}'))
L.sort(); ops=[]
for i in range(0,len(L),12):
    T=L[i:i+12]; s=Image.new('RGB',(4*540,((len(T)+3)//4)*735),'white'); d=ImageDraw.Draw(s)
    for j,(t,m,u) in enumerate(T):
        x,y=(j%4)*540,(j//4)*735; d.text((x+10,y+6),t,font=f,fill=(0,0,0))
        if m: d.text((x+140,y+6),'· '+m,font=f,fill=(193,32,43) if m=='C' else (0,0,0))
        s.paste(Image.open(io.BytesIO(g(u))).convert('RGB').resize((540,675),Image.LANCZOS),(x,y+60))
    b=io.BytesIO(); s.save(b,'JPEG',quality=88); ops.append(CommitOperationAdd(path_in_repo=f'boards{N}/{NAME}-Teil-{i//12+1}.jpg',path_or_fileobj=b.getvalue()))
HfApi(token=os.environ['HF_TOKEN']).create_commit(repo_id=DS,repo_type='dataset',operations=ops,commit_message='Bogen'); print('OK',len(L))
