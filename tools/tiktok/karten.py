# -*- coding: utf-8 -*-
# Karten und Kopf-Bänder für die TikToks „3 Rezepte in einem Video“ (Kev So 27.12.2026, 11:45: „Plane bitte alle Viralen Reels die wir bisher hatten auch für Tiktok ein, 3 Rezepte immer für …“).
#   Je Rezept eine Zutaten-Karte (liegt am Ende des Rezepts in der oberen Bildhälfte, darunter das fertige Gericht; rechts unten bleibt Platz für die TikTok-Knöpfe) und ein kleines Band oben:
#   im ersten Rezept das Thema („3 Reste, 3 neue Gerichte“), danach „Rezept 2 von 3“ und „Rezept 3 von 3“. Farben und Schriften wie die Buch-Karten, aber ohne Buch.
#   python3 karten.py <Set>   → karten/<Set>_band1..3.png, karten/<Set>_karte1..3.png (1440×2560, durchsichtig) und karten/<Set>_vorschau.jpg
import sys, os, json
from PIL import Image
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); F = '/home/claude/fitmitkev-bilder/tools/fonts'
BLAU, ROT, CREME, GOLD, GELB, TXT = '#163B7D', '#C1202B', '#fcf6ea', '#c8a34b', '#f3c969', '#262626'
KOPF = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:A;src:url("file://{F}/Anton-Regular.ttf")}}
@font-face{{font-family:K;src:url("file://{F}/KaushanScript-Regular.ttf")}}
@font-face{{font-family:P;font-weight:600;src:url("file://{F}/Poppins-SemiBold.ttf")}}
@font-face{{font-family:P;font-weight:700;src:url("file://{F}/Poppins-Bold.ttf")}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:720px;height:1280px;background:transparent;font-family:P;font-weight:600;color:{TXT};overflow:hidden}}
.band{{position:absolute;left:0;top:98px;width:720px;display:flex;justify-content:center}}
.band div{{background:{BLAU};color:#fff;border:3px solid {GOLD};border-radius:999px;font-weight:700;font-size:30px;line-height:1;padding:12px 26px 13px;white-space:nowrap;box-shadow:0 6px 16px rgba(0,0,0,.45)}}
.hook{{position:absolute;left:20px;top:176px;width:680px;text-align:center;font-weight:700;font-size:46px;line-height:1.14;color:#fff;-webkit-text-stroke:10px #111;paint-order:stroke fill;filter:drop-shadow(0 4px 8px rgba(0,0,0,.45))}}
.karte{{position:absolute;left:34px;top:112px;width:652px;background:{CREME};border-radius:26px;border:4px solid {GOLD};box-shadow:0 14px 34px rgba(0,0,0,.45);overflow:hidden}}
.oben{{position:relative;height:108px;background:{BLAU};border-bottom:5px solid {GOLD}}}
.nr{{position:absolute;left:26px;top:3px;font-family:K;font-size:29px;color:{GELB};transform:rotate(-2deg);transform-origin:left center;white-space:nowrap}}
.tit{{position:absolute;left:24px;top:46px;font-family:A;font-size:46px;color:#fff;line-height:1;letter-spacing:.6px;white-space:nowrap}}
.kcal{{position:absolute;right:20px;top:22px;background:{ROT};color:#fff;border-radius:18px;padding:7px 18px 8px;text-align:center;font-weight:700;font-size:31px;line-height:1.05;box-shadow:0 4px 10px rgba(0,0,0,.35)}}
.kcal small{{display:block;font-size:17px;font-weight:600}}
.in{{padding:16px 26px 20px}}
.z1{{font-size:21px;color:{BLAU};font-weight:700}}
.z2{{font-size:21px;color:{ROT};font-weight:700;margin-top:9px}}
ul{{list-style:none;display:grid;grid-template-columns:1fr 1fr;column-gap:18px;row-gap:3px;margin-top:5px}}
li{{font-size:19.5px;line-height:1.32;padding-left:19px;position:relative}}
li:before{{content:"";position:absolute;left:2px;top:10px;width:9px;height:9px;border-radius:50%;background:{GOLD}}}
li.breit{{grid-column:1/3}}
.fuss{{margin-top:11px;font-size:18px;color:#5b6475}}
</style></head><body>'''
def band(t, hook=''): return KOPF + f'<div class="band"><div>{t}</div></div>' + (f'<div class="hook">{hook}</div>' if hook else '') + '</body></html>'   # hook = Titelzeile für Reels, in deren Bild oben noch kein Text steht
def karte(i, r, n=3):
    li = ''.join(f'<li{" class=breit" if z.startswith("!") else ""}>{z.lstrip("!")}</li>' for z in r['zutaten'])
    return KOPF + (f'<div class="karte"><div class="oben"><div class="nr">Rezept {i} von {n}</div><div class="tit">{r["titel"]}</div><div class="kcal">{r["kcal"]} kcal<small>statt {r["vs"]}</small></div></div>'
                   f'<div class="in"><div class="z1">{r["portion"]} · {r["eiweiss"]} g Eiweiß</div><div class="z2">Zutaten für {r["menge"]}</div><ul>{li}</ul><div class="fuss">Die Schritte stehen unten im Text.</div></div></div></body></html>')
if __name__ == '__main__':
    name = sys.argv[1]; S = json.load(open(f'{D}/sets.json', encoding='utf-8'))[name]
    os.makedirs(D + '/karten', exist_ok=True); aus = []; N = len(S['rezepte'])
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 720, 'height': 1280}, device_scale_factor=2)
        seiten = [(f'band{i}', band(S['thema'] if i == 1 else f'Rezept {i} von {N}', r.get('hook', ''))) for i, r in enumerate(S['rezepte'], 1)] + [(f'karte{i}', karte(i, r, N)) for i, r in enumerate(S['rezepte'], 1)]
        for n, h in seiten:
            hp = f'{D}/karten/_{n}.html'; open(hp, 'w', encoding='utf-8').write(h); pg.goto('file://' + hp); pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(200)
            assert pg.evaluate("document.fonts.check('50px A') && document.fonts.check('34px K') && document.fonts.check('700 25px P')") or 'band' in n, 'Schrift fehlt'
            if n.startswith('karte'):
                m = pg.evaluate("(()=>{const k=document.querySelector('.karte').getBoundingClientRect(),t=document.querySelector('.tit').getBoundingClientRect(),c=document.querySelector('.kcal').getBoundingClientRect();return [k.bottom,t.right,c.left]})()")
                assert m[0] <= 590, (n, 'Karte reicht zu tief', m); assert m[1] < m[2] - 6, (n, 'Titel stößt an die Zahl', m); print(n, 'Karte bis', round(m[0]), 'px, Titel bis', round(m[1]), 'Zahl ab', round(m[2]))
            z = f'{D}/karten/{name}_{n}.png'; pg.screenshot(path=z, omit_background=True); im = Image.open(z); assert im.size == (1440, 2560) and im.mode == 'RGBA'; aus.append(z); os.remove(hp)
        b.close()
    g = Image.new('RGB', (len(aus) * 370, 640), (120, 120, 120))
    for i, z in enumerate(aus): t = Image.open(z).resize((360, 640), Image.LANCZOS); g.paste(t, (i * 370 + 5, 0), t)
    g.save(f'{D}/karten/{name}_vorschau.jpg', quality=90)
