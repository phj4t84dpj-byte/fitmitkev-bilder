# Mehrwert-Board 33 (Sa 26.12.2026, 16:50): „Raclette-Ideen“ – 4 Pfännchen mit Mini-Rezept, ca. kcal je Pfännchen (gerechnet mit Käse light).
# Links der Name mit kcal, rechts was hineinkommt. Anlass: Silvester-Woche (Kev 4.12.: viele Raclette-Themen vom 26. bis 31.12.).
# Werte je 100 g aus der eigenen Nährwerttabelle (NUT): passierte Tomaten 30, Champignons 20, Kochschinken 110, Reibekäse light 260, Käse light in Scheiben/Cheddar light 250, Ananas 50, Rinderhack mager 130, Gurken 15, Ketchup 100, Senf 90, Kartoffeln 75, Schmand light 120, Zwiebel 30.
# Rechnung je Pfännchen: Pizza 30 g Tomaten 9 + 30 g Champignons 6 + 20 g Schinken 22 + 20 g Käse 52 = 89 → 90
#   · Hawaii 20 g Schinken 22 + 40 g Ananas 20 + 20 g Käse 50 = 92 → 90
#   · Burger 40 g Hack 52 + 10 g Gurke 2 + 5 g Ketchup 5 + 5 g Senf 5 + 15 g Cheddar light 38 = 102 → 100
#   · Flammkuchen 60 g Kartoffel 45 + 15 g Schmand light 18 + 15 g Zwiebel 5 + 15 g Schinkenwürfel 17 + 15 g Käse 38 = 123 → 125.
# Vergleich „klassisches Pfännchen rund 200 kcal“ (Kartoffel, Speck, 2 Scheiben Salami, ganze Scheibe Raclettekäse) und „halbe Scheibe Käse reicht“: Raclette-Guide aus Kevs Buch „Festtagsküche in leicht“.
# Reines Text-Board ohne Fotos. Aufruf: python3 mw33_board.py <ausgabe.jpg>
import os, sys, random
from PIL import Image
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); S=os.path.dirname(D)
F=f"{S}/fonts"; VN=f"{S}/render/vorher_nachher.jpg"
NAVY="#12213f"; BLUE="#163b7d"; DARK="#0d1d42"; RED="#c1202b"; GREEN="#2e7d32"; BADGE="#c61f27"
random.seed(33)
bok=''.join(f'<div class="b" style="left:{random.randint(-40,1060)}px;top:{random.randint(-40,1300)}px;width:{(s:=random.randint(30,110))}px;height:{s}px;opacity:{random.uniform(.15,.45):.2f};filter:blur({random.randint(2,9)}px)"></div>' for _ in range(26))
PAARE=[('Pizza-Pfännchen','ca. 90 kcal',['2 EL passierte Tomaten, 3 Champignons','1 Scheibe Kochschinken, Oregano','20 g Reibekäse']),
       ('Hawaii-Pfännchen','ca. 90 kcal',['1 Scheibe Kochschinken','1 Scheibe Ananas, Prise Curry','20 g Käse']),
       ('Burger-Pfännchen','ca. 100 kcal',['40 g Rinderhack, vorher angebraten','Gurkenscheiben, Ketchup, Senf','15 g Cheddar']),
       ('Flammkuchen-<br>Pfännchen','ca. 125 kcal',['1 kleine gekochte Kartoffel','1 EL Schmand, Zwiebel, Schinkenwürfel','15 g Käse'])]
def links(n,k): return f'<div class="c l"><div class="n1">{n}</div><div class="k" style="background:{RED}">{k}</div></div>'
def rechts(z): return '<div class="c r">'+''.join(f'<div class="z">{x}</div>' for x in z)+'</div>'
def T(lines,size):
    L='<br>'.join(lines)
    return f'<div class="tw" style="font-size:{size}px"><div class="t-sh">{L}</div><div class="t-ol">{L}</div><div class="t-fi">{L}</div></div>'
rows=''.join(f'<div class="row">{links(n,k)}{rechts(z)}</div>' for n,k,z in PAARE)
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
.head{{position:absolute;left:40px;top:274px;width:1000px;display:flex;justify-content:space-between;font-family:A;font-size:34px;letter-spacing:1px}}
.head div{{width:430px;text-align:center}}
.list{{position:absolute;left:40px;top:330px;width:1000px;display:flex;flex-direction:column;gap:18px}}
.row{{display:flex;align-items:center;justify-content:space-between}}
.c{{width:430px;height:158px;background:rgba(255,255,255,.95);border-radius:20px;border:5px solid;box-sizing:border-box;text-align:center;display:flex;flex-direction:column;justify-content:center;box-shadow:0 8px 22px rgba(60,40,20,.22)}}
.n1{{font-size:31px;font-weight:700;color:{NAVY};line-height:1.15}}
.n2{{font-size:24px;font-weight:600;color:#4a3b2a;line-height:1.2}}
.k{{display:inline-block;align-self:center;margin-top:8px;color:#fff;font-family:A;font-size:31px;letter-spacing:.5px;line-height:1.25;padding:0 14px;border-radius:12px;white-space:nowrap}}
.l{{width:350px;border-color:{BLUE}}} .r{{width:630px;border-color:{GREEN};text-align:left;padding:0 26px}} .z{{font-size:27px;font-weight:600;color:#33281c;line-height:1.36;white-space:nowrap}} .z:first-child{{font-weight:700;color:{NAVY}}}
.note{{position:absolute;left:40px;top:1062px;width:1000px;text-align:center;font-size:29px;font-weight:700;color:{NAVY};line-height:1.3}}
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
<div class="top"><div class="hookw"><div class="hookb">Für den Silvesterabend:</div><div class="hook">Für den Silvesterabend:</div></div>
{T(['RACLETTE-IDEEN'],102)}<div class="sub">4 Pfännchen mal anders · ca. kcal pro Pfännchen</div></div>
<div class="head"><div style="color:{BLUE};width:350px">PFÄNNCHEN</div><div style="color:{GREEN};width:630px">DAS KOMMT REIN</div></div>
<div class="list">{rows}</div>
<div class="note">Mein Trick: <span>Eine halbe Scheibe Käse reicht zum Überbacken,</span><br>dann bleibt Platz für noch ein Pfännchen.</div>
<div class="foot"><img class="ph" src="{VN}"><div class="bd"><div class="badge">-50 kg</div><div class="ig"><img src="{S}/logos/ig_icon.png"><span>Fitmitkev</span></div></div>
<div class="msg"><div>Speichern und an Silvester<br><span>auf den Tisch legen.</span></div></div></div>
</body></html>"""
open(f'{D}/mw33.html','w').write(H)
out=sys.argv[1]
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    pg.goto('file://'+f'{D}/mw33.html'); pg.wait_for_timeout(600)
    print(pg.evaluate('''()=>{const t=document.querySelector('.top').getBoundingClientRect();const tw=document.querySelector('.t-fi').getBoundingClientRect();const l=document.querySelector('.list').getBoundingClientRect();const n=document.querySelector('.note').getBoundingClientRect();return {titelUnten:t.bottom,titelBreite:[tw.left,tw.right],liste:[l.top,l.bottom],note:[n.top,n.bottom]};}'''))
    pg.screenshot(path=f'{D}/_b.png'); b.close()
Image.open(f'{D}/_b.png').convert('RGB').save(out,quality=92); os.remove(f'{D}/_b.png'); os.remove(f'{D}/mw33.html')
print('ok',out)
