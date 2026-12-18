# Mehrwert-Board 27 (Mo 21.12.2026, 16:50): „3 Tage, 3 Frühstücke“ – Vorrats-Idee „Supermarkt 3 Tage zu“ (Kev 9.12. „Ja“).
# Heiligabend (Do 24.12.) schließen die Läden spätestens um 14 Uhr, am 25., 26. und 27.12. bleiben die Supermärkte geschlossen.
# Drei Frühstücke aus dem Vorrat als Mini-Rezepte (Mehrwert seit 16.12. nur als Tricks oder Vergleich mit Mini-Rezept), keine Fotos.
# Werte mit der Tabelle der Tagesbauten gerechnet (g112_data.NUT / PIECE, auf 5 kcal gerundet):
#   Quark-Brötchen: 250 g Magerquark 175 + 250 g Dinkelmehl 850 + 1 Ei 90 = 1115 kcal, 67,5 g Eiweiß → 6 Brötchen je 185 kcal, 11 g Eiweiß
#   Bratapfel-Porridge: 35 g Haferflocken 129,5 + 100 ml Milch 47 + ½ Apfel 40 = 216,5 → 215 kcal, 8 g Eiweiß
#   Beeren-Skyr-Bowl: 200 g Skyr 126 + 100 g Beeren 45 + 10 g Haferflocken 37 = 208 → 210 kcal, 24 g Eiweiß
# Fuß mit Instagram-Logo + „Fitmitkev“ (Kev 16.12.). Aufruf: python3 mw27_board.py <ausgabe.jpg>
import os, sys, random
from PIL import Image
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); S=os.environ.get('MW_TOOLS') or os.path.dirname(D)
F=f"{S}/fonts"; VN=f"{S}/render/vorher_nachher.jpg"
NAVY="#12213f"; BLUE="#163b7d"; DARK="#0d1d42"; RED="#c1202b"; GREEN="#2e7d32"; BADGE="#c61f27"
random.seed(27)
bok=''.join(f'<div class="b" style="left:{random.randint(-40,1060)}px;top:{random.randint(-40,1300)}px;width:{(s:=random.randint(30,110))}px;height:{s}px;opacity:{random.uniform(.15,.45):.2f};filter:blur({random.randint(2,9)}px)"></div>' for _ in range(26))
KARTEN=[('1. WEIHNACHTSTAG','Quark-Brötchen ohne Hefe',
         '250 g Magerquark, 250 g Dinkelmehl, 1 Ei,<br>1 Pck. Backpulver, 1 TL Salz<br><span class="ar">→</span> 6 Stück, 20–25 Minuten bei 200 °C','185','pro Brötchen','11 g Eiweiß'),
        ('2. WEIHNACHTSTAG','Bratapfel-Porridge',
         '35 g Haferflocken, 100 ml Milch,<br>100 ml Wasser, ½ Apfel, ½ TL Zimt<br><span class="ar">→</span> 3 Minuten köcheln','215','pro Portion','8 g Eiweiß'),
        ('SONNTAG, 27.12.','Beeren-Skyr-Bowl',
         '200 g Skyr, 100 g TK-Beeren,<br>1 EL Haferflocken<br><span class="ar">→</span> in 2 Minuten fertig','210','pro Portion','24 g Eiweiß')]
def karte(k):
    tag,nm,zt,kc,u,e=k
    return (f'<div class="card"><div class="l"><div class="tag">{tag}</div><div class="nm">{nm}</div><div class="zt">{zt}</div></div>'
            f'<div class="kc"><div class="z">{kc}</div><div class="u">kcal {u}</div><div class="e">{e}</div></div></div>')
def T(lines,size):
    L='<br>'.join(lines)
    return f'<div class="tw" style="font-size:{size}px"><div class="t-sh">{L}</div><div class="t-ol">{L}</div><div class="t-fi">{L}</div></div>'
