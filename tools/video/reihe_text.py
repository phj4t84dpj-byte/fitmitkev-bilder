# Texteinblendungen für die Airfryer-Reihe (Kev So 27.12.2026: „100 Sattmacher Airfryer Rezepte ohne viel Schnickschnack“, „Rezept 1 von 100“; Untertitel in der normalen Reel-Schrift).
# Wird von tools/testreels/fassungen.py benutzt (Fassung mit "reihe": {...}), alle Zeiten kommen aus der Stimme.
#   Titel  = drei Zeilen oben ab dem ersten Bild; das gerade gesprochene Wort ist gelb. Danach bleibt nur das gelbe Schild „Rezept 1 von 100“ stehen, bis die Nummer gesprochen ist.
#   Liste  = Zutaten mit grünem Haken links oben, jede Zeile erscheint bei ihrem Wort (Vorbild: Kevs stärkstes Short „Nr. 7 von 50“).
# Lokal testen: python3 reihe_text.py probe.png  (Standbilder auf grauem Grund)
import subprocess, re
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); GELB, WEISS, GRUEN = (255, 212, 0, 255), (255, 255, 255, 255), (46, 190, 80, 255)
OBEN = 0.115            # Oberkante der Zutatenliste (Anteil der Höhe)
TITEL = 0.605           # Oberkante des Titels: im unteren Drittel, damit oben Kevs Schriftzug auf dem Airfryer und in der Mitte das Essen frei bleiben
def _masse(video):
    e = subprocess.run([FF, "-i", video], capture_output=True, text=True).stderr; m = re.search(r"Video:.*?(\d{3,4})x(\d{3,4})", e); return int(m.group(1)), int(m.group(2))
def _schrift(font, zeile, W, start, breite=0.90):
    gr = int(W * start)
    while ImageFont.truetype(font, gr).getlength(zeile) > W * breite: gr -= 1
    return ImageFont.truetype(font, gr)
def _wort(d, x, y, t, f, farbe): d.text((x, y), t, font=f, fill=farbe, stroke_width=max(3, f.size // 11), stroke_fill=(0, 0, 0, 255))
def titelbild(W, H, font, zeilen, schild, gelb=None, nur_schild=False):
    """zeilen = [[Wort, …], …] mit laufender Nummer über alle Zeilen; gelb = Nummer des gelben Worts."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); y = int(H * TITEL); n = 0
    if zeilen:
        for i, z in enumerate(zeilen):
            f = _schrift(font, " ".join(z), W, 0.088 if i < 2 else 0.062); x = (W - f.getlength(" ".join(z))) / 2
            for w in z:
                if not nur_schild: _wort(d, x, y, w, f, GELB if n == gelb else WEISS)
                x += f.getlength(w + " "); n += 1
            y += int(f.size * 1.20)
        y += int(W * 0.022)
    f = ImageFont.truetype(font, int(W * 0.066)); b = f.getlength(schild); px, py = int(W * 0.040), int(W * 0.014); x0 = (W - b) / 2 - px; h = int(f.size * 1.28)
    d.rounded_rectangle((x0, y, x0 + b + 2 * px, y + h + 2 * py), radius=int(W * 0.028), fill=GELB, outline=(0, 0, 0, 255), width=max(3, W // 240))
    d.text((W / 2, y + py + h / 2), schild, font=f, fill=(0, 0, 0, 255), anchor="mm"); return im
def listenbild(W, H, font, kopf, zeilen):
    """zeilen = schon sichtbare Zutaten."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x, y = int(W * 0.055), int(H * OBEN); f = ImageFont.truetype(font, int(W * 0.052)); k = ImageFont.truetype(font, int(W * 0.046))
    if kopf: _wort(d, x, y, kopf, k, GELB); y += int(k.size * 1.42)
    for z in zeilen:
        r = f.size * 0.44; cy = y + f.size * 0.70; d.ellipse((x, cy - r, x + 2 * r, cy + r), fill=GRUEN, outline=(0, 0, 0, 255), width=max(2, W // 300))
        d.line([(x + r * 0.52, cy + r * 0.02), (x + r * 0.88, cy + r * 0.40), (x + r * 1.48, cy - r * 0.38)], fill=WEISS, width=max(3, int(r * 0.30)), joint="curve")
        _wort(d, x + 2 * r + W * 0.020, y, z, f, WEISS); y += int(f.size * 1.36)
    return im
def reihe(video, aus, font, titel, schild, worte, liste=None, vor=0.06, ki=None):
    """titel = {"zeilen": [["100", "Sattmacher"], …]} (Wörter 0 … n-1 der Stimme), schild = {"text": "Rezept 1 von 100", "bis": Wortnummer}, liste = {"kopf": "Für 2 Portionen", "bis": Wortnummer oder None, "zeilen": [["2 EL Pesto", Wortnummer], …]}"""
    W, H = _masse(video); n = sum(len(z) for z in titel["zeilen"]); teile = []; g = [0.0] + [worte[i]["s"] for i in range(1, n)] + [worte[n - 1]["e"] + 0.10]
    for i in range(n): teile.append((titelbild(W, H, font, titel["zeilen"], schild["text"], gelb=i), g[i], g[i + 1]))
    ende = worte[schild["bis"]]["s"] - vor; teile.append((titelbild(W, H, font, titel["zeilen"], schild["text"], nur_schild=True), g[n], ende))
    for s in schild.get("weitere", []): teile.append((titelbild(W, H, font, titel["zeilen"], s["text"], nur_schild=True), worte[s["von"]]["s"] - vor, worte[s["bis"]]["s"] - vor))
    if liste:
        z = liste["zeilen"]; zt = [worte[i]["s"] - 0.04 for _, i in z] + [worte[liste["bis"]]["s"] - vor if liste.get("bis") is not None else 9e9]
        for i in range(len(z)): teile.append((listenbild(W, H, font, liste.get("kopf"), [a for a, _ in z[:i + 1]]), zt[i], zt[i + 1]))
    ein, flt, v = [], [], "[0:v]"
    for i, (im, a, b) in enumerate(teile): im.save(f"reihe{i}.png"); ein += ["-i", f"reihe{i}.png"]; flt.append(f"{v}[{i + 1}:v]overlay=0:0:enable='gte(t,{a:.3f})*lt(t,{b:.3f})'[r{i}]"); v = f"[r{i}]"
    r = subprocess.run([FF, "-y", "-loglevel", "error", "-i", video, *ein, "-filter_complex", ";".join(flt), "-map", v, "-map", "0:a?", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", aus], capture_output=True, text=True)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
    if ki: ki(aus)
    print("  Reihe:", " · ".join(f"{a:.2f}–{min(b, 999):.2f}" for _, a, b in teile), flush=True)
if __name__ == "__main__":
    import sys
    W, H = 720, 1280; F = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"; Z = [["100", "Sattmacher"], ["Airfryer", "Rezepte"], ["ohne", "viel", "Schnickschnack"]]
    B = [titelbild(W, H, F, Z, "Rezept 1 von 100", 1), titelbild(W, H, F, Z, "Rezept 1 von 100", nur_schild=True), listenbild(W, H, F, "Für 2 Portionen", ["2 Hähnchenbrustfilets", "2 EL grünes Pesto", "2 Tomaten", "125 g Mozzarella light", "16 Minuten, 180 °C"])]
    S = Image.new("RGB", (W * 3 + 20, H), "white")
    for i, b in enumerate(B): g = Image.new("RGBA", (W, H), (120, 125, 130, 255)); g.alpha_composite(b); S.paste(g.convert("RGB"), (i * (W + 10), 0))
    S.save(sys.argv[1])
