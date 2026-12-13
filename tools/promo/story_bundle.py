# Verkaufs-Stories 3 Bücher (9:16, 1080 x 1920), Dez 2026: 1 Geschenk, 2 Gerichte, 3 Blick ins Buch, 4 Bundle-Preis.
# Jede Story hat ein freies Feld für den Link-Sticker (fitmitkev.de/rezeptbuecher).
import asyncio, os, sys
from playwright.async_api import async_playwright
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__)); V=os.path.abspath(os.path.join(D,'..','..','verkaufsseite'))
EX=sys.argv[1] if len(sys.argv)>1 else D  # Ordner mit seite-putenbraten.jpg (aus dem Buch-PDF)
OUT=os.path.join(V,'stories')
A='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'; K='/mnt/user-data/outputs/web/schriften/KaushanScript.woff'
PB='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'; PS=os.path.join(D,'..','fonts','Poppins-SemiBold.ttf')
NACHT='#1E2A4A'; BORD='#7A2236'; CREME='#fcf6ea'; GOLD='#D9A23A'; GELB='#F0C35E'; TXT='#292929'; GRUEN='#22483b'
XMP=b'''<?xpacket begin="\xef\xbb\xbf" id="W5M0MpCehiHzreSzNTczkc9d"?><x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"><rdf:Description rdf:about="" xmlns:Iptc4xmpExt="http://iptc.org/std/Iptc4xmpExt/2008-02-29/" xmlns:photoshop="http://ns.adobe.com/photoshop/1.0/" Iptc4xmpExt:DigitalSourceType="http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia" photoshop:Credit="Fitmitkev"/></rdf:RDF></x:xmpmeta><?xpacket end="w"?>'''
PFEIL=f'<svg width="50" height="60" viewBox="0 0 54 64" fill="none" stroke="{BORD}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"><path d="M27 6v48M8 36l19 20 19-20"/></svg>'
HAKEN=f'<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="{NACHT}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
GESCHENK=f'<svg width="84" height="84" viewBox="0 0 24 24" fill="none" stroke="{BORD}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13"/><path d="M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"/><path d="M7.5 8a2.5 2.5 0 0 1 0-5C10 3 12 8 12 8s2-5 4.5-5a2.5 2.5 0 0 1 0 5"/></svg>'
CSS=f'''
@font-face{{font-family:A;src:url("file://{A}")}}
@font-face{{font-family:K;src:url("file://{K}")}}
@font-face{{font-family:P;font-weight:600;src:url("file://{PS}")}}
@font-face{{font-family:P;font-weight:700;src:url("file://{PB}")}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:{CREME};font-family:P;font-weight:600;color:{TXT};position:relative;overflow:hidden}}
.head{{position:absolute;left:0;top:0;width:1080px;height:600px;background:{NACHT};border-bottom:10px solid {GOLD};text-align:center;padding-top:228px}}
.head:before,.head:after{{content:"✦";position:absolute;color:{GOLD};font-size:44px;opacity:.85}}
.head:before{{left:90px;top:300px}} .head:after{{right:96px;top:250px;font-size:32px}}
.hook{{font-family:K;font-size:70px;color:{GELB};transform:rotate(-2deg);line-height:1.1}}
.tit{{font-family:A;font-size:128px;color:#fff;line-height:1.02;margin-top:10px;letter-spacing:1px}}
.cov{{position:absolute;border-radius:8px;box-shadow:0 22px 40px rgba(20,25,45,.38)}}
.link{{position:absolute;left:0;width:1080px;display:flex;flex-direction:column;align-items:center;gap:6px}}
.link .z{{display:flex;align-items:center;gap:16px;font-size:38px;font-weight:700;color:{BORD}}}
.feld{{width:640px;height:118px;border:5px dashed {GOLD};border-radius:26px;background:rgba(255,255,255,.75)}}
.fuss{{position:absolute;left:0;top:1700px;width:1080px;height:220px;background:{BORD};text-align:center;padding-top:20px;font-family:A;font-size:44px;letter-spacing:2px;color:{GELB}}}
.fuss small{{display:block;font-family:P;font-weight:600;font-size:20px;letter-spacing:0;color:#e9cfd6;margin-top:4px}}
.banner{{position:absolute;left:80px;top:1196px;width:920px;background:#fff;border:6px solid {GOLD};border-radius:34px;display:flex;align-items:center;gap:26px;padding:24px 34px;box-shadow:0 10px 22px rgba(20,25,45,.16)}}
.banner b{{display:block;font-size:44px;font-weight:700;color:{NACHT};line-height:1.15}}
.banner span{{display:block;font-size:34px;color:{BORD};font-weight:700;margin-top:4px}}
.grid{{position:absolute;left:60px;top:640px;width:960px;display:grid;grid-template-columns:1fr 1fr;gap:18px}}
.f{{position:relative;height:250px;border-radius:22px;overflow:hidden;border:5px solid #fff;box-shadow:0 8px 18px rgba(20,25,45,.22)}}
.f img{{width:100%;height:100%;object-fit:cover;display:block}}
.f div{{position:absolute;left:0;right:0;bottom:0;padding:40px 0 8px;text-align:center;color:#fff;background:linear-gradient(to top,rgba(15,18,32,.9),rgba(15,18,32,0))}}
.f div b{{display:block;font-size:28px;font-weight:700;line-height:1.15}}
.f div em{{font-style:normal;font-family:A;font-size:36px;color:{GELB};letter-spacing:.5px}}
.f div s{{font-family:P;font-size:22px;color:#dcd6e4;margin-left:8px}}
.s{{position:absolute;border-radius:10px;box-shadow:0 20px 40px rgba(20,25,45,.36);border:4px solid #fff}}
.l{{left:40px;top:712px;width:380px;transform:rotate(-6deg)}} .r{{left:660px;top:712px;width:380px;transform:rotate(6deg)}}
.m{{left:315px;top:636px;width:450px;z-index:2;box-shadow:0 24px 48px rgba(20,25,45,.45)}}
.pk{{position:absolute;left:0;top:1302px;width:1080px;display:flex;flex-direction:column;align-items:center;gap:8px;z-index:3}}
.p{{display:flex;align-items:center;gap:14px;font-size:33px;font-weight:700}}
.p span{{flex:0 0 42px;height:42px;border-radius:50%;background:{GELB};display:flex;align-items:center;justify-content:center}}
.trio{{position:absolute;left:190px;top:628px;width:700px}}
.preis{{position:absolute;left:80px;top:1232px;width:920px;height:136px;background:{NACHT};border:6px solid {GOLD};border-radius:70px;display:flex;align-items:center;justify-content:center;gap:26px;box-shadow:0 10px 22px rgba(20,25,45,.3)}}
.preis i{{font-family:K;font-style:normal;font-size:52px;color:{GELB}}}
.preis b{{font-family:A;font-weight:400;font-size:96px;color:#fff;line-height:1;white-space:nowrap}}
.preis u{{text-decoration:none;font-size:28px;color:#fff;line-height:1.15;text-align:left}}
.unter{{position:absolute;left:0;top:1388px;width:1080px;text-align:center;font-size:33px;font-weight:700;color:{NACHT}}}
.unter em{{font-style:normal;color:{BORD}}}
'''
def seite(inhalt): return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{inhalt}<div class="fuss">FITMITKEV<small>Rezeptfotos mit KI erstellt · Kalorien berechnet</small></div></body></html>'
def linkfeld(top,text): return f'<div class="link" style="top:{top}px"><div class="z">{text}{PFEIL}</div><div class="feld"></div></div>'
def kopf(hook,tit): return f'<div class="head"><div class="hook">{hook}</div><div class="tit">{tit}</div></div>'
S1=seite(kopf('Noch kein Geschenk?','MEINE 3<br>REZEPTBÜCHER')+f'''
<img class="cov" style="left:84px;top:700px;width:300px;transform:rotate(-6deg)" src="file://{V}/cover-weihnachten.jpg">
<img class="cov" style="left:696px;top:700px;width:300px;transform:rotate(6deg)" src="file://{V}/cover-wohlfuehlkueche.jpg">
<img class="cov" style="left:345px;top:640px;width:390px;z-index:2" src="file://{V}/festtag-cover-gross.jpg">
<div class="banner">{GESCHENK}<div><b>Sofort als PDF per E-Mail</b><span>auch noch an Heiligabend</span></div></div>'''+linkfeld(1430,"Hier geht's zu den Büchern"))
FOOD=[('festtag-putenbraten','Putenbraten mit Klößen','530 kcal','1100'),('festtag-raclette','Raclette in leicht','485 kcal',None),
      ('skyr-kuchen','Skyr-Kuchen Spekulatius','125 kcal','380'),('quarkbaellchen','Quarkbällchen','65 kcal','150'),
      ('lasagne','Lasagne in leicht','340 kcal','750'),('festtag-creme-brulee','Crème brûlée','160 kcal','420')]
