# Mehrwert-Board 44 (Di 12.1.2027, 14:00): „7 Brotdosen für die Woche“ – alles kalt essbar. Aufbau wie MW43.
# Werte aus unseren Rezepten: Pizza-Muffin 125 (3 = 375) · Hähnchen-Käse-Tasche 225 + Apfel 80 = 305 · Omas Nudelsalat 360 · Pizza-Schnecke 85 (4 = 340) + Paprika 15 = 355
#   · Eiweißbrot 145 je Scheibe (2 = 290) + 40 g Kochschinken 45 = 335 · Mini-Frikadelle 40 (8 = 320) + Gewürzgurke und Senf 10 = 330 · Schichtsalat 270. Gurke 10.
# Reines Text-Board ohne Fotos. Aufruf: python3 mw44_board.py <ausgabe.jpg>
import os, sys, random
from PIL import Image
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); S=os.path.dirname(D)
F=f"{S}/fonts"; VN=f"{S}/render/vorher_nachher.jpg"
NAVY="#12213f"; BLUE="#163b7d"; DARK="#0d1d42"; RED="#c1202b"; GREEN="#2e7d32"; BADGE="#c61f27"
random.seed(42)
bok=''.join(f'<div class="b" style="left:{random.randint(-40,1060)}px;top:{random.randint(-40,1300)}px;width:{(s:=random.randint(30,110))}px;height:{s}px;opacity:{random.uniform(.15,.45):.2f};filter:blur({random.randint(2,9)}px)"></div>' for _ in range(0))
PAARE=[('Pizza-Muffins','385 kcal','3 Stück und Gurkensticks'),
       ('Hähnchen-Taschen','305 kcal','1 Tasche und 1 kleiner Apfel'),
       ('Omas Nudelsalat','360 kcal','1 Portion, abends gemacht'),
       ('Pizza-Schnecken','355 kcal','4 Stück und Paprikastreifen'),
       ('Eiweißbrot','335 kcal','2 Scheiben mit Kochschinken'),
       ('Mini-Frikadellen','330 kcal','8 Stück, Gewürzgurke, Senf'),
       ('Schichtsalat','270 kcal','1 Portion in der Dose')]
def zeile(i,n,k,z): return f'<div class="row"><div class="num">{i}</div><div class="mi"><div class="n1">{n}</div><div class="z">{z}</div></div><div class="k">{k}</div></div>'
def T(lines,size):
    L='<br>'.join(lines)
    return f'<div class="tw" style="font-size:{size}px"><div class="t-sh">{L}</div><div class="t-ol">{L}</div><div class="t-fi">{L}</div></div>'
