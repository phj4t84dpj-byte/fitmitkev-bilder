# Mehrwert-Board 37 (So 3.1.2027, 14:00, Vorkoch-Sonntag): „So lange hält es im Kühlschrank“ – vorgekocht, wie lange, was daraus wird.
# Quellen (28.12.2026): BfR und Verbraucherzentralen Bayern/Hessen: erhitzte Speisen 2–3 Tage; gekochter Reis höchstens 2 Tage; Kartoffeln höchstens 3–4 Tage (hier vorsichtig 3);
#   Verbraucherzentrale „Eier“: gekochte Eier mit heiler Schale, nicht abgeschreckt, 2–4 Wochen (hier vorsichtig 2 Wochen); Soßen mit Joghurt etwa 3 Tage.
# Reines Text-Board mit kleinen gezeichneten Dosen. Aufruf: python3 mw37_board.py <ausgabe.jpg>
import os, sys, random
from PIL import Image
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); S=os.path.dirname(D)
F=f"{S}/fonts"; VN=f"{S}/render/vorher_nachher.jpg"
NAVY="#12213f"; BLUE="#163b7d"; DARK="#0d1d42"; RED="#c1202b"; GREEN="#2e7d32"; BADGE="#c61f27"
random.seed(37)
bok=''.join(f'<div class="b" style="left:{random.randint(-40,1060)}px;top:{random.randint(-40,1300)}px;width:{(s:=random.randint(30,110))}px;height:{s}px;opacity:{random.uniform(.15,.45):.2f};filter:blur({random.randint(2,9)}px)"></div>' for _ in range(26))
ORANGE="#b8640c"
# (Name, Hinweis, wie lange, was daraus wird, Farbe, Inhalt der Dose aussen/innen)
ZEILEN=[('Gekochter Reis','schnell abkühlen','2 Tage','Bratreis',RED,'#efe7d6','#ffffff'),
        ('Gegartes Hähnchen','auch Hack und Aufläufe','3 Tage','Wrap',ORANGE,'#b8783f','#d79a5c'),
        ('Gekochte Kartoffeln','gut trocknen lassen','3 Tage','Kartoffeltaler',ORANGE,'#d9a93a','#f0cf74'),
        ('Gekochte Nudeln','luftdicht verpackt','3 Tage','Auflauf',ORANGE,'#e2bd62','#f5e0a0'),
        ('Joghurt-Soße','für Salat und Bowl','3 Tage','Dip',ORANGE,'#e6efe0','#ffffff'),
        ('Hartgekochte Eier','nicht abgeschreckt','2 Wochen','Frühstück',GREEN,'#ffffff','#f3b52c')]
def tasse(aussen,innen):
    return f'''<svg class="ta" viewBox="0 0 120 100"><rect x="4" y="12" width="112" height="80" rx="16" fill="#b9cbd8"/><rect x="4" y="8" width="112" height="80" rx="16" fill="#ffffff"/><rect x="14" y="17" width="92" height="62" rx="11" fill="{aussen}"/><ellipse cx="42" cy="44" rx="19" ry="15" fill="{innen}"/><ellipse cx="78" cy="52" rx="19" ry="15" fill="{innen}"/><rect x="50" y="2" width="20" height="9" rx="4" fill="#5b87a6"/><rect x="50" y="85" width="20" height="9" rx="4" fill="#5b87a6"/></svg>'''
def zeile(n,m,a,b,col,x,y):
    return f'''<div class="row"><div class="c">{tasse(x,y)}<div class="cn"><div class="n1">{n}</div><div class="n2">{m}</div></div></div>
<div class="z" style="border-color:{col}"><div class="k" style="background:{col}">{a}</div></div><div class="z z2"><div class="w">{b}</div></div></div>'''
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
.c{{width:510px;height:106px;background:rgba(255,255,255,.95);border-radius:20px;border:5px solid {BLUE};box-sizing:border-box;display:flex;align-items:center;gap:18px;padding:0 14px 0 16px;box-shadow:0 8px 22px rgba(60,40,20,.22)}}
.ta{{width:92px;height:77px;flex:none;filter:drop-shadow(0 3px 5px rgba(60,40,20,.35))}}
.cn{{text-align:left}}
.z{{width:208px;height:106px;background:rgba(255,255,255,.95);border-radius:20px;border:5px solid;box-sizing:border-box;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 22px rgba(60,40,20,.22)}}
.n1{{font-size:31px;font-weight:700;color:{NAVY};line-height:1.15}}
.n2{{font-size:23px;font-weight:600;color:#4a3b2a;line-height:1.2}}
.k{{display:inline-block;align-self:center;color:#fff;font-family:A;font-size:37px;letter-spacing:.5px;line-height:1.3;padding:0 16px;border-radius:12px;white-space:nowrap}}
.z2{{width:252px;border-color:{BLUE}}}
.w{{font-size:29px;font-weight:700;color:{NAVY};text-align:center}}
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
<div class="top"><div class="hookw"><div class="hookb">Einmal kochen, öfter essen:</div><div class="hook">Einmal kochen, öfter essen:</div></div>
{T(['VORKOCH-SONNTAG'],98)}<div class="sub">So lange hält es im Kühlschrank</div></div>
<div class="head"><div style="width:510px;color:{BLUE}">VORGEKOCHT</div><div style="width:208px;color:{BLUE}">HÄLT BIS ZU</div><div style="width:252px;color:{BLUE}">WIRD ZU</div></div>
<div class="list">{rows}</div>
<div class="note">Alles rasch abkühlen und <span>flach in Dosen</span> füllen.<br>Riecht etwas komisch: <span>weg damit</span>.</div>
<div class="foot"><img class="ph" src="{VN}"><div class="bd"><div class="badge">-50 kg</div><div class="ig"><img src="{S}/logos/ig_icon.png"><span>Fitmitkev</span></div></div>
<div class="msg"><div>Für Donnerstag bis Samstag:<br><span>gleich am Sonntag einfrieren.</span></div></div></div>
</body></html>"""
open(f'{D}/mw37.html','w').write(H)
out=sys.argv[1]
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    pg.goto('file://'+f'{D}/mw37.html'); pg.wait_for_timeout(600)
    print(pg.evaluate('''()=>{const t=document.querySelector('.top').getBoundingClientRect();const tw=document.querySelector('.t-fi').getBoundingClientRect();const l=document.querySelector('.list').getBoundingClientRect();const n=document.querySelector('.note').getBoundingClientRect();return {titelUnten:t.bottom,titelBreite:[tw.left,tw.right],liste:[l.top,l.bottom],note:[n.top,n.bottom]};}'''))
    pg.screenshot(path=f'{D}/_b.png'); b.close()
Image.open(f'{D}/_b.png').convert('RGB').save(out,quality=92); os.remove(f'{D}/_b.png'); os.remove(f'{D}/mw37.html')
print('ok',out)
