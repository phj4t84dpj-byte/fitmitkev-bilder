# Prüft große Essen-Bilder: Essen (Freisteller hero_cut_m) darf Titel/Text nicht treffen und höchstens die unterste Zutaten-Kachel.
import sys, os, json, numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__))
def pruef(keys):
    out={}
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
        for k in keys:
            pg.goto('file://'+f'{D}/out/{k}.html'); pg.wait_for_timeout(300)
            box=pg.evaluate('''()=>{const r=e=>{const b=e.getBoundingClientRect();return [b.left,b.top,b.right,b.bottom]};
              return {title:[...document.querySelectorAll('.t-fi,.hook,.sub,.kc')].map(e=>{const g=document.createRange();g.selectNodeContents(e);const L=[...g.getClientRects()];return [Math.min(...L.map(b=>b.left)),Math.min(...L.map(b=>b.top)),Math.max(...L.map(b=>b.right)),Math.max(...L.map(b=>b.bottom))]}), rows:[...document.querySelector('.col').children].map(e=>{const L=[e.querySelector('.tb img').getBoundingClientRect()];e.querySelectorAll('.amt,.nm').forEach(t=>{const g=document.createRange();g.selectNodeContents(t);L.push(...g.getClientRects());});return [Math.min(...L.map(b=>b.left)),Math.min(...L.map(b=>b.top)),Math.max(...L.map(b=>b.right)),Math.max(...L.map(b=>b.bottom))]}),
                      badge:r(document.querySelector('.badge')), photo:r(document.querySelector('.photo'))}}''')
            mp=f'{D}/hero_cut_m/{k}_z.png'; mp=mp if os.path.exists(mp) else f'{D}/hero_cut_m/{k}.png'
            m=np.array(Image.open(mp).resize((1080,1350)))[:,:,3]>128
            def hit(bx,pad=6):
                x0,y0,x1,y1=[int(round(v)) for v in bx]; return int(m[max(0,y0-pad):y1+pad, max(0,x0-pad):x1+pad].sum())
            t=sum(hit(bx) for bx in box['title']); rows=[hit(bx,0) for bx in box['rows']]
            ys,xs=np.nonzero(m); fl=m.sum()
            out[k]=dict(text=t, kacheln=rows, nur_unterste=all(v==0 for v in rows[:-1]), flaeche=round(fl/(1080*1350)*100,1), oben=int(ys.min()) if fl else None,
                        text_unten=int(max(bx[3] for bx in box['title'])))
        b.close()
    return out
if __name__=='__main__':
    for k,v in pruef(sys.argv[1:]).items(): print(k, 'OK' if v['text']==0 and v['nur_unterste'] else '!! VERLETZT', v)