rows="".join(zeile(i+1,*p) for i,p in enumerate(PAARE))
H=f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:A;src:url('{F}/Anton-Regular.ttf')}}
@font-face{{font-family:K;src:url('{F}/KaushanScript-Regular.ttf')}}
@font-face{{font-family:P;src:url('{F}/Poppins-Bold.ttf');font-weight:700}}
@font-face{{font-family:P;src:url('{F}/Poppins-SemiBold.ttf');font-weight:600}}
body{{margin:0;width:1080px;height:1350px;overflow:hidden;position:relative;font-family:P;background:radial-gradient(ellipse at 70% 30%,#d9c3a5 0%,#c7ab89 45%,#b0926f 100%)}}
.b{{position:absolute;border-radius:50%;background:radial-gradient(circle,#fff3c9 0%,#ffd98a 55%,rgba(255,210,120,0) 72%)}}
.top{{position:absolute;left:0;top:28px;width:1080px;text-align:center}}
.hookw{{display:inline-block;position:relative;transform:rotate(-4deg)}}
.hook,.hookb{{font-family:K;font-size:58px;line-height:1.15;white-space:nowrap}}
.hook{{color:#fff;position:relative;z-index:2}}
.hookb{{position:absolute;left:0;top:0;color:{NAVY};-webkit-text-stroke:9px {NAVY};text-shadow:3px 4px 0 {NAVY};z-index:1}}
.tw{{position:relative;font-family:A;line-height:1.04;letter-spacing:1px;margin-top:20px}}
.t-fi{{position:relative;color:#fff;z-index:3}}
.t-ol{{position:absolute;left:0;top:0;width:100%;color:{BLUE};-webkit-text-stroke:11px {BLUE};z-index:2}}
.t-sh{{position:absolute;left:6px;top:7px;width:100%;color:{DARK};-webkit-text-stroke:11px {DARK};z-index:1}}
.sub{{font-size:27px;font-weight:700;color:{NAVY};margin-top:10px;text-shadow:0 0 10px rgba(255,255,255,.8)}}
.list{{position:absolute;left:40px;top:284px;width:1000px;display:flex;flex-direction:column;gap:10px}}
.row{{height:101px;background:rgba(255,255,255,.95);border-radius:20px;border:5px solid {BLUE};box-sizing:border-box;display:flex;align-items:center;gap:22px;padding:0 24px;box-shadow:0 8px 22px rgba(60,40,20,.22)}}
.num{{flex:none;width:62px;height:62px;border-radius:50%;background:{BLUE};color:#fff;font-family:A;font-size:40px;line-height:62px;text-align:center}}
.mi{{flex:1}}
.n1{{font-size:36px;font-weight:700;color:{NAVY};line-height:1.15;white-space:nowrap}}
.z{{font-size:28px;font-weight:600;color:#33281c;line-height:1.25;white-space:nowrap}}
.k{{flex:none;background:{RED};color:#fff;font-family:A;font-size:42px;padding:2px 20px 4px;border-radius:14px;line-height:1.2}}
.note{{position:absolute;left:40px;top:1076px;width:1000px;text-align:center;font-size:29px;font-weight:700;color:{NAVY};line-height:1.3}}
.note span{{color:{GREEN}}}
.foot{{position:absolute;left:40px;top:1188px;width:1000px;height:136px;display:flex;align-items:center;gap:18px}}
.ph{{width:128px;height:132px;border-radius:14px;border:4px solid #fff;object-fit:cover;flex:none}}
.bd{{flex:none;display:flex;flex-direction:column;align-items:center;gap:6px}}
.badge{{background:{BADGE};color:#fff;font-family:A;font-size:40px;padding:0 20px 2px;border-radius:12px;line-height:1.15}}
.ig{{display:flex;align-items:center;gap:8px;font-family:P;font-weight:700;font-size:28px;color:{NAVY};line-height:1}}
.ig img{{width:32px;height:32px}}
.msg{{flex:1;background:{NAVY};color:#fff;border-radius:22px;height:120px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:29px;font-weight:700;line-height:1.2;padding:0 20px}}
.msg span{{color:#ffd98a}}
</style></head><body>{bok}
<div class="top"><div class="hookw"><div class="hookb">Alles schmeckt kalt:</div><div class="hook">Alles schmeckt kalt:</div></div>
{T(['7 BROTDOSEN'],100)}<div class="sub">für die ganze Woche, ohne Mikrowelle</div></div>
<div class="list">{rows}</div>
<div class="note">Abends vorbereiten und <span>bis zur Pause kühl halten,</span><br>dann bleibt alles frisch.</div>
<div class="foot"><img class="ph" src="{VN}"><div class="bd"><div class="badge">-50 kg</div><div class="ig"><img src="{S}/logos/ig_icon.png"><span>Fitmitkev</span></div></div>
<div class="msg"><div>Speicher dir das Bild<br><span>für deinen nächsten Einkauf.</span></div></div></div>
</body></html>"""
open(f'{D}/mw44.html','w').write(H)
out=sys.argv[1]
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    pg.goto('file://'+f'{D}/mw44.html'); pg.wait_for_timeout(600)
    print(pg.evaluate('''()=>{const t=document.querySelector('.top').getBoundingClientRect();const tw=document.querySelector('.t-fi').getBoundingClientRect();const l=document.querySelector('.list').getBoundingClientRect();const n=document.querySelector('.note').getBoundingClientRect();const ov=[...document.querySelectorAll('.z,.n1')].filter(e=>e.scrollWidth>e.parentElement.clientWidth).length;return {titelUnten:t.bottom,titelBreite:[tw.left,tw.right],liste:[l.top,l.bottom],note:[n.top,n.bottom],zuBreit:ov};}'''))
    pg.screenshot(path=f'{D}/_b.png'); b.close()
Image.open(f'{D}/_b.png').convert('RGB').save(out,quality=92); os.remove(f'{D}/_b.png'); os.remove(f'{D}/mw44.html')
print('ok',out)
