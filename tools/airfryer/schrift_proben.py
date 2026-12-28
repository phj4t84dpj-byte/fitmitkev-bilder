# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "pillow"]
# ///
# Zehn Schrift-Entwürfe für die Airfryer-Reihe (Kev Mo 28.12.2026, 11:55: „10 verschiedene schrift arten und Kombinationen … kein ai slop, gut lesbar aber keine schrift ist in der no go zone bei insta & Facebook“).
# Freie Fläche nach Metas Reels-Vorgabe (oben 14 %, unten 35 %, seitlich je 6 %): x 65–1015, y 270–1248 bei 1080 × 1920. Jeder Entwurf prüft sich selbst und bricht ab, wenn ein Pixel außerhalb liegt.
# Lokal: python3 schrift_proben.py lokal <hintergrund.jpg> <ordner>   ·  Als HF-Job: env RAW, VIDEO, T1 (Titel-Bild), T2 (Untertitel-Bild), ZIEL
import os, sys, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W, H = 1080, 1920; X0, X1, Y0, Y1 = 65, 1015, 270, 1248
WEISS, SCHWARZ, GELB, CREME = (255, 255, 255), (0, 0, 0), (255, 214, 48), (255, 243, 219)
FN = ["SofiaSans-ExtraBold", "DynaPuff-Bold", "Anton-Regular", "PermanentMarker-Regular", "DMSerifDisplay-Regular", "PatrickHand-Regular", "Fredoka-Bold", "Shrikhand-Regular", "BarlowCondensed-ExtraBold"]
SO, DY, AN, MA, DM, PA, FR, SH, BA = FN
ORT = "."
def F(n, g): return ImageFont.truetype(f"{ORT}/{n}.ttf", g)
def leer(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def text(im, t, x, y, font, gr, farbe, rand=None, dick=0, anker="mm", schatten=0, maxb=930, dreh=0):
    f = F(font, gr)
    while f.getlength(t) + 2 * dick > maxb: gr -= 1; f = F(font, gr)
    e = leer(); d = ImageDraw.Draw(e)
    if rand: d.text((x, y), t, font=f, fill=rand + (255,), stroke_width=dick, stroke_fill=rand + (255,), anchor=anker)
    d.text((x, y), t, font=f, fill=farbe + (255,), anchor=anker)
    if dreh: e = e.rotate(dreh, Image.BICUBIC, center=(x, y))
    if schatten:
        s = Image.new("L", (W, H), 0); s.paste(e.getchannel("A"), (0, round(gr * 0.05))); s = s.filter(ImageFilter.GaussianBlur(gr * 0.11)).point(lambda v: min(255, int(v * schatten))); o = leer(); o.putalpha(s); im.alpha_composite(o)
    im.alpha_composite(e); return gr
def kasten(im, t, x, y, font, gr, farbe, grund, px=34, py=16, r=18, dreh=0, alpha=255, maxb=930, extra=None):
    f = F(font, gr)
    while f.getlength(t) + 2 * px > maxb: gr -= 1; f = F(font, gr)
    b = f.getlength(t); a = f.getbbox("Hgä", anchor="ls"); h = a[3] - a[1]; e = leer(); d = ImageDraw.Draw(e); q = (x - b / 2 - px, y - h / 2 - py, x + b / 2 + px, y + h / 2 + py)
    d.rounded_rectangle(q, radius=r, fill=grund + (alpha,))
    if extra: extra(d, q)
    d.text((x, y + h / 2 - a[3]), t, font=f, fill=farbe + (255,), anchor="ms")
    if dreh: e = e.rotate(dreh, Image.BICUBIC, center=(x, y))
    s = Image.new("L", (W, H), 0); s.paste(e.getchannel("A"), (0, 8)); s = s.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.35)); o = leer(); o.putalpha(s); im.alpha_composite(o); im.alpha_composite(e)
