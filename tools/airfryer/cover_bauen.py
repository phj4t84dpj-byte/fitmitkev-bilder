# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "pillow"]
# ///
# Reel-Cover der Airfryer-Reihe im Stil 2 „Große Nummer“ (Kev Fr 1.1.2027, 15:02: „Stil 2 finde ich am besten“).
# Das Cover zeigt ein Standbild aus dem Rohvideo des Rezepts (keine neu erzeugten Essensfotos), oben die große gelbe Nummer mit „von 100“,
# unten den Namen des Gerichts in einer weißen Pille (eine oder zwei Zeilen). Format 1080 × 1920; Instagram zeigt im Profil nur die Mitte (3:4, y 240–1680),
# im Feed 4:5 (y 285–1635): alles Wichtige steht zwischen y 300 und y 1620.
# env RAW (Repo-Stand), ZIEL (Ordner auf HF), LISTE = JSON [{"nr":1,"name":["Pesto-Hähnchen"],"video":"airfryer/roh/R001k_A.mp4","t":[4.5,9.7,14.0]}, …]
#   Statt LISTE geht LISTE_DATEI = Pfad einer JSON-Datei im Repo (z. B. tools/airfryer/cover_wahl_a.json).
#   Mehrere Zeiten je Rezept = Auswahl-Lauf: es entstehen nur Bögen (jede Fassung mit Nummer und Sekunde beschriftet).
#   Genau eine Zeit je Rezept = fertiges Cover: <ZIEL>/Airfryer-Cover-NNN.jpg, dazu Übersichts-Bögen.
# env BOGEN = Name der Bögen (Standard „Cover-Bogen“), DRY=1 + FONTS=<Ordner>: Probe ohne Video und ohne Hochladen (graues Bild).
import os, json, subprocess
from PIL import Image, ImageDraw, ImageFont
DRY = os.environ.get("DRY") == "1"; Z = os.environ.get("ZIEL", "aus"); BOGEN = os.environ.get("BOGEN", "Cover-Bogen")
W, H = 1080, 1920; WEISS, SCHWARZ, GELB = (255, 255, 255), (0, 0, 0), (255, 214, 48)
HFU = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
if DRY:
    FO = os.environ["FONTS"] + "/"; os.makedirs(Z, exist_ok=True)
else:
    import requests, imageio_ffmpeg
    from huggingface_hub import HfApi
    FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"; RAW = os.environ["RAW"]; FO = ""
    def lade(u, p):
        r = requests.get(u, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
    for n in ("SofiaSans-ExtraBold.ttf", "DynaPuff-Bold.ttf"): lade(f"{RAW}/tools/fonts/{n}", n)
L = json.loads(os.environ["LISTE"]) if os.environ.get("LISTE") else requests.get(f"{RAW}/{os.environ['LISTE_DATEI']}", timeout=60).json()
def F(k, g): return ImageFont.truetype(FO + {"sofia": "SofiaSans-ExtraBold.ttf", "dyna": "DynaPuff-Bold.ttf"}[k], g)
def bild(t):
    if DRY:
        im = Image.new("RGB", (W, H), (150, 120, 90)); ImageDraw.Draw(im).ellipse((140, 700, 940, 1500), fill=(200, 150, 70)); return im
    subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", "v.mp4", "-frames:v", "1", "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}", "f.png"], check=True)
    return Image.open("f.png").convert("RGB")
def verlauf(im, y0, y1, staerke):
    # oben dunkel, läuft bis y1 aus (damit die Nummer auf jedem Bild lesbar ist)
    ov = Image.new("L", (1, H), 0)
    for y in range(H):
        if y < y0: ov.putpixel((0, y), round(255 * staerke))
        elif y <= y1: ov.putpixel((0, y), round(255 * staerke * (1 - (y - y0) / (y1 - y0)) ** 1.3))
    return Image.composite(Image.new("RGB", (W, H), SCHWARZ), im, ov.resize((W, H)))
