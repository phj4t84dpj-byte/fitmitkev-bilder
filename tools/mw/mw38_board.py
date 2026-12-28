# Mehrwert-Board 38 (Mo 4.1.2027, 14:00, Neustart): „200 Kalorien: wenig oder viel?“ – links kleine, rechts große Mengen mit je rund 200 kcal.
# kcal je 100 g (28.12.2026: REWE-Kalorientabelle, TK Energiedichte, t-online/utopia): Kartoffelchips 550, Schokolade 540, Mandeln 589, Gummibärchen 350, Butter 750, Gouda 300;
#   Kartoffeln 73, Erdbeeren 32, Apfel 54, Kiwi 51, Salatgurke 12, Magerquark 67.
# 200 kcal = Chips 36 g, Schokolade 37 g, Mandeln 34 g, Gummibärchen 57 g, Butter 27 g, Gouda 67 g · Kartoffeln 274 g, Erdbeeren 625 g, Äpfel 370 g, Kiwis 392 g, Gurke 1.667 g, Magerquark 299 g (gerundet).
# Reines Text-Board mit kleinen gezeichneten Tellern. Aufruf: python3 mw38_board.py <ausgabe.jpg>
import os, sys, random
from PIL import Image
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); S=os.path.dirname(D)
F=f"{S}/fonts"; VN=f"{S}/render/vorher_nachher.jpg"
NAVY="#12213f"; BLUE="#163b7d"; DARK="#0d1d42"; RED="#c1202b"; GREEN="#2e7d32"; BADGE="#c61f27"
random.seed(38)
bok=''.join(f'<div class="b" style="left:{random.randint(-40,1060)}px;top:{random.randint(-40,1300)}px;width:{(s:=random.randint(30,110))}px;height:{s}px;opacity:{random.uniform(.15,.45):.2f};filter:blur({random.randint(2,9)}px)"></div>' for _ in range(26))
ORANGE="#b8640c"
# (links: Name, Menge, Vergleich, Farbe, Anteil) (rechts ebenso)
ZEILEN=[(('Chips','35 g','eine Handvoll','#e8b84a',.30),('Kartoffeln','275 g','4 Stück, gekocht','#e9c760',.86)),
        (('Schokolade','35 g','gut ein Drittel Tafel','#5a3320',.28),('Erdbeeren','625 g','eine große Schüssel','#d3293a',1.0)),
        (('Mandeln','35 g','eine kleine Handvoll','#a8693a',.27),('Äpfel','370 g','2 große','#b9c84a',.90)),
        (('Gummibärchen','55 g','rund 25 Stück','#e0672f',.34),('Kiwis','390 g','5 Stück','#7fae3a',.90)),
        (('Butter','25 g','2 Esslöffel','#f4dc7a',.24),('Magerquark','300 g','mehr als ein Becher','#fbfaf4',.86)),
        (('Gouda','65 g','2 Scheiben','#eebf4b',.36),('Salatgurke','1.600 g','4 ganze Gurken','#5f9f4a',1.0))]
def teller(farbe,a):
    rx=39*a; ry=30*a; r2=random.Random(farbe)
    kl=''.join(f'<ellipse cx="{50+(r2.uniform(-.62,.62))*rx:.1f}" cy="{49+(r2.uniform(-.55,.45))*ry:.1f}" rx="{max(4,rx*.27):.1f}" ry="{max(3.4,ry*.27):.1f}" fill="#ffffff" opacity=".22"/>' for _ in range(5))
    return f'''<svg class="ta" viewBox="0 0 100 92"><ellipse cx="51" cy="52" rx="49" ry="39" fill="#cdbfae"/><ellipse cx="50" cy="47" rx="49" ry="39" fill="#fff"/><ellipse cx="50" cy="48" rx="41" ry="32" fill="#e8edf3"/><ellipse cx="50" cy="{49+3*a:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="#000" opacity=".14"/><ellipse cx="50" cy="48" rx="{rx:.1f}" ry="{ry:.1f}" fill="{farbe}"/>{kl}</svg>'''
def feld(n,m,v,f,a,col): return f'''<div class="c" style="border-color:{col}">{teller(f,a)}<div class="cn"><div class="n1">{n}</div><div class="n2">{v}</div></div><div class="k" style="background:{col}">{m}</div></div>'''
def zeile(l,r): return f'<div class="row">{feld(*l,RED)}{feld(*r,GREEN)}</div>'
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
.c{{width:492px;height:106px;background:rgba(255,255,255,.95);border-radius:20px;border:5px solid {BLUE};box-sizing:border-box;display:flex;align-items:center;gap:12px;padding:0 14px 0 12px;box-shadow:0 8px 22px rgba(60,40,20,.22)}}
.ta{{width:92px;height:77px;flex:none;filter:drop-shadow(0 3px 5px rgba(60,40,20,.35))}}
.cn{{text-align:left;flex:1;white-space:nowrap}}
.z{{width:208px;height:106px;background:rgba(255,255,255,.95);border-radius:20px;border:5px solid;box-sizing:border-box;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 22px rgba(60,40,20,.22)}}
.n1{{font-size:31px;font-weight:700;color:{NAVY};line-height:1.15}}
.n2{{font-size:21px;font-weight:600;color:#4a3b2a;line-height:1.2}}
.k{{display:inline-block;align-self:center;color:#fff;font-family:A;font-size:35px;letter-spacing:.5px;line-height:1.3;padding:0 13px;border-radius:12px;white-space:nowrap}}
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
<div class="top"><div class="hookw"><div class="hookb">Beides hat gleich viel:</div><div class="hook">Beides hat gleich viel:</div></div>
{T(['DER 200-KALORIEN-CHECK'],84)}<div class="sub">So viel bekommst du jeweils für rund 200 kcal</div></div>
<div class="head"><div style="width:492px;color:{RED}">WENIG AUF DEM TELLER</div><div style="width:492px;color:{GREEN}">VIEL AUF DEM TELLER</div></div>
<div class="list">{rows}</div>
<div class="note">Links schmeckt auch gut, es ist nur <span>schnell weg</span>.<br>Rechts darf der Teller <span>richtig voll</span> sein.</div>
<div class="foot"><img class="ph" src="{VN}"><div class="bd"><div class="badge">-50 kg</div><div class="ig"><img src="{S}/logos/ig_icon.png"><span>Fitmitkev</span></div></div>
<div class="msg"><div>Tipp: erst der volle Teller,<br><span>danach das kleine Stück Schokolade.</span></div></div></div>
</body></html>"""
open(f'{D}/mw38.html','w').write(H)
out=sys.argv[1]
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    pg.goto('file://'+f'{D}/mw38.html'); pg.wait_for_timeout(600)
    print(pg.evaluate('''()=>{const t=document.querySelector('.top').getBoundingClientRect();const tw=document.querySelector('.t-fi').getBoundingClientRect();const l=document.querySelector('.list').getBoundingClientRect();const n=document.querySelector('.note').getBoundingClientRect();return {titelUnten:t.bottom,titelBreite:[tw.left,tw.right],liste:[l.top,l.bottom],note:[n.top,n.bottom]};}'''))
    pg.screenshot(path=f'{D}/_b.png'); b.close()
Image.open(f'{D}/_b.png').convert('RGB').save(out,quality=92); os.remove(f'{D}/_b.png'); os.remove(f'{D}/mw38.html')
print('ok',out)
