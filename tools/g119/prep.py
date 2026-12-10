# -*- coding: utf-8 -*-
"""Hero vorbereiten: gewähltes Rohbild (raw/) spiegeln / skalieren / verschieben, damit das Gericht frei neben
Kachelspalte, Titel, Badge und Vorher-Nachher-Foto liegt. Ränder werden aus der Bildkante fortgesetzt und weichgezeichnet
(keine sichtbare Naht wie beim reinen CSS-Verschieben). Angaben in Board-Pixeln (1080x1350); s skaliert um die Ecke rechts unten.
Danach wird der Freisteller neu berechnet (Text-Maske liegt dann in den richtigen Koordinaten)."""
import cv2, numpy as np, json, os, sys
D=os.path.dirname(os.path.abspath(__file__))
import g119_data as _G; KEYS=list(_G.ALLE)
T={}   # je Motiv nur bei Bedarf: T['Key']=dict(s=…, dx=…, dy=…, decken=True …); sonst Regel „gross“
# je Motiv nach dem ersten Kontaktbogen: T['Key'].update(s=…, dx=…, dy=…, mirror=True)
# Regel (Kev 9.12., 09:34 „ok 2 finde ich auch gut“): Essen 1,45-fach (s=1.08 statt 0.74), Mitte des Gerichts auf Board (690, 975),
# Foto deckt immer das ganze Board (decken). Mitte automatisch aus der Kanten-Dichte des Rohbilds (wie enger.py) oder von Hand in MITTE.
GS=float(os.environ.get('GS','1.08')); ZIEL=(690,975); MITTE={}
# G119 nach Kontaktbogen: kleiner, wo Teller/Form angeschnitten oder Essen hinter den Kacheln lag (Regel erlaubt bis s 1.00)
SK={'ZimtschneckenOats':0.9,'Champignons':0.90,'CranberrySchnitten':0.84,'RaffaelloBowl':0.9,'GyrosAuflauf':0.92,'Engelsaugen':0.98,'CrossiesBuch':1.02}
ZK={'ZimtschneckenOats':(800,1000),'Champignons':(690,1000),'CranberrySchnitten':(860,1040),'GyrosAuflauf':(700,1000),'Engelsaugen':(730,1000),'RaffaelloBowl':(730,1010)}
def mitte(sel):
    im=cv2.imread(f'{D}/raw/{sel}.jpg'); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)
    mag=cv2.GaussianBlur(cv2.magnitude(cv2.Sobel(g,cv2.CV_32F,1,0,ksize=3),cv2.Sobel(g,cv2.CV_32F,0,1,ksize=3)),(0,0),9)
    h,w=g.shape; mag[:int(h*0.33)]=0                      # oberes Drittel = Wand/Lichter
    v=mag>np.percentile(mag[int(h*0.33):],70); ys,xs=np.nonzero(v)
    return float(np.median(xs)), float(np.median(ys))
_f=1024/1080
def gross(key,sel):
    cx,cy=MITTE.get(key) or mitte(sel)
    g=SK.get(key,GS); z=ZK.get(key,ZIEL)
    return dict(s=g,glatt=True,decken=True,dx=round(z[0]-(1024*(1-g)+g*cx)/_f),dy=round(z[1]-(1280*(1-g)+g*cy)/_f))
