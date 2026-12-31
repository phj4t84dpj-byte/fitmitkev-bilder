# -*- coding: utf-8 -*-
"""Facebook-Rezeptboard 1080x1350 (Ausgabe 2160x2700) im Original-Look (Quarkbällchen-Referenz):
   Original-Kacheln (aus den gesicherten Boards ausgeschnitten, tilex/tiles_orig), Anton/Kaushan/Poppins,
   weißer Titel mit blauer Kontur + dunklem Schlagschatten, warmer Hero mit Beige-Verlauf."""
import os, sys, html, json, re
from PIL import Image
from playwright.sync_api import sync_playwright
import g156_data as G
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
D=os.path.dirname(os.path.abspath(__file__))
S=os.path.dirname(D)
F=f"{S}/fonts/gf/ofl"
TL=f"{S}/tilex/tiles_orig"
MAP=json.load(open(f"{TL}/_map_g87.json"))
os.makedirs(f"{D}/out",exist_ok=True)
NAVY="#12213f"; BLUE="#163b7d"; DARK="#0d1d42"; RED="#c1202b"; BADGE="#c61f27"
HERO_SHIFT={}   # bleibt leer: Verschieben/Skalieren/Spiegeln passiert jetzt in prep.py direkt am Bild (keine Naht, Maske stimmt)
# Kachel-Reihenfolge nur fürs Board (Rezepttext bleibt in Zubereitungs-Reihenfolge): kurze Beschriftungen in die Pfeil-Zeile
ORDER=dict(G.ORDER)   # Key -> Reihenfolge der Kacheln fürs Board (kurzes Etikett in die Pfeil-Zeile; lange Etiketten nicht auf Höhe des Titels, Prüfung „TITEL ZU NAH“)
PLURAL=G.PLURAL
XMP='''<?xpacket begin="﻿" id="W5M0MpCehiHzreSzNTczkc9d"?><x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"><rdf:Description rdf:about="" xmlns:Iptc4xmpExt="http://iptc.org/std/Iptc4xmpExt/2008-02-29/" xmlns:photoshop="http://ns.adobe.com/photoshop/1.0/" xmlns:dc="http://purl.org/dc/elements/1.1/" photoshop:Credit="Fitmitkev"><Iptc4xmpExt:DigitalSourceType>http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia</Iptc4xmpExt:DigitalSourceType><dc:creator><rdf:Seq><rdf:li>Fitmitkev</rdf:li></rdf:Seq></dc:creator><dc:description><rdf:Alt><rdf:li xml:lang="x-default">Rezeptgrafik, Foto KI-generiert</rdf:li></rdf:Alt></dc:description></rdf:Description></rdf:RDF></x:xmpmeta><?xpacket end="w"?>'''

def tile_img(tile, scale):
    p=f"{TL}/{MAP.get(tile,tile)}.png"
    if not os.path.exists(p): raise SystemExit(f"Kachel fehlt: {tile}")
    w,h=Image.open(p).size
    return p, round(w/2*scale), round(h/2*scale)

