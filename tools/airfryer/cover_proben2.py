# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "pillow"]
# ///
# Reel-Cover (Thumbnail) für die Airfryer-Reihe, zweite Runde: zehn weitere Stil-Proben (Stil 6 bis 15) auf Standbildern aus dem Rohvideo
#   (Kev Fr 1.1.2027, 13:11: „Bitte erstelle 10 weitere stile möchte mehr input und dann entscheiden“). Stil 1 bis 5: cover_proben.py.
# Keine neu erzeugten Essensfotos: das Cover zeigt, was im Video zu sehen ist. Format 1080 × 1920; Instagram zeigt im Profil nur die Mitte
#   im Format 3:4 (y 240–1680), im Feed 4:5 (y 285–1635): alle Texte stehen deshalb zwischen y 300 und y 1620.
# env RAW (Repo-Stand), VIDEO (HF-Link Rohvideo), ZIEL (Ordner auf HF), REZEPT = JSON wie in cover_proben.py. DRY=1: ohne Video und ohne Hochladen (Probe-Hintergrund).
import os, json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
DRY = os.environ.get("DRY") == "1"
R = json.loads(os.environ["REZEPT"]); T = R["t"]; NR = R["nr"]; NAME = R["name"]; KCAL = R["kcal"]; FARBE = tuple(R["farbe"])
W, H = 1080, 1920; WEISS, SCHWARZ, GELB, ROT, CREME = (255, 255, 255), (0, 0, 0), (255, 214, 48), (235, 64, 84), (250, 244, 230)
SCHRIFT = {"sofia": "SofiaSans-ExtraBold.ttf", "dyna": "DynaPuff-Bold.ttf", "barlow": "BarlowCondensed-ExtraBold.ttf", "serif": "DMSerifDisplay-Regular.ttf", "poppins": "Poppins-Bold.ttf",
           "anton": "Anton-Regular.ttf", "fredoka": "Fredoka-Bold.ttf", "kaushan": "KaushanScript-Regular.ttf", "patrick": "PatrickHand-Regular.ttf", "marker": "PermanentMarker-Regular.ttf",
           "shrik": "Shrikhand-Regular.ttf", "poppins2": "Poppins-SemiBold.ttf"}
if DRY:
    FD = os.environ["FONTS"]
    def F(k, g): return ImageFont.truetype(f"{FD}/{SCHRIFT[k]}", g)
else:
    import requests, imageio_ffmpeg
    from huggingface_hub import HfApi
    FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"; RAW = os.environ["RAW"]; Z = os.environ["ZIEL"]
    def lade(u, p):
        r = requests.get(u, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
    for k, n in SCHRIFT.items(): lade(f"{RAW}/tools/fonts/{n}", k + ".ttf")
    lade(os.environ["VIDEO"], "v.mp4")
    def F(k, g): return ImageFont.truetype(k + ".ttf", g)
def passt(k, txt, g, maxb):
    f = F(k, g)
    while f.getlength(txt) > maxb: g -= 2; f = F(k, g)
    return f
def bild(t):
    if DRY:
        im = Image.linear_gradient("L").resize((W, H)).convert("RGB"); d = ImageDraw.Draw(im)
        d.ellipse((190, 700, 890, 1400), fill=(196, 140, 70)); d.ellipse((330, 840, 750, 1260), fill=(120, 150, 60)); return im
    subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", "v.mp4", "-frames:v", "1", "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}", "f.png"], check=True)
    return Image.open("f.png").convert("RGB")
def text(d, xy, s, f, farbe=WEISS, rand=SCHWARZ, dick=None, anker="mm"):
    d.text(xy, s, font=f, fill=farbe, stroke_width=(max(3, round(f.size * 0.06)) if dick is None else dick), stroke_fill=rand, anchor=anker)
def verlauf(im, y0, y1, staerke=0.78, oben=False):
    ov = Image.new("L", (1, H), 0)
    for y in range(H):
        if y0 <= y <= y1:
            a = (y - y0) / max(1, y1 - y0); a = (1 - a) if oben else a
            ov.putpixel((0, y), round(255 * staerke * a ** 1.3))
        elif (y > y1 and not oben) or (y < y0 and oben): ov.putpixel((0, y), round(255 * staerke))
    ov = ov.resize((W, H)); return Image.composite(Image.new("RGB", (W, H), SCHWARZ), im, ov)
def dunkler(im, a): return Image.blend(im, Image.new("RGB", im.size, SCHWARZ), a)
def gedreht(im, zeichne, grad, mitte, hoehe=700, breite=W):
    e = Image.new("RGBA", (breite, hoehe), (0, 0, 0, 0)); zeichne(ImageDraw.Draw(e)); e = e.rotate(grad, resample=Image.BICUBIC, expand=True)
    im.paste(e, (round(mitte[0] - e.width / 2), round(mitte[1] - e.height / 2)), e)
