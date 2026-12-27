# M1 (Buch-Start, Do 31.12.2026, 14:00): „5 Tausche hinter meinen Rezepten“ – Inhalt und Zahlen wörtlich aus „Satt durch den Januar“, Seite 18. Aufbau wie mw16_board.py.
# Reines Text-Board ohne Fotos, das Buch steht nur im 1. Kommentar. Aufruf: python3 m1_board.py <ausgabe.jpg>
import os, sys, random
from PIL import Image
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); S=os.path.dirname(D)
F=f"{S}/fonts"; VN=f"{S}/render/vorher_nachher.jpg"
NAVY="#12213f"; BLUE="#163b7d"; DARK="#0d1d42"; RED="#c1202b"; GREEN="#2e7d32"; BADGE="#c61f27"
random.seed(41)
bok=''.join(f'<div class="b" style="left:{random.randint(-40,1060)}px;top:{random.randint(-40,1300)}px;width:{(s:=random.randint(30,110))}px;height:{s}px;opacity:{random.uniform(.15,.45):.2f};filter:blur({random.randint(2,9)}px)"></div>' for _ in range(26))
PAARE=[(('Schmand oder Mayo','Mayo hat sogar über 70 %'),'über 20 % Fett',('Skyr','in Dips, Soßen und Cremes'),'fast kein Fett'),
       (('Gemischtes Hack','im Chili, im Burger'),'rund 20 % Fett',('Rinderhack','den Unterschied schmeckst du kaum'),'5 % Fett'),
       (('Sahne','in der Soße'),'30 % Fett',('Kochcreme','trotzdem cremig'),'7 % Fett'),
       (('Käse mittendrin','den schmeckst du kaum'),'viel nötig',('Käse light obendrauf','wird goldbraun'),'weniger reicht'),
       (('Fritteuse','für Pommes und Panade'),'viel Öl',('Ofen oder Airfryer','auch richtig knusprig'),'1 TL Öl')]
def karte(nm,k,col):
    return f'<div class="c" style="border-color:{col}"><div class="n1">{nm[0]}</div><div class="n2">{nm[1]}</div><div class="k" style="background:{col}">{k}</div></div>'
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
.sub{{font-size:32px;font-weight:700;color:{NAVY};margin-top:10px;text-shadow:0 0 10px rgba(255,255,255,.8)}}
.head{{position:absolute;left:30px;top:276px;width:1020px;display:flex;justify-content:space-between;font-family:A;font-size:34px;letter-spacing:1px}}
.head div{{width:466px;text-align:center}}
.list{{position:absolute;left:30px;top:330px;width:1020px;display:flex;flex-direction:column;gap:12px}}
.row{{display:flex;align-items:center;justify-content:space-between}}
.c{{width:466px;height:152px;background:rgba(255,255,255,.95);border-radius:20px;border:5px solid;box-sizing:border-box;text-align:center;display:flex;flex-direction:column;justify-content:center;box-shadow:0 8px 22px rgba(60,40,20,.22)}}
.n1{{font-size:33px;font-weight:700;color:{NAVY};line-height:1.15}}
.n2{{font-size:23px;font-weight:600;color:#4a3b2a;line-height:1.2}}
.k{{display:inline-block;align-self:center;margin-top:7px;color:#fff;font-family:A;font-size:31px;letter-spacing:.5px;line-height:1.3;padding:4px 16px 0;border-radius:12px;white-space:nowrap}}
.pf{{font-family:A;font-size:64px;color:{NAVY};line-height:1}}
.note{{position:absolute;left:40px;top:1052px;width:1000px;text-align:center;font-size:29px;font-weight:700;color:{NAVY};line-height:1.3}}
.note span{{color:{RED}}}
.foot{{position:absolute;left:40px;top:1188px;width:1000px;height:136px;display:flex;align-items:center;gap:18px}}
.ph{{width:128px;height:132px;border-radius:14px;border:4px solid #fff;object-fit:cover;flex:none}}
.bd{{flex:none;display:flex;flex-direction:column;align-items:center;gap:6px}}
.badge{{background:{BADGE};color:#fff;font-family:A;font-size:40px;padding:0 20px 2px;border-radius:12px;line-height:1.15}}
.ig{{font-family:K;font-size:30px;color:{NAVY}}}
.msg{{flex:1;background:{NAVY};color:#fff;border-radius:22px;height:120px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:29px;font-weight:700;line-height:1.2;padding:0 20px}}
.msg span{{color:#ffd98a}}
</style></head><body>{bok}
<div class="top"><div class="hookw"><div class="hookb">So koche ich jeden Tag:</div><div class="hook">So koche ich jeden Tag:</div></div>
{T(['5 TAUSCHE'],112)}<div class="sub">hinter meinen Rezepten</div></div>
<div class="head"><div style="color:{RED}">STATT</div><div style="color:{GREEN}">LIEBER</div></div>
<div class="list">{rows}</div>
<div class="foot"><img class="ph" src="{VN}"><div class="bd"><div class="badge">-50 kg</div><div class="ig">@fitmitkev</div></div>
<div class="msg"><div>Nichts wird gestrichen,<br><span>nur getauscht.</span></div></div></div>
</body></html>"""
open(f'{D}/m1.html','w').write(H)
out=sys.argv[1]
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    pg.goto('file://'+f'{D}/m1.html'); pg.wait_for_timeout(600)
    print(pg.evaluate('''()=>{const t=document.querySelector('.top').getBoundingClientRect();const tw=document.querySelector('.t-fi').getBoundingClientRect();const l=document.querySelector('.list').getBoundingClientRect();return {titelUnten:t.bottom,titelBreite:[tw.left,tw.right],liste:[l.top,l.bottom]};}'''))
    pg.screenshot(path=f'{D}/_b.png'); b.close()
Image.open(f'{D}/_b.png').convert('RGB').save(out,quality=92); os.remove(f'{D}/_b.png'); os.remove(f'{D}/m1.html')
print('ok',out)
