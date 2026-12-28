# Mehrwert-Board M2 (Di 5.1.2027, 14:00, Tag 2 im 30-Tage-Plan): Mythos-Check „Abends essen macht dick?“ aus „Satt durch den Januar“, S. 111.
# Merksatz wörtlich: „Nicht die Uhrzeit zählt, sondern die Summe.“ Beispieltag: 400 + 600 + 500 = 1.500 kcal, einmal um 18, einmal um 21 Uhr.
# Nebenbei: 50 g Chips (550 kcal/100 g) = 275, 50 g Schokolade (540) = 270. Zusammen 545 kcal, mehr als das Abendessen im Beispiel. Aufruf: python3 mw39_board.py <ausgabe.jpg>
import os, sys, random
from PIL import Image
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); S=os.path.dirname(D)
F=f"{S}/fonts"; VN=f"{S}/render/vorher_nachher.jpg"
NAVY="#12213f"; BLUE="#163b7d"; DARK="#0d1d42"; RED="#c1202b"; GREEN="#2e7d32"; BADGE="#c61f27"
random.seed(39)
bok=''.join(f'<div class="b" style="left:{random.randint(-40,1060)}px;top:{random.randint(-40,1300)}px;width:{(s:=random.randint(30,110))}px;height:{s}px;opacity:{random.uniform(.15,.45):.2f};filter:blur({random.randint(2,9)}px)"></div>' for _ in range(26))
def tag(kopf,uhr,col):
    z=''.join(f'<div class="z"><span class="u">{u}</span><span class="g">{g}</span><span class="kc">{k}</span></div>' for u,g,k in [('8 Uhr','Frühstück','400'),('13 Uhr','Mittagessen','600'),(uhr,'Abendessen','500')])
    z=z.replace(f'<div class="z"><span class="u">{uhr}</span>',f'<div class="z hi"><span class="u">{uhr}</span>')
    return f'<div class="tag" style="border-color:{col}"><div class="kp" style="background:{col}">{kopf}</div>{z}<div class="su"><span>Beispieltag</span><b>1.500 kcal</b></div></div>'
def T(lines,size):
    L='<br>'.join(lines)
    return f'<div class="tw" style="font-size:{size}px"><div class="t-sh">{L}</div><div class="t-ol">{L}</div><div class="t-fi">{L}</div></div>'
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
.tage{{position:absolute;left:40px;top:366px;width:1000px;display:flex;justify-content:space-between;align-items:center}}
.tag{{width:462px;background:rgba(255,255,255,.96);border:5px solid;border-radius:24px;box-sizing:border-box;overflow:hidden;box-shadow:0 8px 22px rgba(60,40,20,.22)}}
.kp{{color:#fff;font-family:A;font-size:38px;letter-spacing:.5px;text-align:center;padding:6px 0 10px}}
.z{{display:flex;align-items:center;font-size:29px;font-weight:600;color:#33415c;padding:9px 20px;border-bottom:2px solid #e6e9ef}}
.z.hi{{background:#fff1c9;color:{NAVY};font-weight:700}}
.u{{width:112px;white-space:nowrap}} .g{{flex:1}} .kc{{font-weight:700;color:{NAVY}}}
.su{{display:flex;justify-content:space-between;align-items:center;padding:8px 20px 12px;font-size:29px;font-weight:700;color:{NAVY}}}
.su b{{font-family:A;font-weight:400;font-size:42px;letter-spacing:.5px}}
.gl{{font-family:A;font-size:84px;color:{NAVY};line-height:1;text-shadow:0 0 12px rgba(255,255,255,.7)}}
.neb{{position:absolute;left:40px;top:772px;width:1000px;background:rgba(255,255,255,.96);border:5px solid {RED};border-radius:24px;box-sizing:border-box;padding:16px 28px 20px;box-shadow:0 8px 22px rgba(60,40,20,.22)}}
.neb .h{{font-family:A;font-size:38px;color:{RED};letter-spacing:.5px;text-align:center;margin-bottom:8px}}
.nz{{display:flex;justify-content:space-between;font-size:33px;font-weight:600;color:#33415c;padding:8px 0}} .nz b{{color:{NAVY}}}
.nf{{font-size:31px;font-weight:700;color:{NAVY};text-align:center;margin-top:10px;line-height:1.3}}
.foot{{position:absolute;left:40px;top:1158px;width:1000px;height:140px;display:flex;align-items:center;gap:20px}}
.ig{{flex:none;display:flex;align-items:center;gap:8px;font-weight:700;font-size:30px;color:{NAVY}}} .ig img{{width:36px;height:36px}}
.msg{{flex:1;background:{NAVY};color:#fff;border-radius:22px;height:136px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:36px;font-weight:700;line-height:1.25}}
.msg span{{color:#ffd98a}}
.nein{{position:absolute;right:62px;top:226px;transform:rotate(-7deg);background:{BADGE};color:#fff;font-family:A;font-size:62px;line-height:1.1;padding:2px 26px 8px;border-radius:16px;border:5px solid #fff;box-shadow:0 6px 16px rgba(60,20,20,.35);z-index:9}}
</style></head><body>{bok}
<div class="top"><div class="hookw"><div class="hookb">Mythos-Check:</div><div class="hook">Mythos-Check:</div></div>
{T(['ABENDS ESSEN MACHT DICK?'],88)}</div><div class="nein">NEIN.</div>
<div class="sub" style="position:absolute;left:44px;top:240px;width:700px;font-size:29px;margin:0">Dein Körper hat keine Uhr, die ab 18 Uhr<br>anders rechnet.</div>
<div class="tage">{tag('FRÜH GEGESSEN','18 Uhr',GREEN)}<div class="gl">=</div>{tag('SPÄT GEGESSEN','21 Uhr',BLUE)}</div>
<div class="neb"><div class="h">WAS ABENDS WIRKLICH VIEL AUSMACHT</div>
<div class="nz"><span>50 g Chips vor dem Fernseher</span><b>275 kcal</b></div><div class="nz"><span>eine halbe Tafel Schokolade</span><b>270 kcal</b></div>
<div class="nf">Das Nebenbei danach ist zusammen mehr<br>als das ganze Abendessen.</div></div>
<div class="foot"><div class="ig"><img src="{S}/logos/ig_icon.png"><span>Fitmitkev</span></div><div class="msg"><div>Nicht die Uhrzeit zählt,<br><span>sondern die Summe.</span></div></div></div>
</body></html>"""
open(f'{D}/mw39.html','w').write(H)
out=sys.argv[1]
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    pg.goto('file://'+f'{D}/mw39.html'); pg.wait_for_timeout(600)
    print(pg.evaluate("()=>Object.fromEntries(['.t-fi','.nein','.sub','.tage','.neb','.foot'].map(q=>{const r=document.querySelector(q).getBoundingClientRect();return [q,[r.left,r.top,r.right,r.bottom].map(Math.round)]}))"))
    pg.screenshot(path=f'{D}/_b.png'); b.close()
Image.open(f'{D}/_b.png').convert('RGB').save(out,quality=92); os.remove(f'{D}/_b.png'); os.remove(f'{D}/mw39.html')
print('ok',out)
