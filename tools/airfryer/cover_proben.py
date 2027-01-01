# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "pillow"]
# ///
# Reel-Cover (Thumbnail) für die Airfryer-Reihe: fünf Stil-Proben auf Standbildern aus dem Rohvideo des Rezepts (Kev Fr 1.1.2027, 12:33:
#   „Zeig mir bevor du das Thumbnail erstellst 5 verschiedene stile“). Keine neu erzeugten Essensfotos: das Cover zeigt, was im Video zu sehen ist.
# Format 1080 × 1920. Instagram zeigt im Profil nur die Mitte im Format 3:4 (1080 × 1440, y 240–1680), im Feed 4:5 (y 285–1635):
#   alle Texte stehen deshalb zwischen y 300 und y 1620.
# env RAW (Repo-Stand), VIDEO (HF-Link Rohvideo), ZIEL (Ordner auf HF), REZEPT = JSON {"nr":1,"name":"Pesto-Hähnchen","kcal":370,"farbe":[r,g,b],
#   "t":{"korb":1.55,"nah":14.3,"teller":8.8,"faeden":4.55,"nah2":13.3}}
import os, json, subprocess, requests, imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont
from huggingface_hub import HfApi
FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"; RAW = os.environ["RAW"]; Z = os.environ["ZIEL"]
R = json.loads(os.environ["REZEPT"]); T = R["t"]; NR = R["nr"]; NAME = R["name"]; KCAL = R["kcal"]; FARBE = tuple(R["farbe"])
W, H = 1080, 1920; WEISS, SCHWARZ, GELB, ROT = (255, 255, 255), (0, 0, 0), (255, 214, 48), (235, 64, 84)
def lade(u, p):
    r = requests.get(u, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
SCHRIFT = {"sofia": "SofiaSans-ExtraBold.ttf", "dyna": "DynaPuff-Bold.ttf", "barlow": "BarlowCondensed-ExtraBold.ttf", "serif": "DMSerifDisplay-Regular.ttf", "poppins": "Poppins-Bold.ttf"}
for k, n in SCHRIFT.items(): lade(f"{RAW}/tools/fonts/{n}", k + ".ttf")
lade(os.environ["VIDEO"], "v.mp4")
def F(k, g): return ImageFont.truetype(k + ".ttf", g)
def passt(k, txt, g, maxb):
    f = F(k, g)
    while f.getlength(txt) > maxb: g -= 2; f = F(k, g)
    return f
def bild(t):
    subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", "v.mp4", "-frames:v", "1", "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}", "f.png"], check=True)
    return Image.open("f.png").convert("RGB")
def text(d, xy, s, f, farbe=WEISS, rand=SCHWARZ, dick=None, anker="mm"):
    d.text(xy, s, font=f, fill=farbe, stroke_width=(max(3, round(f.size * 0.06)) if dick is None else dick), stroke_fill=rand, anchor=anker)
def verlauf(im, y0, y1, staerke=0.78, oben=False):
    # dunkler Verlauf zwischen y0 und y1 (unten dunkel; oben=True: oben dunkel)
    ov = Image.new("L", (1, H), 0)
    for y in range(H):
        if y0 <= y <= y1:
            a = (y - y0) / max(1, y1 - y0); a = (1 - a) if oben else a
            ov.putpixel((0, y), round(255 * staerke * a ** 1.3))
        elif (y > y1 and not oben) or (y < y0 and oben): ov.putpixel((0, y), round(255 * staerke))
    ov = ov.resize((W, H)); return Image.composite(Image.new("RGB", (W, H), SCHWARZ), im, ov)
def gedreht(im, zeichne, grad, mitte):
    # Text auf eigener Ebene zeichnen, drehen und einsetzen (für den Aufkleber-Look)
    e = Image.new("RGBA", (W, 700), (0, 0, 0, 0)); zeichne(ImageDraw.Draw(e)); e = e.rotate(grad, resample=Image.BICUBIC, expand=True)
    im.paste(e, (round(mitte[0] - e.width / 2), round(mitte[1] - e.height / 2)), e)

def stil1():
    # 1 „Wie im Video“: Reihen-Titel und rote Nummer genau wie in den ersten Sekunden des Reels, unten das Gericht
    im = bild(T["korb"]); d = ImageDraw.Draw(im); y = H * 0.205
    for z in ("100 Sattmacher", "Airfryer Rezepte"): text(d, (W / 2, y), z, passt("sofia", z, 94, W * 0.86)); y += H * 0.0495
    text(d, (W * 0.69, y + 8), f"{NR} von 100", F("dyna", 92), ROT, WEISS, 7)
    im2 = verlauf(im, 1250, 1700, 0.55); im.paste(im2); d = ImageDraw.Draw(im)
    text(d, (W / 2, 1470), NAME, passt("sofia", NAME, 118, W * 0.88))
    text(d, (W / 2, 1580), f"nur {KCAL} kcal", F("sofia", 84), GELB)
    return im
def stil2():
    # 2 „Große Nummer“: die Zahl ist das Cover, im Profil sieht man sofort die Reihe 1, 2, 3 …
    im = verlauf(bild(T["nah"]), 240, 900, 0.62, oben=True); d = ImageDraw.Draw(im)
    f = F("dyna", 430); d.text((W / 2, 560), str(NR), font=f, fill=WEISS, stroke_width=34, stroke_fill=WEISS, anchor="mm")
    d.text((W / 2, 560), str(NR), font=f, fill=GELB, stroke_width=16, stroke_fill=SCHWARZ, anchor="mm")
    text(d, (W / 2, 830), "von 100", F("dyna", 96), WEISS, SCHWARZ, 9)
    f = passt("sofia", NAME, 104, W * 0.74); b = f.getlength(NAME); y = 1500
    d.rounded_rectangle((W / 2 - b / 2 - 56, y - 86, W / 2 + b / 2 + 56, y + 86), radius=86, fill=WEISS, outline=SCHWARZ, width=6)
    d.text((W / 2, y - 4), NAME, font=f, fill=SCHWARZ, anchor="mm")
    return im