def kasten(d, cx, cy, s, f, grund=WEISS, farbe=SCHWARZ, px=40, py=22, radius=28, rand=None):
    b = f.getlength(s); h = f.size
    d.rounded_rectangle((cx - b / 2 - px, cy - h / 2 - py, cx + b / 2 + px, cy + h / 2 + py), radius=radius, fill=grund, outline=rand, width=5 if rand else 0)
    d.text((cx, cy - h * 0.04), s, font=f, fill=farbe, anchor="mm")
def zwei(name):
    # Name in zwei Zeilen: am Bindestrich oder am Leerzeichen nahe der Mitte
    if len(name) <= 9: return [name]
    k = [i for i, c in enumerate(name) if c in "- "]
    if not k: return [name]
    i = min(k, key=lambda i: abs(i - len(name) / 2))
    return [name[:i + 1].strip(), name[i + 1:].strip()]
GROSS = NAME.upper().replace("ß", "SS"); REIHE = f"Airfryer Rezept {NR} von 100"

def stil6():
    # 6 „Weiße Kästen“: Text in weißen Kästen wie bei TikTok-Untertiteln, die Kalorien im gelben Kasten
    im = bild(T["faeden"]); d = ImageDraw.Draw(im); f = passt("poppins", NAME, 96, W * 0.78)
    kasten(d, W / 2, 400, NAME, f); kasten(d, W / 2, 400 + f.size + 52, "aus dem Airfryer", F("poppins", min(f.size, 80)))
    kasten(d, W / 2, 400 + 2 * f.size + 110, f"nur {KCAL} kcal", F("poppins", 84), GELB)
    kasten(d, W / 2, 1540, f"Rezept {NR} von 100", F("poppins2", 60), SCHWARZ, WEISS, 44, 24, 60)
    return im
def stil7():
    # 7 „Gelber Kopf“: gelbe Fläche oben wie bei einer Zeitschrift, Name groß in schmalen Großbuchstaben
    im = bild(T["teller"]); d = ImageDraw.Draw(im); d.rectangle((0, 0, W, 660), fill=GELB); d.rectangle((0, 660, W, 674), fill=SCHWARZ)
    d.text((W / 2, 352), REIHE.upper(), font=F("barlow", 66), fill=SCHWARZ, anchor="mm")
    d.text((W / 2, 510), GROSS, font=passt("anton", GROSS, 210, W * 0.9), fill=SCHWARZ, anchor="mm")
    kasten(d, W / 2, 1540, f"nur {KCAL} kcal", F("sofia", 84), WEISS, SCHWARZ, 50, 26, 70, SCHWARZ)
    return im
def stil8():
    # 8 „Foto-Karte“: das Standbild als Sofortbild mit weißem Rand, leicht schräg, Name in Schreibschrift
    q = bild(T["nah"]); im = dunkler(q.filter(ImageFilter.GaussianBlur(28)), 0.45)
    kw, kh = 880, 1250; k = Image.new("RGBA", (kw + 60, kh + 60), (0, 0, 0, 0)); kd = ImageDraw.Draw(k)
    kd.rounded_rectangle((30, 30, 30 + kw, 30 + kh), radius=14, fill=CREME)
    fw, fh = kw - 90, 900; k.paste(q.crop((120, 420, 960, 420 + round(840 * fh / fw))).resize((fw, fh), Image.LANCZOS), (30 + 45, 30 + 45))
    kd.text((30 + kw / 2, 30 + 45 + fh + 110), NAME, font=passt("kaushan", NAME, 124, kw * 0.86), fill=(30, 30, 30), anchor="mm")
    kd.text((30 + kw / 2, 30 + 45 + fh + 228), f"{REIHE} · nur {KCAL} kcal", font=passt("patrick", f"{REIHE} · nur {KCAL} kcal", 58, kw * 0.88), fill=(95, 95, 95), anchor="mm")
    sch = Image.new("RGBA", k.size, (0, 0, 0, 0)); ImageDraw.Draw(sch).rounded_rectangle((42, 48, 42 + kw, 48 + kh), radius=14, fill=(0, 0, 0, 120)); sch = sch.filter(ImageFilter.GaussianBlur(14))
    for e in (sch, k):
        e = e.rotate(-2.5, resample=Image.BICUBIC, expand=True); im.paste(e, (round(W / 2 - e.width / 2), round(960 - e.height / 2)), e)
    return im
