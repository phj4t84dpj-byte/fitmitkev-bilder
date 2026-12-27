# Mehrwert-Board 36 (Sa 2.1.2027, 14:00): „Kaffee-Check“ – ca. kcal je Tasse und bei 3 Tassen am Tag.
# Werte je 100 g/ml: Kaffee schwarz 2, Milch 1,5 % 47, Vollmilch 3,5 % 65, Kondensmilch 7,5 % 133, Zucker 400 (1 TL = 5 g), Nuss-Sirup rund 330.
# Rechnung je Tasse: schwarz 200 ml = 4 → „ca. 5“ · + 30 ml Milch 1,5 % (14) = 18 → „ca. 20“ · + 1 EL Kondensmilch 15 g (20) + 2 TL Zucker (40) = 64 → „ca. 65“
#   · Cappuccino mit 150 ml Vollmilch (98) + Kaffee = 101 → „ca. 100“ · Latte macchiato mit 250 ml Vollmilch (163) + Kaffee = 166 → „ca. 165“ · dazu 20 ml Sirup (66) = 232 → „ca. 230“.
#   3 Tassen: 12 → „ca. 15“, 54 → „ca. 55“, 192 → „ca. 190“, 303 → „ca. 300“, 498 → „ca. 500“, 696 → „ca. 700“. Latte mit 1,5 % statt 3,5 %: 250 ml × 0,18 = 45 kcal weniger.
# Reines Text-Board, kleine gezeichnete Tassen (Aufsicht) statt Fotos. Aufruf: python3 mw36_board.py <ausgabe.jpg>
import os, sys, random
from PIL import Image
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); S=os.path.dirname(D)
F=f"{S}/fonts"; VN=f"{S}/render/vorher_nachher.jpg"
NAVY="#12213f"; BLUE="#163b7d"; DARK="#0d1d42"; RED="#c1202b"; GREEN="#2e7d32"; BADGE="#c61f27"
random.seed(36)
bok=''.join(f'<div class="b" style="left:{random.randint(-40,1060)}px;top:{random.randint(-40,1300)}px;width:{(s:=random.randint(30,110))}px;height:{s}px;opacity:{random.uniform(.15,.45):.2f};filter:blur({random.randint(2,9)}px)"></div>' for _ in range(26))
ORANGE="#b8640c"
# (Name, was drin ist, je Tasse, 3 Tassen, Farbe der Zahl, Farbe in der Tasse aussen/innen)
ZEILEN=[('Schwarz','1 Tasse, 200 ml','ca. 5','ca. 15',GREEN,'#1d0f08','#3a1f12'),
        ('Mit einem Schuss Milch','30 ml Milch (1,5 %)','ca. 20','ca. 55',GREEN,'#7a4a2a','#96633c'),
        ('Dosenmilch & Zucker','1 EL Kondensmilch, 2 TL Zucker','ca. 65','ca. 190',ORANGE,'#a06a3f','#b98356'),
        ('Cappuccino','150 ml Vollmilch','ca. 100','ca. 300',ORANGE,'#a8703f','#f4e6d0'),
        ('Latte macchiato','250 ml Vollmilch','ca. 165','ca. 500',RED,'#d2a679','#fbf3e6'),
        ('Latte mit Nuss-Sirup','dazu 2 cl Sirup','ca. 230','ca. 700',RED,'#c99257','#f6e3c5')]
def tasse(aussen,innen):
    return f'''<svg class="ta" viewBox="0 0 120 100"><ellipse cx="52" cy="54" rx="50" ry="44" fill="#d9cdbd"/><ellipse cx="50" cy="50" rx="50" ry="44" fill="#ffffff"/>
<path d="M92 42 q26 -4 24 12 q-2 16 -28 10" fill="none" stroke="#ffffff" stroke-width="9" stroke-linecap="round"/><ellipse cx="50" cy="50" rx="39" ry="33" fill="#e9e2d8"/><ellipse cx="50" cy="51" rx="36" ry="30" fill="{aussen}"/><ellipse cx="50" cy="51" rx="22" ry="17" fill="{innen}"/></svg>'''
def zeile(n,m,a,b,col,x,y):
    return f'''<div class="row"><div class="c">{tasse(x,y)}<div class="cn"><div class="n1">{n}</div><div class="n2">{m}</div></div></div>
<div class="z" style="border-color:{col}"><div class="k" style="background:{col}">{a}</div></div><div class="z" style="border-color:{col}"><div class="k" style="background:{col}">{b}</div></div></div>'''
def T(lines,size):
    L='<br>'.join(lines)
    return f'<div class="tw" style="font-size:{size}px"><div class="t-sh">{L}</div><div class="t-ol">{L}</div><div class="t-fi">{L}</div></div>'
