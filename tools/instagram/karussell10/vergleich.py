# /// script
# dependencies = ["huggingface_hub>=0.30", "pillow", "requests"]
# ///
# Mehrere Karussells nebeneinander. env RAW, LISTE = JSON [["A","Titel","ordner/NN-Key",Anzahl], ...], ZIEL (HF-Ordner): Titelbilder.jpg (alle Bild 1 gross) und Alle-Bilder.jpg (je Karussell eine Zeile)
import os,io,json,requests
from huggingface_hub import HfApi,hf_hub_download,CommitOperationAdd as Op
from PIL import Image,ImageDraw,ImageFont
T=os.environ["HF_TOKEN"]; R="kevrsztorm/fitmitkev-bilder"; Z=os.environ["ZIEL"]; L=json.loads(os.environ["LISTE"])
F=requests.get(os.environ["RAW"]+"/tools/fonts/Poppins-Bold.ttf",timeout=60).content; f=lambda s:ImageFont.truetype(io.BytesIO(F),s)
g=lambda p,i:Image.open(hf_hub_download(R,f"{p}-{i}.jpg",repo_type="dataset",token=T)).convert("RGB")
B=[[g(p,i) for i in range(1,n+1)] for _,_,p,n in L]; ops=[]
def raus(im,n): b=io.BytesIO(); im.save(b,"JPEG",quality=90); ops.append(Op(f"{Z}/{n}.jpg",b.getvalue()))
w,h=760,950; s=Image.new("RGB",(len(L)*(w+30)+30,h+150),"white"); d=ImageDraw.Draw(s)
for k,b in enumerate(B): x=30+k*(w+30); d.text((x,30),L[k][0],font=f(70),fill=(206,38,38)); s.paste(b[0].resize((w,h),Image.LANCZOS),(x,130))
raus(s,"Titelbilder")
w,h=400,500; m=max(map(len,B)); s=Image.new("RGB",(m*(w+16)+16,len(L)*(h+96)+16),"white"); d=ImageDraw.Draw(s)
for k,b in enumerate(B):
    y=16+k*(h+96); d.text((16,y),f"{L[k][0]}: {L[k][1]}",font=f(46),fill=(28,28,28))
    for i,im in enumerate(b): s.paste(im.resize((w,h),Image.LANCZOS),(16+i*(w+16),y+72))
raus(s,"Alle-Bilder"); HfApi(token=T).create_commit(R,ops,commit_message="Vergleich",repo_type="dataset"); print("FERTIG")