A, B, C, N, U = "100 Sattmacher", "Airfryer Rezepte", "ohne viel Schnickschnack", "Rezept 1 von 100", "Pesto-Hähnchen mit"
M = W / 2; UY = 1168
def e1(i, u):      # Instagram schlicht
    text(i, A, M, 345, SO, 112, WEISS, SCHWARZ, 7); text(i, B, M, 455, SO, 112, WEISS, SCHWARZ, 7); text(i, C, M, 553, SO, 84, WEISS, SCHWARZ, 6); text(i, N, M, 652, SO, 84, GELB, SCHWARZ, 6)
    text(u, U, M, UY, SO, 88, WEISS, SCHWARZ, 6, maxb=800)
def e2(i, u):      # weiße Etiketten
    kasten(i, "100 Sattmacher Airfryer", M, 345, SO, 80, (20, 20, 20), WEISS); kasten(i, "Rezepte ohne viel", M, 457, SO, 80, (20, 20, 20), WEISS); kasten(i, "Schnickschnack", M, 569, SO, 80, (20, 20, 20), WEISS); kasten(i, N, M, 690, SO, 66, WEISS, (20, 20, 20))
    kasten(u, U, M, UY, SO, 72, (20, 20, 20), WEISS, maxb=820)
def e3(i, u):      # Filzstift
    text(i, A, M, 350, MA, 106, WEISS, schatten=1.6, dreh=2); text(i, B, M, 468, MA, 100, WEISS, schatten=1.6, dreh=2); text(i, C, M, 570, MA, 66, WEISS, schatten=1.7, dreh=2); text(i, N, M + 40, 672, MA, 78, GELB, schatten=1.7, dreh=2)
    e = leer(); d = ImageDraw.Draw(e); random.seed(4); p = [(M - 270 + k * 31, 735 - k * 1.0 + 5 * math.sin(k * 0.7)) for k in range(21)]; d.line(p, fill=GELB + (255,), width=9, joint="curve"); i.alpha_composite(e)
    text(u, U, M, UY, MA, 74, WEISS, schatten=1.8, maxb=800)
def e4(i, u):      # Plakat
    text(i, "100 SATTMACHER", M, 352, AN, 134, WEISS, schatten=1.5); text(i, "AIRFRYER REZEPTE", M, 494, AN, 118, WEISS, schatten=1.5); text(i, "OHNE VIEL SCHNICKSCHNACK", M, 602, AN, 70, WEISS, schatten=1.6); kasten(i, "REZEPT 1 VON 100", M, 698, AN, 56, (20, 20, 20), GELB, px=28, py=12, r=4)
    text(u, "PESTO-HÄHNCHEN MIT", M, UY, AN, 88, WEISS, schatten=1.8, maxb=800)
def e5(i, u):      # Kochbuch
    text(i, A, M, 350, DM, 128, CREME, schatten=1.7); text(i, B, M, 474, DM, 116, CREME, schatten=1.7); text(i, C, M, 578, DM, 72, CREME, schatten=1.8)
    e = leer(); d = ImageDraw.Draw(e); d.line((M - 360, 678, M - 265, 678), fill=CREME + (255,), width=4); d.line((M + 265, 678, M + 360, 678), fill=CREME + (255,), width=4); i.alpha_composite(e); text(i, N, M, 672, DM, 66, CREME, schatten=1.8)
    text(u, U, M, UY, DM, 84, CREME, schatten=1.9, maxb=800)