def prep(key):
    sel=json.load(open(f'{D}/hero/_auswahl.json'))[key]
    t=T.get(key) or gross(key,sel); im=cv2.imread(f'{D}/raw/{sel}.jpg')
    if t.get('mirror'): im=np.ascontiguousarray(im[:,::-1])
    if t.get('ct'):                      # n: die obersten n Zeilen des Rohbilds durch Zeile n ersetzen (dunkler Gegenstand am oberen Bildrand, der sonst als Streifen hinter den Titel verlängert würde)
        im=im.copy(); im[:t['ct']]=im[t['ct']:t['ct']+1]
    if t.get('cl'):                      # (n, y0, y1) in Rohbild-Pixeln: Gegenstand/Licht am linken Bildrand entfernen (Spalte n nach links fortsetzen)
        n,y0,y1=t['cl']; im=im.copy(); im[y0:y1,:n]=im[y0:y1,n:n+1]
    if t.get('cr'):                      # (n, y0, y1) in Rohbild-Pixeln: dunkle Wandecke am rechten Bildrand entfernen (Spalte w-n-1 nach rechts fortsetzen)
        n,y0,y1=t['cr']; im=im.copy(); im[y0:y1,-n:]=im[y0:y1,-n-1:-n]
    if t.get('vf'):                      # (x0, x1, y0, y1) in Rohbild-Pixeln (nach dem Spiegeln): Gegenstand übermalen – jede Spalte läuft gerade von Zeile y0 nach Zeile y1 (für Reste am Bildrand, die `cl` nicht greift, weil daneben schon das Gericht liegt)
        x0_,x1_,y0_,y1_=t['vf']; im=im.copy().astype(np.float32); w_=np.linspace(0,1,y1_-y0_)[:,None,None]
        im[y0_:y1_,x0_:x1_]=im[y0_:y0_+1,x0_:x1_]*(1-w_)+im[y1_:y1_+1,x0_:x1_]*w_
        im[y0_:y1_,x0_:x1_]=cv2.GaussianBlur(im[y0_:y1_,x0_:x1_],(0,0),5); im=im.astype(np.uint8)
    if t.get('holz'):                    # (Polygon, x_achse, y_achse) in Rohbild-Pixeln (nach dem Spiegeln): Serviette/Tuch am unteren Bildrand durch Tischholz ersetzen –
        poly,xa,ya=t['holz']; hh,ww=im.shape[:2]; src=im.copy()   # unterhalb y_achse wird das Holz rechts von x_achse nach links gespiegelt, darüber die gefüllten Zeilen nach oben (Maserung läuft senkrecht weiter)
        sx=np.clip(2*xa-1-np.arange(xa),0,ww-1); src[ya:,:xa]=im[ya:,sx]
        n=hh-ya; k=(ya-1-np.arange(ya))%(2*n); sy=ya+np.where(k<n,k,2*n-1-k); src[:ya,:xa]=src[sy][:,:xa]
        m=np.zeros((hh,ww),np.float32); cv2.fillPoly(m,[np.array(poly,np.int32)],1.0); m=cv2.GaussianBlur(m,(0,0),3)[:,:,None]
        im=(im*(1-m)+src*m).astype(np.uint8)
    if t.get('keil'):                    # (x_von, [(y, x_kante), …]): Rest zwischen übermalter Fläche und Rand des Gerichts zeilenweise mit der Farbe links daneben füllen (Kante des Gerichts als Stützpunkte)
        xf,kn=t['keil']; im=im.copy(); ys=[k[0] for k in kn]; xs=[k[1] for k in kn]
        for y in range(ys[0],ys[-1]+1):
            xe=int(np.interp(y,ys,xs))-2
            if xe>xf: im[y,xf:xe]=im[y,xf-1]
    h,w=im.shape[:2]; f=w/1080; s=t.get('s',1.0)
    rw,rh=round(w*s),round(h*s)
    rs=im if s==1.0 else cv2.resize(im,(rw,rh),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_LANCZOS4)
    x0=w-rw+round(t.get('dx',0)*f); y0=h-rh+round(t.get('dy',0)*f)
    if t.get('decken'):                  # Foto muss das ganze Board decken (sonst verschwommene Ränder): Verschiebung begrenzen
        x0=min(0,max(w-rw,x0)); y0=min(0,max(h-rh,y0))
    xi=np.arange(w)-x0; yi=np.arange(h)-y0
    if t.get('pad','rep')=='ref':        # seitlich spiegeln statt die Randspalte zu wiederholen: Lichter bleiben rund, Formen/Tischkanten laufen weiter (keine Streifen)
        xr=np.where(xi<0,-xi-1,xi); xr=np.where(xr>=rw,2*rw-xr-1,xr); xr=np.clip(xr,0,rw-1)
    else: xr=np.clip(xi,0,rw-1)          # pad='rep': Randspalte wiederholen (besser, wenn ein runder Teller am Rand angeschnitten ist)
    out=rs[np.clip(yi,0,rh-1)][:,xr]
    # Links/rechts wird die Kantenspalte unverändert fortgesetzt (Tischkante/Horizont laufen gerade weiter);
    # nur der oben/unten angesetzte Streifen wird weichgezeichnet (sonst senkrechte Lichterstreifen).
    valid=np.repeat(((yi>=0)&(yi<rh)).astype(np.float32)[:,None],w,axis=1)
    a=np.ones((h,w),np.float32)
    if valid.min()<1: a=np.clip((cv2.GaussianBlur(valid,(0,0),8)-0.5)*2,0,1)   # oben/unten: weicher Übergang erst außerhalb des echten Bildes
    if t.get('soft',True):               # seitlich: direkt an der Bildkante noch scharf (kein Sprung), nach außen über 150 px zunehmend weich (Streifen verlaufen)
        d=np.maximum(np.maximum(-xi,xi-(rw-1)),0).astype(np.float32)[None,:]
        a=np.minimum(a,np.clip(1-d/(150*f),0,1))
    if a.min()<1:
        bl=cv2.GaussianBlur(out,(0,0),28)
        out=(out*a[:,:,None]+bl*(1-a[:,:,None])).astype(np.uint8)
    if t.get('glatt') and y0>0:          # oben angesetzter Rand ohne Lichter-Streifen: die erste echte Zeile wird von hellen Punkten befreit (Öffnung über 220 px) und stark geglättet,
        row=out[y0:y0+1].copy(); k=int(220*f)|1                       # damit füllt sich der Rand; die obersten 70 px des echten Bildes blenden weich hinein (angeschnittene Lichter laufen aus)
        row=cv2.GaussianBlur(cv2.morphologyEx(row,cv2.MORPH_OPEN,np.ones((1,k),np.uint8)),(0,0),sigmaX=60*f,sigmaY=0.1)
        ramp=np.clip((np.arange(h)-y0)/(70*f),0,1)[:,None,None]
        out=(out*ramp+np.repeat(row,h,axis=0)*(1-ramp)).astype(np.uint8)
    cv2.imwrite(f'{D}/hero/{key}.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,95])
    mp=f'{D}/hero/_meta.json'; M=json.load(open(mp)) if os.path.exists(mp) else {}
    M[key]=dict(x0=round(x0/f,1),x1=round((x0+rw)/f,1),y0=round(y0/f,1),y1=round((y0+rh)/f,1))   # echte Bildfläche in Board-Pixeln (außerhalb = angesetzter Rand)
    json.dump(M,open(mp,'w'),indent=1)
    for p in (f'{D}/hero_cut/{key}.png',f'{D}/hero_cut_m/{key}.png'):
        if os.path.exists(p): os.remove(p)
    print('prep',key,sel,t)
if __name__=='__main__':
    for k in (sys.argv[1:] or list(json.load(open(f'{D}/hero/_auswahl.json')))): prep(k)