rows=''.join(zeile(*z) for z in ZEILEN)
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
.head{{position:absolute;left:40px;top:284px;width:1000px;display:flex;justify-content:space-between;font-family:A;font-size:34px;letter-spacing:1px}}
.head div{{text-align:center}}
.list{{position:absolute;left:40px;top:338px;width:1000px;display:flex;flex-direction:column;gap:12px}}
.row{{display:flex;align-items:center;justify-content:space-between}}
.c{{width:528px;height:106px;background:rgba(255,255,255,.95);border-radius:20px;border:5px solid {BLUE};box-sizing:border-box;display:flex;align-items:center;gap:18px;padding:0 14px 0 16px;box-shadow:0 8px 22px rgba(60,40,20,.22)}}
.ta{{width:92px;height:77px;flex:none;filter:drop-shadow(0 3px 5px rgba(60,40,20,.35))}}
.cn{{text-align:left}}
.z{{width:212px;height:106px;background:rgba(255,255,255,.95);border-radius:20px;border:5px solid;box-sizing:border-box;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 22px rgba(60,40,20,.22)}}
.n1{{font-size:31px;font-weight:700;color:{NAVY};line-height:1.15}}
.n2{{font-size:24px;font-weight:600;color:#4a3b2a;line-height:1.2}}
.k{{display:inline-block;align-self:center;color:#fff;font-family:A;font-size:44px;letter-spacing:.5px;line-height:1.3;padding:0 16px;border-radius:12px;white-space:nowrap}}
.pf{{font-family:A;font-size:76px;color:{NAVY};line-height:1}}
.note{{position:absolute;left:40px;top:1068px;width:1000px;text-align:center;font-size:29px;font-weight:700;color:{NAVY};line-height:1.3}}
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
<div class="top"><div class="hookw"><div class="hookb">Wie trinkst du deinen?</div><div class="hook">Wie trinkst du deinen?</div></div>
{T(['KAFFEE-CHECK'],112)}<div class="sub">So viel steckt in der Tasse · ca. kcal</div></div>
<div class="head"><div style="width:528px;color:{BLUE}">KAFFEE</div><div style="width:212px;color:{BLUE}">1 TASSE</div><div style="width:212px;color:{BLUE}">3 AM TAG</div></div>
<div class="list">{rows}</div>
<div class="note">3 Latte macchiato am Tag haben so viele Kalorien<br>wie <span>eins meiner Abendessen</span>.</div>
<div class="foot"><img class="ph" src="{VN}"><div class="bd"><div class="badge">-50 kg</div><div class="ig"><img src="{S}/logos/ig_icon.png"><span>Fitmitkev</span></div></div>
<div class="msg"><div>Latte mit fettarmer Milch (1,5 %):<br><span>spart rund 45 kcal pro Tasse.</span></div></div></div>
</body></html>"""
open(f'{D}/mw36.html','w').write(H)
out=sys.argv[1]
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    pg.goto('file://'+f'{D}/mw36.html'); pg.wait_for_timeout(600)
    print(pg.evaluate('''()=>{const t=document.querySelector('.top').getBoundingClientRect();const tw=document.querySelector('.t-fi').getBoundingClientRect();const l=document.querySelector('.list').getBoundingClientRect();const n=document.querySelector('.note').getBoundingClientRect();return {titelUnten:t.bottom,titelBreite:[tw.left,tw.right],liste:[l.top,l.bottom],note:[n.top,n.bottom]};}'''))
    pg.screenshot(path=f'{D}/_b.png'); b.close()
Image.open(f'{D}/_b.png').convert('RGB').save(out,quality=92); os.remove(f'{D}/_b.png'); os.remove(f'{D}/mw36.html')
print('ok',out)
