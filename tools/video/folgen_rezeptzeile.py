# Facebook-Fassung der Folgen-Karte: ab 1,35 s (direkt nach dem Tipp auf „Folgen“; folgen_einbauen.py lässt das Schlussbild 0,8 s länger stehen, dann ist der letzte Untertitel schon weg) steht zusätzlich „Rezept im 1. Kommentar“
# an der Stelle der Untertitel (Mitte 75 %), gleicher Stil (Poppins Bold, 0.068, weiß mit schwarzem Rand, Betonung gelb).
# Liest folgen/Fitmitkev[_hoch]_folgen.mov (Profilbild steckt schon darin) und schreibt folgen/FitmitkevFB[_hoch]_folgen.mov.
# Im Einbau-Job (folgen_einbauen.py) dann seite "FitmitkevFB" bzw. "FitmitkevFB_hoch". Nur für Facebook (auf Instagram steht das Rezept in der Beschreibung).
import os, subprocess, shutil, sys
from PIL import Image, ImageDraw, ImageFont
HIER = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HIER, "..", ".."))
FONT = os.path.join(ROOT, "tools/fonts/Poppins-Bold.ttf"); GELB, WEISS = (255, 212, 0), (255, 255, 255)
def zeile(W, H, teile=(("Rezept im ", WEISS), ("1. Kommentar", GELB)), groesse=0.068, hoehe=0.75, schrift=FONT):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(schrift, int(W * groesse))
    b = sum(d.textlength(t, font=f) for t, _ in teile); x = (W - b) / 2; y = H * hoehe
    for t, c in teile: d.text((x, y), t, font=f, fill=c, anchor="lm", stroke_width=max(4, f.size // 9), stroke_fill=(0, 0, 0)); x += d.textlength(t, font=f)
    return im
def baue(quelle, ziel, start=1.35, fps=30, **stil):
    tmp = ziel + "_tmp"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", quelle, "-pix_fmt", "rgba", os.path.join(tmp, "f%03d.png")], check=True)
    n = sorted(os.listdir(tmp)); W, H = Image.open(os.path.join(tmp, n[0])).size; z = zeile(W, H, **stil)
    for i, f in enumerate(n):
        t = i / fps
        if t < start: continue
        k = min(1.0, (t - start) / 0.2); lay = z.copy(); lay.putalpha(lay.getchannel("A").point(lambda v: int(v * k)))
        im = Image.open(os.path.join(tmp, f)).convert("RGBA"); im.alpha_composite(lay); im.save(os.path.join(tmp, f))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(tmp, "f%03d.png"), "-c:v", "qtrle", "-pix_fmt", "argb", ziel], check=True)
    shutil.rmtree(tmp); print("OK", os.path.basename(ziel), len(n), "Bilder")
if __name__ == "__main__":
    for s in ("", "_hoch"): baue(os.path.join(ROOT, f"folgen/Fitmitkev{s}_folgen.mov"), os.path.join(ROOT, f"folgen/FitmitkevFB{s}_folgen.mov"))
    # Airfryer-Reihe (Kev Mo 28.12.2026, 11:55 und 12:02): Schrift Nr. 7 (DynaPuff) und oberhalb von Name, Text und Musik, an der Stelle der Untertitel (70 %, Kev 12:29)
    baue(os.path.join(ROOT, "folgen/Fitmitkev_folgen.mov"), os.path.join(ROOT, "folgen/FitmitkevFBair_folgen.mov"), schrift=os.path.join(ROOT, "tools/fonts/DynaPuff-Bold.ttf"), hoehe=1344 / 1920, groesse=0.070, teile=(("Rezept im ", WEISS), ("1. Kommentar", (255, 214, 48))))