def board_html(r,hero,herocut):
    k,p,c,f=G.macros4(r)
    n=len(r['zutaten']); scale=1.0 if n<=6 else (1.2 if n==7 else 1.1)      # wenige Kacheln: kleiner, sonst berührt das Schälchen die Mengenangabe
    od=list(ORDER.get(r['key'],range(n))); assert sorted(od)==list(range(n)),r['key']
    zs=[r['zutaten'][i] for i in od]
    colh=704 if n>=8 else 690
    # Kacheln so skalieren, dass alle Reihen in die Spalte passen (Zeilenhöhe = max(Kachel, Textblock 58 px))
    hs=[Image.open(f"{TL}/{MAP.get(z['tile'],z['tile'])}.png").size[1]/2 for z in zs]
    def total(sc): return sum(max(h*sc,58)+4 for h in hs)
    while total(scale)>colh-6 and scale>0.7: scale-=0.02
    rows=""
    for z in zs:
        src,w,h=tile_img(z['tile'],scale)
        rows+=(f'<div class="row"><div class="tb"><img src="{src}" style="width:{w}px;height:{h}px"></div>'
               f'<div class="tx"><div class="amt">{html.escape(z["menge"])}</div><div class="nm">{html.escape(z["name"])}</div></div></div>')
    t1=html.escape(r['titel'][0]); t2=html.escape(r['titel'][1]) if len(r['titel'])>1 else ''
    L=max(len(x) for x in r['titel'])
    tsize=130 if L<=9 else (122 if L<=11 else (112 if L<=13 else (100 if L<=15 else 90)))
    lh=1.08 if any(ch in (r['titel'][1] if len(r['titel'])>1 else '') for ch in 'ÄÖÜ') else 1.0
    if any(ch in (r['titel'][1] if len(r['titel'])>1 else '') for ch in 'ÊÉÈÁ'): lh=1.14   # Akzente brauchen mehr Platz als Umlaut-Punkte
    verb='haben' if r['key'] in PLURAL else 'hat'
    hmb=8 if len(r['hook'])<=20 else 8+2*(len(r['hook'])-20)   # sehr langer schräger Schriftzug: linkes Ende hängt tiefer, deshalb etwas mehr Abstand zum Titel
    tmt=24 if (any(ch in r['titel'][0] for ch in 'ÄÖÜ') and len(r['hook'])>=18) else 6   # langer, schräger Schriftzug über einer Titelzeile mit Umlaut: mehr Abstand, sonst sitzen die Umlaut-Punkte im Schriftzug
    title_layers=''.join(f'<div class="{cls}">{t1}<br>{t2}</div>' for cls in ('t-sh','t-ol','t-fi'))
    hook=html.escape(r['hook'])
    steps=''.join(f'<div class="st"><div class="no">{i}</div><div class="tx2">{html.escape(re.sub(r"(\d+) (?=cm|Std\.|Min\.|°C|g\b|mm)", "\\1\u00a0", t))}</div></div>' for i,t in enumerate(r['kurz'],1))
    vs=f"<s>{r['vs']} kcal</s> " if r['vs'] else ''   # Buch-Rezept ohne Vergleichswert: nichts durchstreichen
    hs=HERO_SHIFT.get(r['key'],(0,0)); dx,dy=hs[0],hs[1]; sc=hs[2] if len(hs)>2 else 1.0
    shift=(f'left:{dx}px;top:{dy}px;' if (dx or dy) else '')+(f'transform:scale({sc});transform-origin:right bottom;' if sc!=1.0 else '')
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:A;src:url('{F}/anton/Anton-Regular.ttf')}}
@font-face{{font-family:K;src:url('{F}/kaushanscript/KaushanScript-Regular.ttf')}}
@font-face{{font-family:P;src:url('{F}/poppins/Poppins-Bold.ttf');font-weight:700}}
@font-face{{font-family:P;src:url('{F}/poppins/Poppins-SemiBold.ttf');font-weight:600}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:P;background:#b69d82}}
.hero{{position:absolute;left:0;top:0;width:1080px;height:1350px;object-fit:cover}}
.fadeT{{position:absolute;left:0;top:0;width:1080px;height:820px;background:linear-gradient(to bottom,rgba(181,157,132,.82) 0%,rgba(181,157,132,.62) 38%,rgba(181,157,132,.25) 70%,rgba(181,157,132,0) 100%)}}
.fadeL{{position:absolute;left:0;top:0;width:520px;height:1100px;background:linear-gradient(to right,rgba(181,157,132,.85) 0%,rgba(181,157,132,.7) 55%,rgba(181,157,132,0) 100%);-webkit-mask-image:linear-gradient(to bottom,#000 0,#000 72%,transparent 100%)}}
.fadeB{{position:absolute;left:0;top:850px;width:420px;height:500px;background:linear-gradient(to right,rgba(181,157,132,.55) 0%,rgba(181,157,132,0) 100%);-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 45%)}}
.col{{position:absolute;left:40px;top:38px;width:380px;height:{colh}px;display:flex;flex-direction:column;justify-content:space-evenly}}
.row{{display:flex;align-items:center;gap:14px}}
.tb{{width:100px;flex:none;display:flex;justify-content:center;align-items:center}}
.tx{{flex:1;min-width:0}}
.amt{{font-size:29px;font-weight:700;color:{NAVY};line-height:1.0}}
.nm{{font-size:21px;font-weight:600;color:{NAVY};line-height:1.12;margin-top:3px}}
.title{{position:absolute;left:400px;top:22px;width:650px;text-align:center}}
.hookw{{display:inline-block;position:relative;transform:rotate(-4deg);margin-bottom:{hmb}px}}
.hook{{font-family:K;font-size:60px;color:#fff;line-height:1.15;position:relative;z-index:2;white-space:nowrap}}
.hookb{{position:absolute;left:0;top:0;font-family:K;font-size:60px;line-height:1.15;color:{NAVY};-webkit-text-stroke:9px {NAVY};text-shadow:3px 4px 0 {NAVY};z-index:1;white-space:nowrap}}
.tw{{position:relative;display:block;margin-top:{tmt}px}}
.tw div{{font-family:A;font-size:{tsize}px;line-height:{lh};letter-spacing:1px;white-space:nowrap;width:100%}}
.t-fi{{position:relative;color:#fff;z-index:3}}
.t-ol{{position:absolute;left:0;top:0;color:{BLUE};-webkit-text-stroke:11px {BLUE};z-index:2}}
.t-sh{{position:absolute;left:6px;top:7px;color:{DARK};-webkit-text-stroke:11px {DARK};z-index:1}}
.sub{{font-size:34px;font-weight:700;color:{NAVY};margin-top:14px;line-height:1.1;text-shadow:0 0 8px rgba(255,255,255,.95),0 0 18px rgba(255,255,255,.8),0 0 30px rgba(255,255,255,.5)}}
.kc{{font-size:37px;font-weight:700;color:{RED};margin-top:2px;line-height:1.15;text-shadow:0 0 8px rgba(255,255,255,.95),0 0 18px rgba(255,255,255,.8),0 0 30px rgba(255,255,255,.5)}}
.kc s{{color:{RED};opacity:.72;margin-right:8px;font-size:31px}}
.kc .amp{{color:{NAVY}}}
.arrow{{position:absolute;left:296px;top:588px}}
.badge{{position:absolute;left:100px;top:890px;background:{BADGE};color:#fff;font-family:A;font-size:50px;padding:2px 28px 4px;border-radius:14px;letter-spacing:1px;line-height:1.1}}
.photo{{position:absolute;left:43px;top:968px;width:280px;height:288px;border-radius:20px;border:6px solid #fff;object-fit:cover;box-shadow:0 6px 16px rgba(0,0,0,.18)}}
.ig{{position:absolute;left:3px;width:360px;top:1262px;display:flex;justify-content:center;align-items:center;gap:12px;font-family:P;font-weight:700;font-size:38px;color:{NAVY};line-height:1;text-shadow:0 0 8px rgba(255,255,255,.95),0 0 18px rgba(255,255,255,.8)}}
.ig img{{width:44px;height:44px;filter:drop-shadow(0 2px 4px rgba(0,0,0,.25))}}
.rib{{position:absolute;left:452px;top:470px;width:608px;background:rgba(255,249,240,.90);border-radius:24px;padding:62px 22px 18px 20px;box-shadow:0 8px 24px rgba(40,25,10,.22);border:3px solid rgba(255,255,255,.95)}}
.ribh{{position:absolute;left:22px;top:6px;transform:rotate(-3deg)}}
.ribh div{{font-family:K;font-size:42px;line-height:1.1;white-space:nowrap}}
.ribh .f{{position:absolute;left:0;top:0;color:#fff;z-index:2}}
.ribh .b{{position:absolute;left:0;top:0;color:{NAVY};-webkit-text-stroke:8px {NAVY};text-shadow:3px 4px 0 {NAVY};z-index:1}}
.ribh .v{{visibility:hidden}}
.st{{display:flex;gap:12px;align-items:flex-start;margin-top:9px}}
.st:first-of-type{{margin-top:0}}
.no{{flex:none;width:36px;height:36px;border-radius:50%;background:{RED};color:#fff;font-family:A;font-size:24px;line-height:36px;text-align:center;margin-top:1px}}
.tx2{{font-size:21px;font-weight:600;color:{NAVY};line-height:1.24}}
</style></head><body>
<img class="hero" src="{hero}" style="{shift}"><div class="fadeT"></div><div class="fadeL"></div><div class="fadeB"></div><img class="hero" src="{herocut}" style="{shift}">
<div class="col">{rows}</div>
<div class="title"><div class="hookw"><div class="hookb">{hook}</div><div class="hook">{hook}</div></div>
<div class="tw">{title_layers}</div>
<div class="sub">{verb} {html.escape(r['portion'])} nur</div>
<div class="kc">{vs}{k} kcal <span class="amp">&amp;</span> {p} g Protein</div></div>
<svg class="arrow" width="140" height="100" viewBox="0 0 140 100"><path d="M6 14 C 50 2, 100 20, 118 78" stroke="{NAVY}" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M96 70 L120 84 L124 56" stroke="{NAVY}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="badge">-50 kg</div>
<img class="photo" src="{D}/assets/vorher_nachher.jpg">
<div class="ig"><img src="{D}/assets/ig_icon.png"><span>Fitmitkev</span></div>  <!-- Kev 14.12. 13:23/13:24: Instagram-Logo + „Fitmitkev“ in gut lesbarer Schrift -->
<div class="rib"><div class="ribh"><div class="b">So geht's:</div><div class="f">So geht's:</div><div class="v">So geht's:</div></div>{steps}</div>
</body></html>"""

BOX={}
ZONEN='''()=>{const R=e=>{const r=document.createRange();r.selectNodeContents(e);return [...r.getClientRects()]};const Z=[];
  document.querySelectorAll('.row').forEach(e=>{const L=[e.querySelector('.tb img').getBoundingClientRect(),...R(e.querySelector('.amt')),...R(e.querySelector('.nm'))];
    Z.push([0,Math.min(...L.map(b=>b.top))-8,Math.max(...L.map(b=>b.right))+14,Math.max(...L.map(b=>b.bottom))+8]);});
  const T=[];document.querySelectorAll('.t-fi,.hook,.sub,.kc').forEach(e=>T.push(...R(e)));
  Z.push([Math.min(...T.map(b=>b.left))-14,0,1080,Math.max(...T.map(b=>b.bottom))+14]);return Z;}'''
OHNE=os.environ.get('OHNE_BOX')=='1'   # Box-Test: gleiches Board ohne „So geht's“-Box, Datei G103-<Key>-ohneBox.jpg
def render(keys):
    by=dict(G.ALLE)
    with sync_playwright() as pw:
        b=pw.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
        for key in keys:
            r=by[key]; hero=f"{D}/hero/{key}.jpg"
            if not os.path.exists(hero): print("kein Hero:",key); continue
            from foodcut import food_cut
            FIT='''()=>{const ds=[...document.querySelectorAll('.tw div')];let fs=parseFloat(getComputedStyle(ds[0]).fontSize);
              const w=()=>{const r=document.createRange();r.selectNodeContents(ds[2]);return r.getBoundingClientRect().width;};
              while(w()>640&&fs>60){fs-=2;ds.forEach(d=>d.style.fontSize=fs+'px');}
              const hk=[document.querySelector('.hook'),document.querySelector('.hookb')];let hs=parseFloat(getComputedStyle(hk[0]).fontSize);
              while(hk[0].offsetWidth>600&&hs>34){hs-=2;hk.forEach(d=>d.style.fontSize=hs+'px');}
              const kc=document.querySelector('.kc');let ks=parseFloat(getComputedStyle(kc).fontSize);
              while(kc.scrollWidth>650&&ks>26){ks-=1;kc.style.fontSize=ks+'px';}}'''
            schnitt=food_cut(key)
            for lauf in (0,1):
                h=board_html(r,hero,schnitt); open(f"{D}/out/{key}.html","w").write(h)
                pg.goto('file://'+f"{D}/out/{key}.html"); pg.wait_for_timeout(350); pg.evaluate(FIT); pg.wait_for_timeout(200)
                if lauf==0: schnitt=food_cut(key,pg.evaluate(ZONEN))      # Gericht nur dort hinter den Schleier legen, wo wirklich Beschriftung steht
            bb=pg.evaluate('''()=>{const kc=document.querySelector('.kc').getBoundingClientRect();const b=document.querySelector('.rib');b.style.top=(Math.round(kc.bottom)+16)+'px';const r=b.getBoundingClientRect();return [Math.round(r.top),Math.round(r.bottom)];}''')
            BOX[key]=bb
            hits=pg.evaluate('''()=>{const A=document.querySelector('.arrow').getBoundingClientRect();const P=[[6,14],[50,2],[100,20],[118,78]];const pts=[];
              for(let i=0;i<=40;i++){const t=i/40,u=1-t;pts.push([A.left+u*u*u*P[0][0]+3*u*u*t*P[1][0]+3*u*t*t*P[2][0]+t*t*t*P[3][0],A.top+u*u*u*P[0][1]+3*u*u*t*P[1][1]+3*u*t*t*P[2][1]+t*t*t*P[3][1]]);}
              [[96,70],[120,84],[124,56]].forEach(p=>pts.push([A.left+p[0],A.top+p[1]]));const hits=[];
              document.querySelectorAll('.amt,.nm').forEach(e=>{const r=document.createRange();r.selectNodeContents(e);
                for(const b of r.getClientRects()){if(pts.some(p=>p[0]>b.left-10&&p[0]<b.right+10&&p[1]>b.top-3&&p[1]<b.bottom+3)){hits.push(e.textContent);break;}}});
              const col=document.querySelector('.col').getBoundingClientRect();let ov=0;document.querySelectorAll('.row').forEach(e=>{const b=e.getBoundingClientRect();if(b.bottom>col.bottom+2||b.top<col.top-2)ov++;});
              if(ov)hits.push('SPALTE LÄUFT ÜBER');
              const T=[];document.querySelectorAll('.t-fi,.hook,.sub,.kc').forEach(e=>{const r=document.createRange();r.selectNodeContents(e);for(const b of r.getClientRects())T.push(b);});
              document.querySelectorAll('.nm,.amt').forEach(e=>{const r=document.createRange();r.selectNodeContents(e);let d=999;
                for(const b of r.getClientRects())for(const t of T){if(b.bottom>t.top-4&&b.top<t.bottom+4)d=Math.min(d,t.left-b.right);}
                if(d<16)hits.push('TITEL ZU NAH ('+Math.round(d)+' px): '+e.textContent);});
              return hits;}''')
            if hits: print('  !! Pfeil/Spalte kollidiert mit:',hits)
            if OHNE: pg.evaluate("()=>{document.querySelector('.rib').style.display='none'}")
            nm=f"{G.SERIE}-{key}"+('-ohneBox' if OHNE else '')
            pg.screenshot(path=f"{D}/out/{nm}.png")
            Image.open(f"{D}/out/{nm}.png").convert("RGB").save(f"{D}/out/{nm}.jpg",quality=92,xmp=XMP.encode())
            os.remove(f"{D}/out/{nm}.png"); print("ok",nm)
        b.close()
    json.dump(BOX,open(f"{D}/out/_box.json","w"))
    print('Box oben/unten:',BOX)
if __name__=='__main__':
    render(sys.argv[1:] or [r['key'] for r in G.R])
