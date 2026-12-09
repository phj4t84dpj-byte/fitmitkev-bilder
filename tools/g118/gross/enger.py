# -*- coding: utf-8 -*-
"""Engen GrabCut-Rahmen je Motiv bestimmen (Board-Pixel), damit der Freisteller nicht Wand/Tisch bis zum linken Bildrand mitnimmt
(sonst steht zwischen Kachelspalte und Gericht ein heller Kasten mit senkrechter Kante).
Weg: Kanten-Dichte (Sobel, geglättet, Otsu) – Gericht, Teller und Brett haben harte Kanten, Wand, Lichter und Tischplatte nicht.
Rahmen = Hülle der großen Kanten-Flächen + 3 % Rand, nur innerhalb der echten Bildfläche (hero/_meta.json).
Aufruf: python3 enger.py <Key> ...  -> schreibt rect.json (Key -> [x0,y0,x1,y1] in Board-Pixeln) und einen Prüfbogen."""
import cv2, numpy as np, sys, os, json
from PIL import Image, ImageDraw
D=os.path.dirname(os.path.abspath(__file__))
def rahmen(key, pad=0.03):
    im=cv2.imread(f'{D}/hero/{key}.jpg'); h,w=im.shape[:2]; sx,sy=w/1080,h/1350
    M=json.load(open(f'{D}/hero/_meta.json'))[key]
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)
    mag=cv2.magnitude(cv2.Sobel(g,cv2.CV_32F,1,0,ksize=3),cv2.Sobel(g,cv2.CV_32F,0,1,ksize=3))
    mag=cv2.GaussianBlur(mag,(0,0),7)
    real=np.zeros((h,w),bool); real[max(0,int(M['y0']*sy))+12:,max(0,int(M['x0']*sx))+12:]=True
    v=np.clip(mag/mag[real].max()*255,0,255).astype(np.uint8)
    t,_=cv2.threshold(v[real].reshape(-1,1),0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)
    m=((v>t*0.8)&real).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
    n,lb,st,_=cv2.connectedComponentsWithStats(m)
    keep=[i for i in range(1,n) if st[i,cv2.CC_STAT_AREA]>0.006*h*w]
    m=np.isin(lb,keep); ys,xs=np.where(m)
    x0,x1,y0,y1=xs.min()-pad*w,xs.max()+pad*w,ys.min()-pad*h,ys.max()+pad*h
    x0=max(M['x0']*sx,x0); y0=max(M['y0']*sy,y0); x1=min(w-1,x1); y1=min(h-1,y1)
    return [int(x0/sx),int(y0/sy),int(round(x1/sx)),int(round(y1/sy))]
if __name__=='__main__':
    keys=sys.argv[1:]; out={}
    W,H=270,338; cols=6; rows=(len(keys)+cols-1)//cols
    sh=Image.new('RGB',(cols*W,rows*H),'white')
    for i,k in enumerate(keys):
        r=rahmen(k); out[k]=r; print(k,r,flush=True)
        t=Image.open(f'{D}/hero/{k}.jpg').resize((W,H)); d=ImageDraw.Draw(t); f=W/1080
        d.rectangle((r[0]*f,r[1]*f,r[2]*f,r[3]*f),outline=(255,0,0),width=2); d.text((4,4),k,fill=(255,255,0))
        sh.paste(t,((i%cols)*W,(i//cols)*H))
    json.dump(out,open(f'{D}/rect.json','w'))
    sh.save('/tmp/claude-0/-home-claude/62a14d94-6bfc-5e5c-b2da-15988fbe030e/scratchpad/rect.jpg',quality=85)
