# Mehrwert-Board 30 (Mi 23.12.2026, 16:50): „Tausch-Tricks 5: Raclette“ – 4 Tausche fürs Raclette, ca. kcal je Menge.
# Fortsetzung von MW25, MW28 (Festessen) und MW29 (Nachtisch). Anlass: Kev hat am 4. Advent geschrieben, dass es bei ihnen an Heiligabend Raclette gibt.
# Werte aus dem Raclette-Guide im Buch „Festtagsküche in leicht“: Raclettekäse 30 g = 105, Käse light 15 g = 40, Speck 10 g = 35, Salami 15 g = 55, Putenbrust 50 g = 55,
#   Champignons 50 g = 10, Kartoffel 60 g = 40, Baguette 25 g = 65; klassisches Pfännchen ca. 200, leichtes ca. 100. Skyr 63 je 100 g (NUT).
#   Kräuterbutter: 700 je 100 g gerechnet (Butter 740) → 20 g = 140. Cocktailsoße 330 je 100 g (Knorr, wikifit.de) → 40 g = 130.
# Rechnung: 2 Scheiben Speck 70 + 3 Scheiben Salami 55 = 125 → 50 g Pute 55 + 50 g Champignons 10 = 65 · 2 Scheiben Baguette 130 + 20 g Kräuterbutter 140 = 270 → 2 kleine Kartoffeln 80
#   · Cocktailsoße 2 EL 130 → 2 EL Skyr (40 g) mit Kräutern 25. Beispiel: 8 Pfännchen klassisch 8 × 200 = 1.600, leicht 8 × 100 = 800 → rund 800 kcal weniger.
# Reines Text-Board ohne Fotos. Aufruf: python3 mw30_board.py <ausgabe.jpg>
import os, sys, random
from PIL import Image
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); S=os.path.dirname(D)
F=f"{S}/fonts"; VN=f"{S}/render/vorher_nachher.jpg"
NAVY="#12213f"; BLUE="#163b7d"; DARK="#0d1d42"; RED="#c1202b"; GREEN="#2e7d32"; BADGE="#c61f27"
random.seed(30)
bok=''.join(f'<div class="b" style="left:{random.randint(-40,1060)}px;top:{random.randint(-40,1300)}px;width:{(s:=random.randint(30,110))}px;height:{s}px;opacity:{random.uniform(.15,.45):.2f};filter:blur({random.randint(2,9)}px)"></div>' for _ in range(26))
PAARE=[(('1 Scheibe Raclettekäse','30 g'),'ca. 105',('½ Scheibe Käse light','15 g, reicht zum Überbacken'),'ca. 40'),
       (('Speck und Salami','2 + 3 Scheiben'),'ca. 125',('50 g Pute + Champignons','oben auf der Platte gegrillt'),'ca. 65'),
       (('2 Scheiben Baguette','mit 20 g Kräuterbutter'),'ca. 270',('2 kleine Kartoffeln','mit Schale'),'ca. 80'),
       (('2 EL Cocktailsoße','40 g'),'ca. 130',('2 EL Skyr-Dip','mit Kräutern und Salz'),'ca. 25')]
def karte(nm,k,col):
    return f'<div class="c" style="border-color:{col}"><div class="n1">{nm[0]}</div><div class="n2">{nm[1]}</div><div class="k" style="background:{col}">{k} kcal</div></div>'
def T(lines,size):
    L='<br>'.join(lines)
    return f'<div class="tw" style="font-size:{size}px"><div class="t-sh">{L}</div><div class="t-ol">{L}</div><div class="t-fi">{L}</div></div>'