def stil3():
    # 3 „Banderole“: farbiges Band mit dem Gericht, oben links die Nummer, runder Kalorien-Kreis
    im = bild(T["teller"]); d = ImageDraw.Draw(im); y0, y1 = 1300, 1510
    d.rectangle((0, y0, W, y1), fill=FARBE); d.rectangle((0, y0 - 10, W, y0), fill=WEISS); d.rectangle((0, y1, W, y1 + 10), fill=WEISS)
    d.text((W / 2, (y0 + y1) / 2 - 4), NAME, font=passt("sofia", NAME, 128, W * 0.88), fill=WEISS, anchor="mm")
    s = f"Airfryer Rezept {NR} von 100"; f = F("sofia", 58); b = f.getlength(s)
    d.rounded_rectangle((60, y0 - 112, 60 + b + 64, y0 - 10), radius=24, fill=SCHWARZ); d.text((60 + 32 + b / 2, y0 - 63), s, font=f, fill=GELB, anchor="mm")
    cx, cy, r = 860, 470, 150
    d.ellipse((cx - r - 10, cy - r - 10, cx + r + 10, cy + r + 10), fill=WEISS); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GELB)
    d.text((cx, cy - 28), str(KCAL), font=F("sofia", 128), fill=SCHWARZ, anchor="mm"); d.text((cx, cy + 66), "kcal", font=F("sofia", 64), fill=SCHWARZ, anchor="mm")
    return im
def stil4():
    # 4 „Wie dein Aufkleber“: runde gelbe Schrift mit dickem Rand, leicht schräg, wie der Aufkleber auf dem Gerät
    im = bild(T["faeden"]); f = passt("dyna", NAME, 150, W * 0.84)
    def z(d):
        d.text((W / 2, 300), NAME, font=f, fill=WEISS, stroke_width=30, stroke_fill=WEISS, anchor="mm")
        d.text((W / 2, 300), NAME, font=f, fill=GELB, stroke_width=14, stroke_fill=SCHWARZ, anchor="mm")
        g = F("dyna", 76); s = f"Airfryer Rezept {NR} von 100"
        d.text((W / 2, 470), s, font=g, fill=WEISS, stroke_width=10, stroke_fill=SCHWARZ, anchor="mm")
    gedreht(im, z, 4, (W / 2, 560)); return im
def stil5():
    # 5 „Ruhig“: nur das Essen, unten eine schmale gelbe Zeile und der Name in Serifenschrift, ohne Ränder
    im = verlauf(bild(T["nah2"]), 1000, 1640, 0.86); d = ImageDraw.Draw(im)
    s = f"AIRFRYER REZEPT {NR} VON 100"; d.text((W / 2, 1330), s, font=F("barlow", 74), fill=GELB, anchor="mm")
    d.line((W / 2 - 170, 1386, W / 2 + 170, 1386), fill=GELB, width=5)
    d.text((W / 2, 1478), NAME, font=passt("serif", NAME, 150, W * 0.88), fill=WEISS, anchor="mm")
    d.text((W / 2, 1588), f"nur {KCAL} kcal", font=F("barlow", 70), fill=WEISS, anchor="mm")
    return im

NAMEN = ["Wie im Video", "Große Nummer", "Banderole", "Wie dein Aufkleber", "Ruhig"]
ims = []
for i, fn in enumerate((stil1, stil2, stil3, stil4, stil5), 1):
    im = fn(); n = f"Cover-Stil-{i}.jpg"; im.save(n, quality=92)
    api.upload_file(path_or_fileobj=n, path_in_repo=f"{Z}/{n}", repo_id=REPO, repo_type="dataset"); ims.append(im); print("OK", n, flush=True)
# Bogen: oben das ganze Cover (9:16), darunter der Ausschnitt, den das Instagram-Profil zeigt (3:4, Mitte)
w, h, hk, ab = 432, 768, 576, 26; sh = Image.new("RGB", (ab + 5 * (w + ab), 150 + h + 96 + hk + 40), WEISS); d = ImageDraw.Draw(sh)
for i, im in enumerate(ims):
    x = ab + i * (w + ab)
    d.text((x + w / 2, 50), f"Stil {i + 1}", font=F("sofia", 54), fill=SCHWARZ, anchor="mm"); d.text((x + w / 2, 108), NAMEN[i], font=F("sofia", 34), fill=(90, 90, 90), anchor="mm")
    sh.paste(im.resize((w, h), Image.LANCZOS), (x, 150))
    d.text((x + w / 2, 150 + h + 50), "so im Profil (3:4)", font=F("sofia", 34), fill=(90, 90, 90), anchor="mm")
    sh.paste(im.crop((0, 240, W, 1680)).resize((w, hk), Image.LANCZOS), (x, 150 + h + 96))
sh.save("bogen.jpg", quality=90); api.upload_file(path_or_fileobj="bogen.jpg", path_in_repo=f"{Z}/Cover-Stile-Bogen.jpg", repo_id=REPO, repo_type="dataset"); print("FERTIG", flush=True)
