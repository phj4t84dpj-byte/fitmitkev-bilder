# Mehrwert-Board 34 (So 27.12.2026, 14:00): „5 Airfryer-Fehler“ – links der Fehler, rechts wie es besser geht.
# Anlass: Trend-Radar (Airfryer-Fehler als Dauerbrenner) und viele neue Geräte nach Weihnachten. Platz „Mehrwert, nur Tricks oder Vergleich“.
# Faustregeln (allgemein üblich, je nach Gerät etwas anders): nur eine Lage im Korb · nach der halben Zeit schütteln/wenden · 1 TL Öl pro Portion (rund 40 kcal) ·
#   gegenüber dem Backofen 20 °C weniger und etwa ein Viertel kürzer (200 °C / 20 Min. → 180 °C / 15 Min.) · Kartoffeln und Gemüse vorher trocken tupfen.
# Reines Text-Board ohne Fotos. Aufruf: python3 mw34_board.py <ausgabe.jpg>
import os, sys, random
from PIL import Image
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); S=os.path.dirname(D)
F=f"{S}/fonts"; VN=f"{S}/render/vorher_nachher.jpg"
NAVY="#12213f"; BLUE="#163b7d"; DARK="#0d1d42"; RED="#c1202b"; GREEN="#2e7d32"; BADGE="#c61f27"
random.seed(34)
bok=''.join(f'<div class="b" style="left:{random.randint(-40,1060)}px;top:{random.randint(-40,1300)}px;width:{(s:=random.randint(30,110))}px;height:{s}px;opacity:{random.uniform(.15,.45):.2f};filter:blur({random.randint(2,9)}px)"></div>' for _ in range(26))
PAARE=[('Korb<br>zu voll',['Nur eine Lage einfüllen','lieber zwei Durchgänge machen']),
       ('Nie<br>schütteln',['Nach der halben Zeit','einmal schütteln oder wenden']),
       ('Ganz<br>ohne Öl',['1 TL Öl pro Portion reicht','damit wird es knusprig']),
       ('Ofenzeit<br>übernehmen',['20 °C weniger einstellen','ein Viertel der Zeit abziehen']),
       ('Nass in<br>den Korb',['Erst trocken tupfen','dann würzen'])]
def links(i,n): return f'<div class="c l"><div class="num">{i}</div><div class="n1">{n}</div></div>'
def rechts(z): return '<div class="c r">'+''.join(f'<div class="z">{x}</div>' for x in z)+'</div>'
def T(lines,size):
    L='<br>'.join(lines)
    return f'<div class="tw" style="font-size:{size}px"><div class="t-sh">{L}</div><div class="t-ol">{L}</div><div class="t-fi">{L}</div></div>'
rows=''.join(f'<div class="row">{links(i+1,n)}{rechts(z)}</div>' for i,(n,z) in enumerate(PAARE))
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
.head div{{text-align:center}}
.list{{position:absolute;left:40px;top:330px;width:1000px;display:flex;flex-direction:column;gap:14px}}
.row{{display:flex;align-items:center;justify-content:space-between}}
.c{{height:130px;background:rgba(255,255,255,.95);border-radius:20px;border:5px solid;box-sizing:border-box;display:flex;flex-direction:column;justify-content:center;box-shadow:0 8px 22px rgba(60,40,20,.22)}}
.l{{width:370px;border-color:{RED};flex-direction:row;align-items:center;justify-content:flex-start;gap:18px;padding:0 22px}}
.num{{flex:none;width:62px;height:62px;border-radius:50%;background:{RED};color:#fff;font-family:A;font-size:40px;line-height:62px;text-align:center}}
.n1{{font-size:31px;font-weight:700;color:{NAVY};line-height:1.15;text-align:left}}
.r{{width:610px;border-color:{GREEN};text-align:left;padding:0 26px}}
.z{{font-size:28px;font-weight:600;color:#33281c;line-height:1.36;white-space:nowrap}} .z:first-child{{font-weight:700;color:{NAVY}}}
.note{{position:absolute;left:40px;top:1070px;width:1000px;text-align:center;font-size:29px;font-weight:700;color:{NAVY};line-height:1.3}}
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
<div class="top"><div class="hookw"><div class="hookb">Neuer Airfryer zu Weihnachten?</div><div class="hook">Neuer Airfryer zu Weihnachten?</div></div>
{T(['5 AIRFRYER-FEHLER'],102)}<div class="sub">und wie es richtig knusprig wird</div></div>
<div class="head"><div style="color:{RED};width:370px">FEHLER</div><div style="color:{GREEN};width:610px">BESSER SO</div></div>
<div class="list">{rows}</div>
<div class="note">Faustregel: <span>200 °C und 20 Minuten im Backofen</span><br>sind 180 °C und 15 Minuten im Airfryer.</div>
<div class="foot"><img class="ph" src="{VN}"><div class="bd"><div class="badge">-50 kg</div><div class="ig"><img src="{S}/logos/ig_icon.png"><span>Fitmitkev</span></div></div>
<div class="msg"><div>Speichern, dann klappt es<br><span>beim nächsten Mal.</span></div></div></div>
</body></html>"""
open(f'{D}/mw34.html','w').write(H)
out=sys.argv[1]
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    pg.goto('file://'+f'{D}/mw34.html'); pg.wait_for_timeout(600)
    print(pg.evaluate('''()=>{const t=document.querySelector('.top').getBoundingClientRect();const tw=document.querySelector('.t-fi').getBoundingClientRect();const l=document.querySelector('.list').getBoundingClientRect();const n=document.querySelector('.note').getBoundingClientRect();const ov=[...document.querySelectorAll('.z,.n1')].filter(e=>e.scrollWidth>e.parentElement.clientWidth).length;return {titelUnten:t.bottom,titelBreite:[tw.left,tw.right],liste:[l.top,l.bottom],note:[n.top,n.bottom],zuBreit:ov};}'''))
    pg.screenshot(path=f'{D}/_b.png'); b.close()
Image.open(f'{D}/_b.png').convert('RGB').save(out,quality=92); os.remove(f'{D}/_b.png'); os.remove(f'{D}/mw34.html')
print('ok',out)
