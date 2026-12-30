# /// script
# dependencies = ["huggingface_hub>=0.30", "pillow", "requests"]
# ///
# Karussells 1080x1350 aus slides.json bauen. env: RAW (Commit-Basis), PLAN (json im Repo), FOTOS (HF-Ordner), ZIEL (HF-Ordner), NUR (optional: Karussell-Nummern "1,2")
import os, io, json, requests
from huggingface_hub import HfApi, hf_hub_download
from PIL import Image, ImageDraw, ImageFont, ImageFilter
TOK=os.environ["HF_TOKEN"]; api=HfApi(token=TOK); REPO="kevrsztorm/fitmitkev-bilder"
RAW=os.environ["RAW"]; ZIEL=os.environ["ZIEL"]; FO=os.environ["FOTOS"]
W,H=1080,1350; R=(206,38,38); INK=(28,28,28); PAP=(247,245,240)
def hol(p): r=requests.get(RAW+"/"+p,timeout=60); r.raise_for_status(); return r.content
FB=hol("tools/fonts/Poppins-Bold.ttf"); FS=hol("tools/fonts/Poppins-SemiBold.ttf")
_c={}
def f(s,b=True):
    if (s,b) not in _c: _c[(s,b)]=ImageFont.truetype(io.BytesIO(FB if b else FS),s)
    return _c[(s,b)]
_p={}
def foto(n,w=W,h=H,fx=.5,fy=.5,z=1.0):
    if n not in _p: _p[n]=Image.open(hf_hub_download(REPO,f"{FO}/{n}.jpg",repo_type="dataset",token=TOK)).convert("RGB")
    im=_p[n]; s=max(w/im.width,h/im.height)*z; im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    x=round((im.width-w)*fx); y=round((im.height-h)*fy); return im.crop((x,y,x+w,y+h))
def umbruch(d,t,fo,mw):
    import re
    t=re.sub(r"(\d|½|x) (?=[\wäöüÄÖÜ°(])",lambda m:m[1]+"\u00a0",t)
    out=[]
    for a in t.split("\n"):
        z=""
        for w in a.split(" "):
            n=(z+" "+w).strip()
            if d.textlength(n,font=fo)<=mw or not z: z=n
            else: out.append(z); z=w
        out.append(z)
    return out
def verlauf(im,unten,staerke):
    g=Image.new("L",(1,H),0)
    for y in range(H):
        k=(y-unten)/(H-unten) if unten>0 else (-unten-y)/(-unten)
        g.putpixel((0,y),int(255*staerke*max(0,min(1,k*1.7))))
    return Image.composite(Image.new("RGB",(W,H),(18,18,18)),im,g.resize((W,H)))
def kasten(d,x,y,t,fo,bg,fg,px=22,h=None):
    a,b=fo.getmetrics(); hh=h or round(fo.size*1.36); w=d.textlength(t,font=fo)
    d.rounded_rectangle((x,y,x+w+2*px,y+hh),12,fill=bg); d.text((x+px,y+hh/2),t,font=fo,fill=fg,anchor="lm"); return x+w+2*px,y+hh
def titel(im,s):
    d=ImageDraw.Draw(im); g=s.get("gr",80); L=s["titel"].split("\n"); fo=f(g); hh=round(g*1.34)
    y=s.get("y",70); 
    for t in L: kasten(d,60,y,t,fo,(255,255,255),INK,px=24,h=hh); y+=hh-1
    if s.get("unter"): kasten(d,60,y+14,s["unter"],f(s.get("ugr",44)),R,(255,255,255),px=22)
    return im
