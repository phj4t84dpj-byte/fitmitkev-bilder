# Letzter Bildschirm im Smartphone-CTA: Plan + 3 Rezeptbücher = 162 Rezepte (Kev Di 29.12., 17:19). Das „-50 KG“-Schild auf den Buchtiteln bleibt verdeckt.
from playwright.sync_api import sync_playwright
F='/home/claude/fitmitkev-bilder/tools/fonts'; V='/home/claude/fitmitkev-bilder/verkaufsseite'; D='/home/claude/ws/zach3/handy'
H=f'''<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:A;src:url("file://{F}/Anton-Regular.ttf")}}@font-face{{font-family:K;src:url("file://{F}/KaushanScript-Regular.ttf")}}@font-face{{font-family:P;src:url("file://{F}/Poppins-Bold.ttf")}}
*{{margin:0;box-sizing:border-box}}body{{width:258px;height:532px;overflow:hidden;background:radial-gradient(circle at 50% 40%,#2a59ad 0%,#163B7D 50%,#0f2247 100%);position:relative;color:#fff;text-align:center}}
.c{{position:absolute;left:0;width:258px}}.b{{position:absolute;border-radius:4px;overflow:hidden;box-shadow:0 7px 14px rgba(0,0,0,.45)}}.b img{{width:100%;display:block}}
</style><div class=c style="top:38px;font-family:K;font-size:25px;color:#f3c969">Alles in einem Paket:</div>
<div class=c style="top:66px;font-family:A;font-size:104px;line-height:1.16;color:#fff">162</div>
<div class=c style="top:180px;font-family:A;font-size:42px;line-height:1.1;color:#f3c969;letter-spacing:1px">REZEPTE</div>
<div class=b style="left:10px;top:258px;width:100px;height:104px;transform:rotate(-8deg)"><img src="file://{V}/cover-weihnachten.jpg"></div>
<div class=b style="left:148px;top:258px;width:100px;height:104px;transform:rotate(8deg)"><img src="file://{V}/festtag-cover-festtagskueche.jpg"></div>
<div class=b style="left:77px;top:246px;width:104px;height:108px"><img src="file://{V}/cover-wohlfuehlkueche.jpg"></div>
<div class=b style="left:71px;top:302px;width:116px;border:1.5px solid #c8a34b"><img src="file://{D}/seiten/p1.png"></div>
<div class=c style="top:478px;font-family:P;font-size:14.5px;line-height:1.3">30-Tage-Plan<br>+ 3 Rezeptbücher</div>'''
open('_paket.html','w').write(H)
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':258,'height':532},device_scale_factor=3); g.goto(f'file://{D}/_paket.html'); g.wait_for_timeout(500); g.screenshot(path='seiten/paket.png'); b.close()
