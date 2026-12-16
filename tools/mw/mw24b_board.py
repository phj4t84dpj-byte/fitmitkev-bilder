# Mehrwert-Board 24b (Do 17.12.2026, 16:50): „Nuss-Check: Mandeln oder Maronen?“ – Umbau des Nuss-Checks (reine Kalorien-Tabelle)
# zum Vergleich mit Mini-Rezept (Kev 16.12., Dialog nach der 14-Tage-Analyse: „Nuss-Check morgen umbauen“).
# Werte: Gebrannte Mandeln Durchschnitt 517 kcal/100 g (fddb, abgerufen 16.12.2026) → Tüte 125 g = 646 kcal (wie im Rezept 16:10) · Maronen gebacken/geröstet rund 230 kcal/100 g → 125 g ohne Schale = ca. 290 kcal,
#   roh 210 kcal/100 g (ÖKO-TEST „Wie gesund sind Maronen wirklich?“, Bundeslebensmittelschlüssel; abgerufen 16.12.2026).
# Zubereitung: Bauchseite kreuzweise einschneiden, 175 °C Umluft, 20–25 Minuten, Schale Wasser im Ofen (lecker.de, utopia.de; abgerufen 16.12.2026).
# Foto: mehrwert/MW24b-foto.jpg (Higgsfield gpt_image_2_6). Aufruf: python3 mw24b_board.py <ausgabe.jpg> [versatz_px]
import os, sys
from PIL import Image
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); S=os.path.dirname(D); R=os.path.dirname(S)
F=f"{S}/fonts"; VN=f"{S}/render/vorher_nachher.jpg"; FOTO=os.environ.get('FOTO',f"{R}/mehrwert/MW24b-foto.jpg")
VERSATZ=int(sys.argv[2]) if len(sys.argv)>2 else -205      # Foto-Ausschnitt: so viele Pixel des auf 1080 px Breite skalierten Fotos liegen über dem Bildfeld
FOTOH=int(os.environ.get('FOTOH',1000)); ROWTOP=int(os.environ.get('ROWTOP',705)); BLENDE=int(os.environ.get('BLENDE',28))
NAVY="#12213f"; BLUE="#163b7d"; DARK="#0d1d42"; RED="#c1202b"; GREEN="#2e7d32"; BADGE="#c61f27"
def T(lines,size):
    L='<br>'.join(lines)
    return f'<div class="tw" style="font-size:{size}px"><div class="t-sh">{L}</div><div class="t-ol">{L}</div><div class="t-fi">{L}</div></div>'
def karte(z1,z2,k,col):
    return f'<div class="c" style="border-color:{col}"><div class="n1">{z1}</div><div class="n2">{z2}</div><div class="k" style="background:{col}">{k}</div></div>'