def pille(d, zeilen):
    # weiße Pille mit dem Namen: eine Zeile bis 104 pt, zwei Zeilen bis 92 pt; Breite höchstens 82 % des Bildes
    g = 104 if len(zeilen) == 1 else 92
    while max(F("sofia", g).getlength(z) for z in zeilen) > W * (0.74 if len(zeilen) == 1 else 0.72): g -= 2
    f = F("sofia", g); b = max(f.getlength(z) for z in zeilen)
    if len(zeilen) == 1:
        y = 1500; d.rounded_rectangle((W / 2 - b / 2 - 56, y - 86, W / 2 + b / 2 + 56, y + 86), radius=86, fill=WEISS, outline=SCHWARZ, width=6)
        d.text((W / 2, y - 4), zeilen[0], font=f, fill=SCHWARZ, anchor="mm")
    else:
        ab = round(g * 1.08); y = 1476; h = ab + g + 76
        d.rounded_rectangle((W / 2 - b / 2 - 60, y - h / 2, W / 2 + b / 2 + 60, y + h / 2), radius=76, fill=WEISS, outline=SCHWARZ, width=6)
        d.text((W / 2, y - ab / 2 - 4), zeilen[0], font=f, fill=SCHWARZ, anchor="mm"); d.text((W / 2, y + ab / 2 - 4), zeilen[1], font=f, fill=SCHWARZ, anchor="mm")
    return g
def cover(nr, zeilen, t):
    im = verlauf(bild(t), 240, 900, 0.62); d = ImageDraw.Draw(im); s = str(nr)
    f = F("dyna", 430 if len(s) == 1 else 400)
    d.text((W / 2, 560), s, font=f, fill=WEISS, stroke_width=34, stroke_fill=WEISS, anchor="mm")
    d.text((W / 2, 560), s, font=f, fill=GELB, stroke_width=16, stroke_fill=SCHWARZ, anchor="mm")
    d.text((W / 2, 830), "von 100", font=F("dyna", 96), fill=WEISS, stroke_width=9, stroke_fill=SCHWARZ, anchor="mm")
    g = pille(d, zeilen); return im, g
zellen = []; fertig = all(len(r["t"]) == 1 for r in L)
for r in L:
    if not DRY: lade(HFU + r["video"], "v.mp4")
    for t in r["t"]:
        im, g = cover(r["nr"], r["name"], t)
        if fertig:
            n = f"Airfryer-Cover-{r['nr']:03d}.jpg"; im.save(n if not DRY else f"{Z}/{n}", quality=92)
            if not DRY: api.upload_file(path_or_fileobj=n, path_in_repo=f"{Z}/{n}", repo_id=REPO, repo_type="dataset")
        zellen.append((f"{r['nr']}" if fertig else f"{r['nr']} · {t:g} s", im.resize((270, 480), Image.LANCZOS) if not fertig else im.crop((0, 240, W, 1680)).resize((270, 360), Image.LANCZOS)))
    print("OK", r["nr"], " ".join(r["name"]), "Schrift", g, flush=True)
# Bögen: Auswahl-Lauf 8 Fassungen je Zeile (ganzes Cover), fertige Cover 10 je Zeile (so wie im Profil, 3:4)
sp = 10 if fertig else 8; je = 40; zh = (360 if fertig else 480) + 44
for b in range(0, len(zellen), je):
    teil = zellen[b:b + je]; zeil = (len(teil) + sp - 1) // sp
    sh = Image.new("RGB", (sp * 278 + 8, zeil * zh + 8), WEISS); d = ImageDraw.Draw(sh)
    for i, (lab, im) in enumerate(teil):
        x = 8 + (i % sp) * 278; y = 8 + (i // sp) * zh
        d.text((x + 135, y + 18), lab, font=F("sofia", 30), fill=SCHWARZ, anchor="mm"); sh.paste(im, (x, y + 38))
    n = f"{BOGEN}-{b // je + 1}.jpg"; sh.save(n if not DRY else f"{Z}/{n}", quality=88)
    if not DRY: api.upload_file(path_or_fileobj=n, path_in_repo=f"{Z}/{n}", repo_id=REPO, repo_type="dataset")
    print("BOGEN", n, sh.size, flush=True)
print("FERTIG", len(zellen), "Bilder", flush=True)