rows=''.join(karte(k) for k in KARTEN)
HOOK='Ab Heiligabend 14 Uhr sind die Läden zu:'
H=f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:A;src:url('{F}/Anton-Regular.ttf')}}
@font-face{{font-family:K;src:url('{F}/KaushanScript-Regular.ttf')}}
@font-face{{font-family:P;src:url('{F}/Poppins-Bold.ttf');font-weight:700}}
@font-face{{font-family:P;src:url('{F}/Poppins-SemiBold.ttf');font-weight:600}}
body{{margin:0;width:1080px;height:1350px;overflow:hidden;position:relative;font-family:P;background:radial-gradient(ellipse at 70% 30%,#d9c3a5 0%,#c7ab89 45%,#b0926f 100%)}}
.b{{position:absolute;border-radius:50%;background:radial-gradient(circle,#fff3c9 0%,#ffd98a 55%,rgba(255,210,120,0) 72%)}}
.top{{position:absolute;left:0;top:26px;width:1080px;text-align:center}}
.hookw{{display:inline-block;position:relative;transform:rotate(-4deg)}}
.hook,.hookb{{font-family:K;font-size:54px;line-height:1.15;white-space:nowrap}}
.hook{{color:#fff;position:relative;z-index:2}}
.hookb{{position:absolute;left:0;top:0;color:{NAVY};-webkit-text-stroke:9px {NAVY};text-shadow:3px 4px 0 {NAVY};z-index:1}}
.tw{{position:relative;font-family:A;line-height:1.04;letter-spacing:1px;margin-top:38px}}
.t-fi{{position:relative;color:#fff;z-index:3}}
.t-ol{{position:absolute;left:0;top:0;width:100%;color:{BLUE};-webkit-text-stroke:11px {BLUE};z-index:2}}
.t-sh{{position:absolute;left:6px;top:7px;width:100%;color:{DARK};-webkit-text-stroke:11px {DARK};z-index:1}}
.sub{{font-size:27px;font-weight:700;color:{NAVY};margin-top:10px;text-shadow:0 0 10px rgba(255,255,255,.8)}}
.list{{position:absolute;left:40px;top:306px;width:1000px;display:flex;flex-direction:column;gap:18px}}
.card{{height:216px;background:rgba(255,255,255,.95);border-radius:22px;border:5px solid {GREEN};box-sizing:border-box;display:flex;align-items:center;padding:0 22px 0 26px;gap:18px;box-shadow:0 8px 22px rgba(60,40,20,.22)}}
.l{{flex:1;display:flex;flex-direction:column;gap:5px;min-width:0}}
.tag{{align-self:flex-start;font-family:A;font-size:27px;color:#fff;background:{RED};border-radius:10px;padding:0 14px 2px;letter-spacing:.8px;line-height:1.3}}
.nm{{font-size:35px;font-weight:700;color:{NAVY};line-height:1.15;white-space:nowrap}}
.zt{{font-size:23px;font-weight:600;color:#4a3b2a;line-height:1.28}}
.ar{{font-family:A;color:{GREEN};font-size:25px;line-height:1}}
.kc{{flex:none;width:214px;height:170px;background:{NAVY};border-radius:18px;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center}}
.kc .z{{font-family:A;font-size:70px;line-height:1;color:#ffd98a}}
.kc .u{{font-size:20px;font-weight:700;line-height:1.3;margin-top:4px}}
.kc .e{{font-size:21px;font-weight:600;line-height:1.3;color:#ffd98a}}
.note{{position:absolute;left:40px;top:1014px;width:1000px;text-align:center;font-size:27px;font-weight:700;color:{NAVY};line-height:1.32}}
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
<div class="top"><div class="hookw"><div class="hookb">{HOOK}</div><div class="hook">{HOOK}</div></div>
{T(['3 TAGE, 3 FRÜHSTÜCKE'],96)}<div class="sub">Alles aus dem Vorrat · jedes um die 200 kcal</div></div>
<div class="list">{rows}</div>
<div class="note"><span>Bis Donnerstag, 14 Uhr im Haus haben:</span><br>Magerquark · Dinkelmehl · Backpulver · Eier · Haferflocken<br>Milch · Äpfel · Zimt · Skyr · TK-Beeren</div>
<div class="foot"><img class="ph" src="{VN}"><div class="bd"><div class="badge">-50 kg</div><div class="ig"><img src="{S}/logos/ig_icon.png"><span>Fitmitkev</span></div></div>
<div class="msg"><div>Supermarkt zu?<br><span>Frühstück gesichert.</span></div></div></div>
</body></html>"""
open(f'{D}/mw27.html','w').write(H)
out=sys.argv[1]
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    pg.goto('file://'+f'{D}/mw27.html'); pg.wait_for_timeout(600)
    print(pg.evaluate('''()=>{const r=e=>{const x=e.getBoundingClientRect();return [Math.round(x.left),Math.round(x.top),Math.round(x.right),Math.round(x.bottom)]};
      const q=s=>document.querySelector(s);
      return {hook:r(q('.hook')),titel:r(q('.t-fi')),sub:r(q('.sub')),liste:r(q('.list')),note:r(q('.note')),foot:r(q('.foot')),
        karten:[...document.querySelectorAll('.card')].map(c=>({l:r(c.querySelector('.l')),nm:[c.querySelector('.nm').scrollWidth,c.querySelector('.nm').clientWidth],zt:r(c.querySelector('.zt')),kc:r(c.querySelector('.kc')),card:r(c)}))};}'''))
    pg.screenshot(path=f'{D}/_b.png'); b.close()
Image.open(f'{D}/_b.png').convert('RGB').save(out,quality=92); os.remove(f'{D}/_b.png'); os.remove(f'{D}/mw27.html')
print('ok',out)