H=f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:A;src:url('{F}/Anton-Regular.ttf')}}
@font-face{{font-family:K;src:url('{F}/KaushanScript-Regular.ttf')}}
@font-face{{font-family:P;src:url('{F}/Poppins-Bold.ttf');font-weight:700}}
@font-face{{font-family:P;src:url('{F}/Poppins-SemiBold.ttf');font-weight:600}}
body{{margin:0;width:1080px;height:1350px;overflow:hidden;position:relative;font-family:P;background:radial-gradient(ellipse at 70% 20%,#efe3d2 0%,#e2cfb6 55%,#cdb391 100%)}}
.foto{{position:absolute;left:0;top:196px;width:1080px;height:{FOTOH}px;background:url('{FOTO}') 0 {VERSATZ}px/1080px auto no-repeat}}
.foto:after{{content:'';position:absolute;left:0;right:0;top:0;height:{BLENDE}px;background:linear-gradient(#e9dac6,rgba(233,218,198,0))}}
.top{{position:absolute;left:0;top:14px;width:1080px;text-align:center;z-index:5}}
.hookw{{display:inline-block;position:relative;transform:rotate(-4deg)}}
.hook,.hookb{{font-family:K;font-size:54px;line-height:1.15;white-space:nowrap}}
.hook{{color:#fff;position:relative;z-index:2}}
.hookb{{position:absolute;left:0;top:0;color:{NAVY};-webkit-text-stroke:9px {NAVY};text-shadow:3px 4px 0 {NAVY};z-index:1}}
.tw{{position:relative;font-family:A;line-height:1.04;letter-spacing:1px;margin-top:6px}}
.t-fi{{position:relative;color:#fff;z-index:3}}
.t-ol{{position:absolute;left:0;top:0;width:100%;color:{BLUE};-webkit-text-stroke:11px {BLUE};z-index:2}}
.t-sh{{position:absolute;left:6px;top:7px;width:100%;color:{DARK};-webkit-text-stroke:11px {DARK};z-index:1}}
.row{{position:absolute;left:30px;top:{ROWTOP}px;width:1020px;display:flex;justify-content:space-between;align-items:center;z-index:5}}
.c{{width:455px;height:176px;background:rgba(255,255,255,.96);border-radius:20px;border:5px solid;box-sizing:border-box;text-align:center;display:flex;flex-direction:column;justify-content:center;box-shadow:0 8px 22px rgba(60,40,20,.28)}}
.n1{{font-size:30px;font-weight:700;color:{NAVY};line-height:1.15}}
.n2{{font-size:23px;font-weight:600;color:#4a3b2a;line-height:1.25}}
.k{{display:inline-block;align-self:center;margin-top:8px;color:#fff;font-family:A;font-size:36px;letter-spacing:.5px;line-height:1.25;padding:0 16px;border-radius:12px;white-space:nowrap}}
.vs{{font-family:A;font-size:54px;color:{NAVY};text-shadow:0 0 12px #fff}}
.foot{{position:absolute;left:30px;top:1196px;width:1020px;height:140px;display:flex;align-items:center;gap:16px;z-index:5}}
.ph{{width:124px;height:128px;border-radius:14px;border:4px solid #fff;object-fit:cover;flex:none}}
.bd{{flex:none;display:flex;flex-direction:column;align-items:center;gap:6px}}
.badge{{background:{BADGE};color:#fff;font-family:A;font-size:38px;padding:0 18px 2px;border-radius:12px;line-height:1.15}}
.ig{{display:flex;align-items:center;gap:8px;font-family:P;font-weight:700;font-size:28px;color:{NAVY};line-height:1}}
.ig img{{width:32px;height:32px}}
.msg{{flex:1;background:{NAVY};color:#fff;border-radius:22px;height:124px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:25px;font-weight:700;line-height:1.25;padding:0 18px}}
.msg span{{color:#ffd98a}}
</style></head><body>
<div class="foto"></div>
<div class="top"><div class="hookw"><div class="hookb">Mandeln oder Maronen?</div><div class="hook">Mandeln oder Maronen?</div></div>
{T(['NUSS-CHECK'],96)}</div>
<div class="row">{karte('Gebrannte Mandeln','1 Tüte vom Markt, 125 g','ca. 646 kcal',RED)}<div class="vs">VS</div>{karte('Heiße Maronen','gleiche Menge, ohne Schale','ca. 290 kcal',GREEN)}</div>
<div class="foot"><img class="ph" src="{VN}"><div class="bd"><div class="badge">-50 kg</div><div class="ig"><img src="{S}/logos/ig_icon.png"><span>Fitmitkev</span></div></div>
<div class="msg"><div>Maronen kreuzweise einschneiden,<br>20–25 Min. bei 175 °C Umluft backen<br><span>Weniger als die Hälfte der Kalorien</span></div></div></div>
</body></html>"""
open(f'{D}/mw24b.html','w').write(H)
out=sys.argv[1]
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    pg.goto('file://'+f'{D}/mw24b.html'); pg.wait_for_timeout(700)
    pg.screenshot(path=f'{D}/_b.png'); b.close()
Image.open(f'{D}/_b.png').convert('RGB').save(out,quality=92); os.remove(f'{D}/_b.png'); os.remove(f'{D}/mw24b.html')
print('ok',out)
