# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow"]
# ///
# env BASIS (Anfang der Bildadresse), LISTE = "zeit_id=name zeit_id=name ...", ORDNER, BOGEN (Name)
import os, io, requests
from huggingface_hub import HfApi, CommitOperationAdd as Op
from PIL import Image, ImageDraw
api=HfApi(token=os.environ["HF_TOKEN"]); REPO="kevrsztorm/fitmitkev-bilder"; O=os.environ["ORDNER"]; ops=[]; th=[]
for e in os.environ["LISTE"].split():
    i,n=e.split("="); im=Image.open(io.BytesIO(requests.get(f"{os.environ['BASIS']}{i}.png",timeout=120).content)).convert("RGB")
    w,h=im.size
    if w/h>.8: nw=round(h*.8); im=im.crop(((w-nw)//2,0,(w-nw)//2+nw,h))
    else: nh=round(w/.8); im=im.crop((0,(h-nh)//2,w,(h-nh)//2+nh))
    im=im.resize((1080,1350),Image.LANCZOS); b=io.BytesIO(); im.save(b,"JPEG",quality=94); ops.append(Op(f"{O}/{n}.jpg",b.getvalue())); th.append((n,im.resize((480,600))))
c=4; r=(len(th)+c-1)//c; S=Image.new("RGB",(c*490,r*610),"white"); d=ImageDraw.Draw(S)
for k,(n,t) in enumerate(th):
    x,y=(k%c)*490,(k//c)*610; S.paste(t,(x,y)); d.rectangle((x,y,x+200,y+32),fill="black"); d.text((x+6,y+4),n,fill="yellow",font_size=22)
b=io.BytesIO(); S.save(b,"JPEG",quality=88); ops.append(Op(f"{O}/_{os.environ['BOGEN']}.jpg",b.getvalue()))
api.create_commit(REPO,ops,commit_message="Fotos",repo_type="dataset"); print("OK",len(th))