def e6(i, u):      # Einkaufszettel
    e = leer(); d = ImageDraw.Draw(e); x0, y0, x1, y1 = 150, 318, 930, 742; random.seed(7); z = [(x1 - k * 26, y1 + (9 if k % 2 else -7)) for k in range(31)]; d.polygon([(x0, y0), (x1, y0), (x1, y1)] + z + [(x0, y1)], fill=(253, 250, 240, 255))
    for k in range(4): d.line((x0 + 24, y0 + 128 + k * 88, x1 - 24, y0 + 128 + k * 88), fill=(150, 185, 215, 255), width=3)
    d.line((x0 + 88, y0 + 8, x0 + 88, y1 - 12), fill=(232, 130, 130, 255), width=3); T = (28, 52, 110)
    for k, (t, g, c) in enumerate([(A, 88, T), (B, 88, T), (C, 66, T), (N, 84, (205, 40, 45))]): d.text((x0 + 112, y0 + 121 + k * 88), t, font=F(PA, g), fill=c + (255,), stroke_width=1, stroke_fill=c + (255,), anchor="ls")
    e = e.rotate(2.2, Image.BICUBIC, center=(M, 530)); s = Image.new("L", (W, H), 0); s.paste(e.getchannel("A"), (6, 12)); s = s.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.45)); o = leer(); o.putalpha(s); o2 = leer(); o2.paste(o.crop((X0, Y0, X1, Y1)), (X0, Y0)); i.alpha_composite(o2); i.alpha_composite(e)
    kasten(u, U, M, UY, PA, 88, T, (253, 250, 240), px=36, py=14, r=6, dreh=1, maxb=820)
