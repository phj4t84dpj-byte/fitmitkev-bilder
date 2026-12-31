# /// script
# dependencies = ["huggingface_hub>=0.30", "pillow", "numpy", "imageio-ffmpeg"]
# ///
# Standbilder aus Rohvideos fuer Karussells. env LISTE = JSON [["name","pfad/im/dataset.mp4",sekunde,anfang_y 0..1], ...], ORDNER, BOGEN. Nimmt im Umkreis von 0,12 s das schaerfste Bild, 4:5, 1080x1350.
import os,io,json,subprocess,numpy as np,imageio_ffmpeg
from huggingface_hub import HfApi,hf_hub_download,CommitOperationAdd as Op
from PIL import Image,ImageDraw,ImageFilter
T=os.environ["HF_TOKEN"]; R="kevrsztorm/fitmitkev-bilder"; O=os.environ["ORDNER"]; FF=imageio_ffmpeg.get_ffmpeg_exe(); ops=[]; th=[]
for n,p,t,fy in json.loads(os.environ["LISTE"]):
    v=hf_hub_download(R,p,repo_type="dataset",token=T); os.makedirs("/tmp/f",exist_ok=True)
    for x in os.listdir("/tmp/f"): os.remove("/tmp/f/"+x)
    subprocess.run([FF,"-v","error","-ss",str(max(0,t-.12)),"-i",v,"-t","0.24","/tmp/f/%03d.png"],check=True)
    best=max((Image.open("/tmp/f/"+x).convert("RGB") for x in sorted(os.listdir("/tmp/f"))),key=lambda i:float(np.asarray(i.convert("L").filter(ImageFilter.FIND_EDGES),dtype=float).var()))
    w,h=best.size; nh=round(w*1.25); y=round((h-nh)*fy); im=best.crop((0,y,w,y+nh)).resize((1080,1350),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,45,2))
    b=io.BytesIO(); im.save(b,"JPEG",quality=95,subsampling=0); ops.append(Op(f"{O}/{n}.jpg",b.getvalue())); th.append((n,im.resize((480,600)))); print(n,w,h,flush=True)
c=5; r=(len(th)+c-1)//c; S=Image.new("RGB",(c*490,r*610),"white"); d=ImageDraw.Draw(S)
for k,(n,i) in enumerate(th): x,y=(k%c)*490,(k//c)*610; S.paste(i,(x,y)); d.rectangle((x,y,x+220,y+32),fill="black"); d.text((x+6,y+4),n,fill="yellow",font_size=22)
b=io.BytesIO(); S.save(b,"JPEG",quality=90); ops.append(Op(f"{O}/_{os.environ['BOGEN']}.jpg",b.getvalue())); HfApi(token=T).create_commit(R,ops,commit_message="Standbilder",repo_type="dataset"); print("FERTIG")