S2=seite(kopf('Na, Hunger?','109 REZEPTE,<br>ALLE IN LEICHT')+'<div class="grid">'+''.join(
    f'<div class="f"><img src="file://{V}/{k}.jpg"><div><b>{n}</b><em>{c}</em>'+(f'<s>statt {v}</s>' if v else '<s>pro Person</s>')+'</div></div>' for k,n,c,v in FOOD)+'</div>'
    +linkfeld(1452,'Alle Rezepte ansehen'))
PUNKTE=['Jedes Rezept auf einer eigenen Seite','Kalorien & Eiweiß pro Portion','Kein Rezept doppelt in den 3 Büchern']
S3=seite(kopf('Meine Rezeptbücher:','EIN BLICK<br>INS BUCH')+f'''
<img class="s l" src="file://{V}/seite-lasagne.jpg"><img class="s r" src="file://{V}/seite-skyr-kuchen.jpg"><img class="s m" src="file://{EX}/seite-putenbraten-16.jpg">
<div class="pk">'''+''.join(f'<div class="p"><span>{HAKEN}</span>{t}</div>' for t in PUNKTE)+'</div>'+linkfeld(1476,'Gratis Leseprobe ansehen'))
S4=seite(kopf('Zum Fest:','ALLE 3 BÜCHER<br>IM BUNDLE')+f'''
<img class="trio" src="file://{V}/festtag-trio-covers.png">
<div class="preis"><i>3er-Bundle</i><b>24,99 €</b><u>statt<br>29,97 €</u></div>
<div class="unter">Nur <em>23 Cent pro Rezept</em> · einzeln je 9,99 €</div>'''+linkfeld(1452,'Jetzt sichern'))
async def main():
    os.makedirs(OUT,exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=1)
        for name,h in (('Story-Bundle-1-Geschenk',S1),('Story-Bundle-2-Rezepte',S2),('Story-Bundle-3-Blick-ins-Buch',S3),('Story-Bundle-4-Preis',S4)):
            t=os.path.join(D,'_s.html'); open(t,'w').write(h); await pg.goto('file://'+t); await pg.wait_for_timeout(600)
            await pg.screenshot(path=t+'.png')
            Image.open(t+'.png').convert('RGB').save(f'{OUT}/{name}.jpg',quality=94,xmp=XMP); print(name)
        for f in (t,t+'.png'): os.remove(f)
        await b.close()
asyncio.run(main())