def e7(i, u):      # wie der Aufkleber am Gerät
    for t, y, g in ((A, 352, 104), (B, 474, 104), (C, 582, 70)):
        text(i, t, M, y, DY, g, WEISS, WEISS, 24, maxb=930, schatten=0.7)
    for t, y, g in ((A, 352, 104), (B, 474, 104), (C, 582, 70)):
        f = F(DY, g)
        while f.getlength(t) + 48 > 930: g -= 1; f = F(DY, g)
        text(i, t, M, y, DY, g, GELB, SCHWARZ, max(6, g // 12), maxb=1000)
    text(i, N, M, 694, DY, 70, WEISS, SCHWARZ, 9)
    text(u, U, M, UY, DY, 76, WEISS, SCHWARZ, 9, maxb=800)
def e8(i, u):      # rund, in der Farbe des Gerichts
    G = (30, 92, 48); text(i, A, M, 350, FR, 122, WEISS, G, 11); text(i, B, M, 470, FR, 112, WEISS, G, 11); text(i, C, M, 574, FR, 74, WEISS, G, 9); kasten(i, N, M, 684, FR, 66, WEISS, G, px=40, py=16, r=60)
    text(u, U, M, UY, FR, 84, WEISS, G, 9, maxb=800)
def e9(i, u):      # Imbiss-Schild
    R = (190, 38, 30); text(i, A, M, 352, SH, 116, CREME, R, 13, dreh=3, maxb=890); text(i, B, M, 474, SH, 106, CREME, R, 13, dreh=3, maxb=890); text(i, C, M, 580, SH, 66, CREME, R, 10, dreh=3, maxb=890); text(i, N, M + 30, 684, SH, 74, GELB, R, 11, dreh=3)
    text(u, U, M, UY, SH, 76, CREME, R, 10, maxb=800)
def e10(i, u):     # Prägeband
    K = (24, 24, 26)
    def rand(d, q): d.line((q[0] + 4, q[1] + 7, q[2] - 4, q[1] + 7), fill=(70, 70, 74, 255), width=3)
    kasten(i, "100 SATTMACHER", M - 40, 342, BA, 104, WEISS, K, px=26, py=12, r=5, dreh=-1.2, extra=rand); kasten(i, "AIRFRYER REZEPTE", M + 25, 462, BA, 104, WEISS, K, px=26, py=12, r=5, dreh=0.8, extra=rand); kasten(i, "OHNE VIEL SCHNICKSCHNACK", M - 5, 572, BA, 74, WEISS, K, px=24, py=11, r=5, dreh=-0.6, extra=rand)
    kasten(i, "REZEPT 1 VON 100", M + 20, 676, BA, 78, WEISS, (200, 40, 40), px=24, py=11, r=5, dreh=1.2)
    kasten(u, "PESTO-HÄHNCHEN MIT", M, UY, BA, 80, WEISS, K, px=26, py=12, r=5, maxb=820, extra=rand)
E = [("Instagram schlicht", e1), ("Weiße Etiketten", e2), ("Filzstift", e3), ("Plakat", e4), ("Kochbuch", e5), ("Einkaufszettel", e6), ("Wie dein Aufkleber", e7), ("Rund in Pesto-Grün", e8), ("Imbiss-Schild", e9), ("Prägeband", e10)]
def passt(t, gr, maxb):
    while F(DY, gr).getlength(t) > maxb: gr -= 1
    return gr
def e7b(i, u):     # Kev Mo 28.12., 12:02: Nr. 7, aber „ohne viel Schnickschnack“ ohne weiße Umrandung und oben alles 10 % kleiner
    g1, g2, g3, g4 = [round(0.9 * g) for g in (passt(A, 104, 882), passt(B, 104, 882), passt(C, 70, 882), 70)]
    for t, y, g in ((A, 345, g1), (B, 455, g2)): text(i, t, M, y, DY, g, WEISS, WEISS, 22, maxb=1000, schatten=0.7)
    for t, y, g in ((A, 345, g1), (B, 455, g2)): text(i, t, M, y, DY, g, GELB, SCHWARZ, 8, maxb=1000)
    text(i, C, M, 555, DY, g3, GELB, SCHWARZ, 8, maxb=1000); text(i, N, M, 640, DY, g4, WEISS, SCHWARZ, 8)
    text(u, U, M, UY, DY, 76, WEISS, SCHWARZ, 9, maxb=800); print("Größen", g1, g2, g3, g4)
def sieben(h1, h2, o):
    i, u = leer(), leer(); e7b(i, u); gut = pruefen("7b Titel", i) and pruefen("7b Untertitel", u); B2 = []
    for h, l, n in ((h1, i, "Titel"), (h2, u, "Untertitel")): a = h.convert("RGBA"); a.alpha_composite(l); a = a.convert("RGB"); a.save(f"{o}/Nummer-7-neu-{n}.jpg", quality=93); B2.append(a)
    s = Image.new("RGB", (2 * 810 + 72, 1440 + 48), WEISS); [s.paste(b.resize((810, 1440), Image.LANCZOS), (24 + k * 834, 24)) for k, b in enumerate(B2)]; s.save(f"{o}/Nummer-7-neu.jpg", quality=92); return gut
def hoehe(h1, h2, o):     # Kev Mo 28.12., 12:14: Untertitel „etwas passender nach unten aber … nicht in der no go zone“ → A = so tief, wie die strenge Vorgabe (untere 35 % frei) erlaubt, B = 70 % der Höhe (bei normalen Reels frei)
    B2 = []
    for name, y in (("A", 1196), ("B", 1344)):
        l = leer(); text(l, "Hähnchen würzen,", M, y, DY, 76, WEISS, SCHWARZ, 9, maxb=800); b = l.getbbox(); print(name, "Text y", b[1], "bis", b[3]); z = leer(); d = ImageDraw.Draw(z)
        d.rectangle((0, 1248, W, 1600), fill=(255, 170, 0, 70)); d.rectangle((0, 1600, W, H), fill=(230, 30, 30, 120)); d.text((W / 2, 1530), "nur bei Werbung verdeckt", font=F(SO, 50), fill=(255, 255, 255, 230), anchor="mm"); d.text((W / 2, 1760), "Name, Text, Musik", font=F(SO, 50), fill=(255, 255, 255, 240), anchor="mm")
        a = h2.convert("RGBA"); a.alpha_composite(l); a.convert("RGB").save(f"{o}/Untertitel-Hoehe-{name}.jpg", quality=92); c = h2.convert("RGBA"); c.alpha_composite(z); c.alpha_composite(l); B2 += [(name + ": so sieht es aus", a), (name + ": mit den Zonen", c)]
    s = Image.new("RGB", (4 * 564 + 24, 960 + 110), WEISS); d = ImageDraw.Draw(s)
    for k, (n, b) in enumerate(B2): s.paste(b.convert("RGB").resize((540, 960), Image.LANCZOS), (24 + k * 564, 90)); d.text((24 + k * 564 + 270, 48), n, font=F(SO, 46), fill=SCHWARZ, anchor="mm")
    s.save(f"{o}/Untertitel-Hoehe.jpg", quality=91); return True
def pruefen(name, im):
    b = im.getchannel("A").point(lambda v: 255 if v > 110 else 0).getbbox(); ok = b[0] >= X0 and b[2] <= X1 and b[1] >= Y0 and b[3] <= Y1; print(f"{name}: Text liegt in x {b[0]}–{b[2]}, y {b[1]}–{b[3]}", "OK" if ok else "FEHLER"); return ok
def bogen(paare, datei):
    w, h = 432, 768; sp = len(paare); sh = Image.new("RGB", (sp * (w + 24) + 24, 2 * h + 150), WEISS); d = ImageDraw.Draw(sh)
    for k, (nr, name, a, b) in enumerate(paare):
        x = 24 + k * (w + 24); d.text((x + w / 2, 42), f"Nr. {nr}", font=F(SO, 56), fill=SCHWARZ, anchor="mm"); d.text((x + w / 2, 92), name, font=F(SO, 38), fill=(90, 90, 90), anchor="mm")
        sh.paste(a.resize((w, h), Image.LANCZOS), (x, 122)); sh.paste(b.resize((w, h), Image.LANCZOS), (x, 122 + h + 16))
    sh.save(datei, quality=91)
def alle(h1, h2, o):
    P = []; gut = True
    for nr, (name, f) in enumerate(E, 1):
        i, u = leer(), leer(); f(i, u); gut &= pruefen(f"{nr} {name} Titel", i); gut &= pruefen(f"{nr} {name} Untertitel", u)
        a, b = h1.convert("RGBA"), h2.convert("RGBA"); a.alpha_composite(i); b.alpha_composite(u); a, b = a.convert("RGB"), b.convert("RGB"); a.save(f"{o}/Schrift-{nr:02d}-Titel.jpg", quality=92); b.save(f"{o}/Schrift-{nr:02d}-Untertitel.jpg", quality=92); P.append((nr, name, a, b))
        if nr == 1:       # Beweisbild: rote Flächen = dort liegen bei Instagram und Facebook Knöpfe und Text
            z = leer(); d = ImageDraw.Draw(z)
            for q in ((0, 0, W, Y0), (0, Y1, W, H), (0, Y0, X0, Y1), (X1, Y0, W, Y1)): d.rectangle(q, fill=(230, 30, 30, 120))
            g = h1.convert("RGBA"); g.alpha_composite(z); g.alpha_composite(i); g.alpha_composite(u); g.convert("RGB").save(f"{o}/Freie-Flaeche.jpg", quality=92)
    bogen(P[:5], f"{o}/Schriften-1-bis-5.jpg"); bogen(P[5:], f"{o}/Schriften-6-bis-10.jpg"); return gut
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "lokal":
        ORT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts"); g = Image.open(sys.argv[2]).convert("RGB").resize((W, H)); print("alles frei:", (sieben if "7b" in sys.argv else hoehe if "hoehe" in sys.argv else alle)(g, g, sys.argv[3]))
    else:
        import subprocess, requests, imageio_ffmpeg
        from huggingface_hub import HfApi
        def lade(u, p): r = requests.get(u, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
        for n in FN: lade(f"{os.environ['RAW']}/tools/fonts/{n}.ttf", n + ".ttf")
        lade(os.environ["VIDEO"], "v.mp4"); hg = []
        for t in ("T1", "T2"): subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-ss", os.environ[t], "-i", "v.mp4", "-frames:v", "1", "-vf", f"scale={W}:{H}:flags=lanczos", t + ".png"], check=True); hg.append(Image.open(t + ".png").convert("RGB"))
        os.makedirs("o", exist_ok=True); assert {"7b": sieben, "hoehe": hoehe}.get(os.environ.get("NUR"), alle)(hg[0], hg[1], "o"), "Text außerhalb der freien Fläche"
        HfApi(token=os.environ["HF_TOKEN"]).upload_folder(folder_path="o", path_in_repo=os.environ["ZIEL"], repo_id="kevrsztorm/fitmitkev-bilder", repo_type="dataset"); print("FERTIG")