def stil9():
    # 9 „Große Kalorien“: die Kalorienzahl ist das Cover
    im = verlauf(verlauf(bild(T["nah"]), 240, 960, 0.6, oben=True), 1180, 1660, 0.7); d = ImageDraw.Draw(im); f = F("anton", 400)
    d.text((W / 2, 580), str(KCAL), font=f, fill=GELB, stroke_width=14, stroke_fill=SCHWARZ, anchor="mm")
    text(d, (W / 2, 850), "Kalorien", F("anton", 120), WEISS, SCHWARZ, 8)
    text(d, (W / 2, 1440), NAME, passt("sofia", NAME, 116, W * 0.88)); text(d, (W / 2, 1560), REIHE, F("sofia", 60), GELB)
    return im
def stil10():
    # 10 „Halb und halb“: oben helle Fläche mit dem Text, unten das Essen
    q = bild(T["nah2"]); im = Image.new("RGB", (W, H), CREME); im.paste(q.crop((0, 500, W, 1460)), (0, 960)); d = ImageDraw.Draw(im); d.rectangle((0, 948, W, 960), fill=FARBE)
    d.text((W / 2, 362), f"Rezept {NR} von 100", font=F("dyna", 80), fill=ROT, anchor="mm")
    z = zwei(NAME); f = min((passt("serif", x, 164, W * 0.88) for x in z), key=lambda f: f.size); y = 520 if len(z) == 2 else 600
    for x in z: d.text((W / 2, y), x, font=f, fill=(25, 25, 25), anchor="mm"); y += f.size * 0.98
    kasten(d, W / 2, 868, f"nur {KCAL} kcal", F("sofia", 70), FARBE, WEISS, 44, 18, 60)
    return im
def stil11():
    # 11 „Stempel“: runder roter Stempel mit der Nummer, unten der Name auf dunklem Feld
    im = bild(T["korb"]); r = 200
    def z(d):
        c = 260; d.ellipse((c - r - 14, c - r - 14, c + r + 14, c + r + 14), fill=WEISS); d.ellipse((c - r, c - r, c + r, c + r), fill=ROT)
        d.ellipse((c - r + 16, c - r + 16, c + r - 16, c + r - 16), outline=WEISS, width=5)
        d.text((c, c - 112), "REZEPT", font=F("barlow", 64), fill=WEISS, anchor="mm"); d.text((c, c + 2), str(NR), font=F("dyna", 170), fill=WEISS, anchor="mm")
        d.text((c, c + 120), "VON 100", font=F("barlow", 64), fill=WEISS, anchor="mm")
    gedreht(im, z, 12, (800, 520), 520, 520)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).rounded_rectangle((60, 1330, W - 60, 1620), radius=40, fill=(0, 0, 0, 170)); im.paste(ov, (0, 0), ov); d = ImageDraw.Draw(im)
    d.text((W / 2, 1436), NAME, font=passt("fredoka", NAME, 124, W * 0.8), fill=WEISS, anchor="mm"); d.text((W / 2, 1552), f"nur {KCAL} kcal", font=F("fredoka", 76), fill=GELB, anchor="mm")
    return im
def stil12():
    # 12 „Schwarzer Balken“: unten ein schwarzer Balken, links die Nummer groß, rechts der Name
    im = bild(T["teller"]); d = ImageDraw.Draw(im); d.rectangle((0, 1330, W, H), fill=(14, 14, 14)); d.rectangle((0, 1322, W, 1330), fill=GELB)
    n = f"{NR:02d}"; f = F("anton", 230); d.text((64, 1484), n, font=f, fill=GELB, anchor="lm"); x = 64 + f.getlength(n) + 34
    d.rectangle((x, 1388, x + 5, 1580), fill=WEISS); x += 38
    d.text((x, 1440), GROSS, font=passt("anton", GROSS, 124, W - x - 50), fill=WEISS, anchor="lm")
    s = f"AIRFRYER · NUR {KCAL} KCAL"; d.text((x, 1548), s, font=passt("barlow", s, 62, W - x - 50), fill=(215, 215, 215), anchor="lm")
    return im
def stil13():
    # 13 „Plakat“: Name riesig in Großbuchstaben mitten im Bild
    im = dunkler(bild(T["nah"]), 0.42); d = ImageDraw.Draw(im); z = zwei(GROSS); f = min((passt("anton", x, 270, W * 0.9) for x in z), key=lambda f: f.size)
    hz = f.size * 1.08; y = 930 - hz * (len(z) - 1) / 2
    d.text((W / 2, y - hz * 0.5 - 90), REIHE.upper(), font=F("barlow", 70), fill=GELB, anchor="mm")
    for x in z: d.text((W / 2, y), x, font=f, fill=WEISS, anchor="mm"); y += hz
    s = f"NUR {KCAL} KCAL"; g = F("barlow", 96); yy = y - hz * 0.5 + 70; d.text((W / 2, yy), s, font=g, fill=WEISS, anchor="mm")
    d.rectangle((W / 2 - g.getlength(s) / 2, yy + 58, W / 2 + g.getlength(s) / 2, yy + 68), fill=GELB)
    return im