def rezept(s):
    im=foto(s["foto"],fx=s.get("fx",.5),fy=s.get("fy",.5),z=s.get("z",1)); d0=ImageDraw.Draw(im)
    n=umbruch(d0,s["name"],f(62),W-130); z=umbruch(d0,s["text"],f(37,False),W-130)
    hoch=len(n)*76+22+66+18+len(z)*50; y=H-62-hoch
    im=verlauf(im,y-150,.80); d=ImageDraw.Draw(im)
    for t in n: d.text((64,y),t,font=f(62),fill="white"); y+=76
    y+=16; x,_=kasten(d,64,y,s["kcal"],f(40),R,(255,255,255),px=18,h=60)
    d.text((x+22,y+30),s["fakt"],font=f(40),fill="white",anchor="lm"); y+=60+22
    for t in z: d.text((64,y),t,font=f(37,False),fill=(238,238,238)); y+=50
    if s.get("nr"): 
        d.rounded_rectangle((60,60,60+92,60+92),14,fill="white"); d.text((106,107),str(s["nr"]),font=f(56 if len(str(s["nr"]))<2 else 46),fill=INK,anchor="mm")
    return im
def schritt(s):
    im=foto(s["foto"],fx=s.get("fx",.5),fy=s.get("fy",.5),z=s.get("z",1)); d0=ImageDraw.Draw(im); fo=f(s.get("gr",50))
    z=umbruch(d0,s["text"],fo,W-130); zh=round(fo.size*1.36); ks=umbruch(d0,s["klein"],f(37,False),W-130) if s.get("klein") else []
    k=s.get("kopf"); y=H-66-len(z)*zh-(80 if k else 0)-len(ks)*50-(14 if ks else 0)
    im=verlauf(im,y-150,.80); d=ImageDraw.Draw(im)
    if k: kasten(d,64,y,k,f(38),(255,255,255),INK,px=18,h=58); y+=80
    for t in z: d.text((64,y),t,font=fo,fill="white"); y+=zh
    y+=14
    for t in ks: d.text((64,y),t,font=f(37,False),fill=(236,236,236)); y+=50
    return im
def tabelle(s):
    im=Image.new("RGB",(W,H),PAP); y=0
    if s.get("foto"): h=s.get("fh",400); im.paste(foto(s["foto"],W,h,s.get("fx",.5),s.get("fy",.4),s.get("z",1)),(0,0)); y=h
    d=ImageDraw.Draw(im); y+=44
    for t in s["titel"].split("\n"): d.text((64,y),t,font=f(s.get("gr",62)),fill=INK); y+=round(s.get("gr",62)*1.22)
    if s.get("sub"):
        y+=4
        for t in umbruch(d,s["sub"],f(35,False),W-128): d.text((64,y),t,font=f(35,False),fill=(95,92,86)); y+=48
    y+=22; Z=s["zeilen"]; fuss=umbruch(d,s["fuss"],f(34,False),W-128) if s.get("fuss") else []
    platz=H-60-(len(fuss)*46+24 if fuss else 0)-y; zh=min(s.get("zh",128),platz/len(Z)); g=int(min(s.get("zg",43),zh*.5))
    for i,z in enumerate(Z):
        if i: d.line((64,y,W-64,y),fill=(214,209,200),width=2)
        d.text((64,y+zh/2),z[0],font=f(g),fill=INK,anchor="lm")
        if len(z)>1 and z[1]: d.text((W-64,y+zh/2),z[1],font=f(g),fill=R if s.get("rot",1) else INK,anchor="rm")
        if d.textlength(z[0],font=f(g))+(d.textlength(z[1],font=f(g)) if len(z)>1 else 0)>W-150: print("!! ENG",z)
        y+=zh
    y+=24
    for t in fuss: d.text((64,y),t,font=f(34,False),fill=(95,92,86)); y+=46
    if y>H-20: print("!! UEBERLAUF",s["titel"],y)
    return im