rows=''.join(f'<div class="row">{karte(a,ka,RED)}<div class="pf">→</div>{karte(b,kb,GREEN)}</div>' for a,ka,b,kb in PAARE)
H=f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:A;src:url('{F}/Anton-Regular.ttf')}}
@font-face{{font-family:K;src:url('{F}/KaushanScript-Regular.ttf')}}
@font-face{{font-family:P;src:url('{F}/Poppins-Bold.ttf');font-weight:700}}
@font-face{{font-family:P;src:url('{F}/Poppins-SemiBold.ttf');font-weight:600}}
body{{margin:0;width:1080px;height:1350px;overflow:hidden;position:relative;font-family:P;background:radial-gradient(ellipse at 70% 30%,#d9c3a5 0%,#c7ab89 45%,#b0926f 100%)}}
.b{{position:absolute;border-radius:50%;background:radial-gradient(circle,#fff3c9 0%,#ffd98a 55%,rgba(255,210,120,0) 72%)}}
.top{{position:absolute;left:0;top:26px;width:1080px;text-align:center}}
.hookw{{display:inline-block;position:relative;transform:rotate(-4deg)}}
.hook,.hookb{{font-family:K;font-size:58px;line-height:1.15;white-space:nowrap}}
.hook{{color:#fff;position:relative;z-index:2}}
.hookb{{position:absolute;left:0;top:0;color:{NAVY};-webkit-text-stroke:9px {NAVY};text-shadow:3px 4px 0 {NAVY};z-index:1}}
.tw{{position:relative;font-family:A;line-height:1.04;letter-spacing:1px;margin-top:16px}}
.t-fi{{position:relative;color:#fff;z-index:3}}
.t-ol{{position:absolute;left:0;top:0;width:100%;color:{BLUE};-webkit-text-stroke:11px {BLUE};z-index:2}}
.t-sh{{position:absolute;left:6px;top:7px;width:100%;color:{DARK};-webkit-text-stroke:11px {DARK};z-index:1}}
.sub{{font-size:27px;font-weight:700;color:{NAVY};margin-top:10px;text-shadow:0 0 10px rgba(255,255,255,.8)}}
.head{{position:absolute;left:40px;top:262px;width:1000px;display:flex;justify-content:space-between;font-family:A;font-size:34px;letter-spacing:1px}}
.head div{{width:430px;text-align:center}}
.list{{position:absolute;left:40px;top:316px;width:1000px;display:flex;flex-direction:column;gap:18px}}
.row{{display:flex;align-items:center;justify-content:space-between}}
.c{{width:430px;height:158px;background:rgba(255,255,255,.95);border-radius:20px;border:5px solid;box-sizing:border-box;text-align:center;display:flex;flex-direction:column;justify-content:center;box-shadow:0 8px 22px rgba(60,40,20,.22)}}
.n1{{font-size:31px;font-weight:700;color:{NAVY};line-height:1.15}}
.n2{{font-size:24px;font-weight:600;color:#4a3b2a;line-height:1.2}}
.k{{display:inline-block;align-self:center;margin-top:8px;color:#fff;font-family:A;font-size:31px;letter-spacing:.5px;line-height:1.25;padding:0 14px;border-radius:12px;white-space:nowrap}}
.pf{{font-family:A;font-size:76px;color:{NAVY};line-height:1}}
.note{{position:absolute;left:40px;top:1052px;width:1000px;text-align:center;font-size:29px;font-weight:700;color:{NAVY};line-height:1.3}}
.note span{{color:{RED}}}
.foot{{position:absolute;left:40px;top:1188px;width:1000px;height:136px;display:flex;align-items:center;gap:18px}}
.ph{{width:128px;height:132px;border-radius:14px;border:4px solid #fff;object-fit:cover;flex:none}}
.bd{{flex:none;display:flex;flex-direction:column;align-items:center;gap:6px}}
.badge{{background:{BADGE};color:#fff;font-family:A;font-size:40px;padding:0 20px 2px;border-radius:12px;line-height:1.15}}
.ig{{display:flex;align-items:center;gap:8px;font-family:P;font-weight:700;font-size:28px;color:{NAVY};line-height:1}}
.ig img{{width:32px;height:32px}}
.msg{{flex:1;background:{NAVY};color:#fff;border-radius:22px;height:120px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:29px;font-weight:700;line-height:1.2;padding:0 20px}}
.msg span{{color:#ffd98a}}
</style></head><body>{bok}
<div class="top"><div class="hookw"><div class="hookb">So wird Raclette leichter:</div><div class="hook">So wird Raclette leichter:</div></div>
{T(['TAUSCH-TRICKS 5'],100)}<div class="sub">Raclette für die Feiertage · ca. kcal je Menge</div></div>
<div class="head"><div style="color:{RED}">STATT</div><div style="color:{GREEN}">LIEBER</div></div>
<div class="list">{rows}</div>
<div class="note">Ein klassisches Pfännchen hat rund 200 kcal, ein leichtes rund 100.<br>Bei 8 Pfännchen am Abend sind das <span>rund 800 kcal</span> weniger.</div>
<div class="foot"><img class="ph" src="{VN}"><div class="bd"><div class="badge">-50 kg</div><div class="ig"><img src="{S}/logos/ig_icon.png"><span>Fitmitkev</span></div></div>
<div class="msg"><div>Genauso gemütlich,<br><span>viel weniger Kalorien.</span></div></div></div>
</body></html>"""
open(f'{D}/mw30.html','w').write(H)
out=sys.argv[1]
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    pg.goto('file://'+f'{D}/mw30.html'); pg.wait_for_timeout(600)
    print(pg.evaluate('''()=>{const t=document.querySelector('.top').getBoundingClientRect();const tw=document.querySelector('.t-fi').getBoundingClientRect();const l=document.querySelector('.list').getBoundingClientRect();const n=document.querySelector('.note').getBoundingClientRect();return {titelUnten:t.bottom,titelBreite:[tw.left,tw.right],liste:[l.top,l.bottom],note:[n.top,n.bottom]};}'''))
    pg.screenshot(path=f'{D}/_b.png'); b.close()
Image.open(f'{D}/_b.png').convert('RGB').save(out,quality=92); os.remove(f'{D}/_b.png'); os.remove(f'{D}/mw30.html')
print('ok',out)