def stil14():
    # 14 „Textmarker“: wie mit dem Filzstift geschrieben, die Kalorien gelb markiert, leicht schräg
    im = verlauf(bild(T["faeden"]), 1020, 1660, 0.6); f = passt("marker", NAME, 136, W * 0.86)
    def z(d):
        d.text((W / 2, 150), NAME, font=f, fill=WEISS, stroke_width=10, stroke_fill=SCHWARZ, anchor="mm")
        s = f"nur {KCAL} kcal"; g = F("marker", 104); b = g.getlength(s)
        d.polygon([(W / 2 - b / 2 - 40, 262), (W / 2 + b / 2 + 34, 250), (W / 2 + b / 2 + 46, 384), (W / 2 - b / 2 - 30, 396)], fill=GELB)
        d.text((W / 2, 320), s, font=g, fill=SCHWARZ, anchor="mm")
        d.text((W / 2, 470), REIHE, font=F("patrick", 70), fill=WEISS, stroke_width=6, stroke_fill=SCHWARZ, anchor="mm")
    gedreht(im, z, 3, (W / 2, 1330), 560); return im
def stil15():
    # 15 „Gelber Rahmen“: gelber Rahmen um das Bild, oben eine Lasche mit der Nummer
    im = verlauf(bild(T["nah2"]), 1150, 1650, 0.68); d = ImageDraw.Draw(im)
    d.rounded_rectangle((34, 276, W - 34, 1644), radius=46, outline=GELB, width=24)
    s = f"{NR} von 100"; f = F("dyna", 78); b = f.getlength(s); d.rounded_rectangle((W / 2 - b / 2 - 60, 276, W / 2 + b / 2 + 60, 420), radius=40, fill=GELB)
    d.text((W / 2, 344), s, font=f, fill=SCHWARZ, anchor="mm")
    text(d, (W / 2, 1420), NAME, passt("shrik", NAME, 128, W * 0.82), WEISS, SCHWARZ, 8); d.text((W / 2, 1548), f"nur {KCAL} kcal", font=F("poppins2", 68), fill=GELB, anchor="mm")
    return im

NAMEN = ["Weiße Kästen", "Gelber Kopf", "Foto-Karte", "Große Kalorien", "Halb und halb", "Stempel", "Schwarzer Balken", "Plakat", "Textmarker", "Gelber Rahmen"]
ims = []
for i, fn in enumerate((stil6, stil7, stil8, stil9, stil10, stil11, stil12, stil13, stil14, stil15), 6):
    im = fn(); n = f"Cover-Stil-{i}.jpg"; im.save(n, quality=92); ims.append(im)
    if not DRY: api.upload_file(path_or_fileobj=n, path_in_repo=f"{Z}/{n}", repo_id=REPO, repo_type="dataset")
    print("OK", n, flush=True)
# Zwei Bögen mit je fünf Stilen: oben das ganze Cover (9:16), darunter der Ausschnitt, den das Instagram-Profil zeigt (3:4, Mitte)
w, h, hk, ab = 432, 768, 576, 26
for b in range(2):
    sh = Image.new("RGB", (ab + 5 * (w + ab), 150 + h + 96 + hk + 40), WEISS); d = ImageDraw.Draw(sh)
    for j in range(5):
        im = ims[b * 5 + j]; x = ab + j * (w + ab); nr = 6 + b * 5 + j
        d.text((x + w / 2, 50), f"Stil {nr}", font=F("sofia", 54), fill=SCHWARZ, anchor="mm"); d.text((x + w / 2, 108), NAMEN[nr - 6], font=F("sofia", 34), fill=(90, 90, 90), anchor="mm")
        sh.paste(im.resize((w, h), Image.LANCZOS), (x, 150))
        d.text((x + w / 2, 150 + h + 50), "so im Profil (3:4)", font=F("sofia", 34), fill=(90, 90, 90), anchor="mm")
        sh.paste(im.crop((0, 240, W, 1680)).resize((w, hk), Image.LANCZOS), (x, 150 + h + 96))
    n = f"Cover-Stile-Bogen-{b + 2}.jpg"; sh.save(n, quality=90)
    if not DRY: api.upload_file(path_or_fileobj=n, path_in_repo=f"{Z}/{n}", repo_id=REPO, repo_type="dataset")
print("FERTIG", flush=True)