def liste(s):
    im=Image.new("RGB",(W,H),PAP); d=ImageDraw.Draw(im); y=62
    for t in s["titel"].split("\n"): d.text((64,y),t,font=f(s.get("gr",60)),fill=INK); y+=74
    if s.get("sub"): d.text((64,y+2),s["sub"],font=f(33,False),fill=(95,92,86)); y+=52
    y+=18; g=s.get("zg",34); zh=round(g*1.47)
    for kopf,Z in s["gruppen"]:
        d.text((64,y),kopf,font=f(g+2),fill=R); y+=zh+4
        for t in Z:
            d.rounded_rectangle((66,y+zh*.17,66+g*.86,y+zh*.17+g*.86),5,outline=(150,146,138),width=3)
            d.text((66+g*1.5,y+zh*.5-2),t,font=f(g,False),fill=INK,anchor="lm")
            if d.textlength(t,font=f(g,False))>W-190: print("!! ENG",t)
            y+=zh
        y+=16
    if s.get("fuss"):
        for t in umbruch(d,s["fuss"],f(32,False),W-128): d.text((64,y),t,font=f(32,False),fill=(95,92,86)); y+=44
    if y>H-24: print("!! UEBERLAUF",s["titel"],y)
    return im
def cover(s):
    im=foto(s["foto"],fx=s.get("fx",.5),fy=s.get("fy",.5),z=s.get("z",1))
    if s.get("ein"):  # kleines Foto oben rechts mit weissem Rand: [Repo-Pfad, x, y, Breite]
        p,x,y,w=s["ein"]; e=Image.open(io.BytesIO(hol(p))).convert("RGB"); e=e.resize((w,round(w*e.height/e.width)),Image.LANCZOS); m=Image.new("L",e.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,e.width-1,e.height-1),18,fill=255)
        ImageDraw.Draw(im).rounded_rectangle((x-9,y-9,x+w+8,y+e.height+8),26,fill="white"); im.paste(e,(x,y),m)
    return titel(im,s)
def bild(s): return Image.open(io.BytesIO(hol(s["datei"]))).convert("RGB")
A=dict(bild=bild,cover=cover,rezept=rezept,schritt=schritt,tabelle=tabelle,liste=liste)
P=json.loads(hol(os.environ["PLAN"])); nur=os.environ.get("NUR"); nur=nur.split(",") if nur else None
ops=[]; UE=[]
from huggingface_hub import CommitOperationAdd as Op
def add(im,p,q=93):
    b=io.BytesIO(); im.save(b,"JPEG",quality=q,subsampling=0); ops.append(Op(p,b.getvalue()))
for k in P:
    if nur and str(k["nr"]) not in nur: continue
    B=[]
    for i,s in enumerate(k["slides"],1):
        im=A[s["art"]](s); B.append(im); add(im,f"{ZIEL}/{k['nr']:02d}-{k['key']}-{i}.jpg")
    # Uebersicht: 4 Spalten
    sp=k.get("sp",5 if len(B)>8 else 4 if len(B)>6 else 3); zz=(len(B)+sp-1)//sp; tw=600; th=750; rand=24; kopf=110; lab=64
    U=Image.new("RGB",(sp*tw+(sp+1)*rand,kopf+zz*(th+rand+lab)+rand),(255,255,255)); d=ImageDraw.Draw(U)
    d.text((rand,24),f"Karussell {k['nr']}: {k['name']}",font=f(50),fill=INK)
    for i,b in enumerate(B):
        x=rand+(i%sp)*(tw+rand); y=kopf+lab+(i//sp)*(th+rand+lab); U.paste(b.resize((tw,th),Image.LANCZOS),(x,y))
        d.text((x,y-34),f"Bild {k['nr']}.{i+1}",font=f(34),fill=(120,116,108),anchor="lm")
    UE.append(U)
    add(U,f"{ZIEL}/Karussell-{k['nr']:02d}-Uebersicht.jpg",90); print("OK",k["nr"],len(B),flush=True)
if not nur:
    bb=io.BytesIO(); UE[0].save(bb,"PDF",save_all=True,append_images=UE[1:],resolution=150,quality=88); ops.append(Op(f"{ZIEL}/Alle-10-Karussells.pdf",bb.getvalue()))
api.create_commit(REPO,ops,commit_message="Karussells",repo_type="dataset"); print("FERTIG",len(ops))
