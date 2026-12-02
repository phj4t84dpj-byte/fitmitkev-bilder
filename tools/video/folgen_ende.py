# Folgen-Ende für Rezept-Reels (Kev 30.11.2026, 21:32): Am Ende des Reels erscheint eine Karte mit Seitenlogo,
# Seitenname und blauem „Folgen“-Knopf, ein Finger tippt drauf, der Knopf wird zu „Gefolgt“.
# Kev 30.11., 21:42: Die Karte darf das Rezept nicht verdecken -> Karte oben (Mitte bei 18 % der Höhe), kompakter.
# Lokal ausführen: python3 tools/video/folgen_ende.py  -> folgen/<Seite>_folgen.mov und folgen/<Seite>_hoch_folgen.mov (seite "<Seite>_hoch" im Einbau-Job) (720x1280, 30 fps, 3 s, mit Alpha)
# Einbauen ins Reel: tools/video/folgen_einbauen.py (HF-Job).
import os, math, subprocess, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HIER = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HIER, "..", ".."))
W, H, FPS, DAUER = 720, 1280, 30, 3.0
BOLD = os.path.join(ROOT, "tools/fonts/Poppins-Bold.ttf"); SEMI = os.path.join(ROOT, "tools/fonts/Poppins-SemiBold.ttf")
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
BLAU = (24, 119, 242); MITTE = 0.22; GRAU = (228, 230, 235)
# Kev 2.12., 15:32: Karte insgesamt kleiner und etwas weiter unten -> ganze Ebene auf 80 % skaliert, Mitte 22 % (hoch: 15 %)
SKALA = 0.80

SEITEN = {
    "Fitmitkev": dict(name="Fitmitkev", unter="Jeden Tag neue Rezepte", oben="Folge mir für mehr Rezepte", logo="fitmitkev"),
    "Kuchenherz": dict(name="Kuchenherz", unter="Jeden Tag neue Rezepte", oben="Folge für mehr Rezepte", logo="tools/logos/KH.png"),
    "Heissluftheld": dict(name="Heißluftheld", unter="Jeden Tag neue Rezepte", oben="Folge für mehr Rezepte", logo="tools/logos/HH.png"),
    "OmasKochtopf": dict(name="Omas Kochtopf", unter="Jeden Tag neue Rezepte", oben="Folge für mehr Rezepte", logo="tools/logos/OK.png"),
}

def rund(im, d):
    im = im.convert("RGBA").resize((d, d), Image.LANCZOS)
    m = Image.new("L", (d * 4, d * 4), 0); ImageDraw.Draw(m).ellipse((0, 0, d * 4 - 1, d * 4 - 1), fill=255)
    im.putalpha(m.resize((d, d), Image.LANCZOS)); return im

def logo(seite, d):
    if seite["logo"] == "fitmitkev":
        # Kev 2.12., 16:03: Küchenfoto mit Auflauf, Gesicht mittig im Kreis. Foto liegt NICHT im Repo (privat),
        # sondern unter env KEV_AVATAR (Standard /home/claude/privat/kev_avatar.jpg, quadratischer Gesichtsausschnitt).
        pfad = os.environ.get("KEV_AVATAR", "/home/claude/privat/kev_avatar.jpg")
        if os.path.exists(pfad): im = Image.open(pfad).convert("RGB")
        else: im = Image.open(os.path.join(ROOT, "mails/kev.jpg")).convert("RGB").crop((196, 0, 336, 140))
    else:
        im = Image.open(os.path.join(ROOT, seite["logo"]))
    return rund(im, d)

def emoji(ch, groesse):
    f = ImageFont.truetype(EMOJI, 109)
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((10, 10), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox()); s = groesse / max(im.size)
    return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)

def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3

def knopf(gefolgt, skala):
    bw, bh = int(196 * skala), int(70 * skala)
    k = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(k)
    d.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=bh // 2 - 4, fill=(GRAU if gefolgt else BLAU) + (255,))
    f = ImageFont.truetype(BOLD, int(27 * skala)); farbe = (28, 30, 33) if gefolgt else (255, 255, 255)
    txt = "Gefolgt" if gefolgt else "Folgen"
    # Symbol: Haken bzw. Person mit Plus, als Linien gezeichnet
    tw = d.textlength(txt, font=f); sym = int(26 * skala); gap = int(10 * skala)
    x0 = (bw - (sym + gap + tw)) / 2; cy = bh / 2; lw = max(3, int(4 * skala))
    if gefolgt:
        d.line([(x0 + sym * 0.1, cy), (x0 + sym * 0.4, cy + sym * 0.3), (x0 + sym * 0.95, cy - sym * 0.35)], fill=farbe, width=lw, joint="curve")
    else:
        r = sym * 0.22; d.ellipse((x0 + sym * 0.18 - r + r, cy - sym * 0.45, x0 + sym * 0.18 + r * 2 + r * 0.2, cy - sym * 0.45 + r * 2.2), fill=farbe)
        d.pieslice((x0, cy - sym * 0.02, x0 + sym * 0.75, cy + sym * 0.75), 180, 360, fill=farbe)
        px = x0 + sym * 0.86; d.line([(px, cy - sym * 0.22), (px, cy + sym * 0.18)], fill=farbe, width=lw); d.line([(px - sym * 0.2, cy - sym * 0.02), (px + sym * 0.2, cy - sym * 0.02)], fill=farbe, width=lw)
    d.text((x0 + sym + gap, cy), txt, font=f, fill=farbe, anchor="lm")
    return k

def bild(seite, t, lg, finger, mitte=None, kopf=True):
    mitte = MITTE if mitte is None else mitte
    can = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ein = ease(t / 0.35); cw, ch = 600, 120; cx = (W - cw) // 2; cy = int(H * mitte - ch / 2 - (1 - ein) * 60)
    alpha = int(255 * ein)
    # Überschrift
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    if kopf:
        fo = ImageFont.truetype(BOLD, 34); ty = cy - 44
        sch = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sch).text((W / 2, ty + 3), seite["oben"], font=fo, fill=(0, 0, 0, 170), anchor="mm")
        sch = sch.filter(ImageFilter.GaussianBlur(4)); lay.alpha_composite(sch)
        d.text((W / 2, ty), seite["oben"], font=fo, fill=(255, 255, 255, 255), anchor="mm")
    # Karte mit Schatten
    s = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(s).rounded_rectangle((cx, cy + 6, cx + cw, cy + ch + 6), 30, fill=(0, 0, 0, 110))
    lay.alpha_composite(s.filter(ImageFilter.GaussianBlur(10)))
    d.rounded_rectangle((cx, cy, cx + cw, cy + ch), 30, fill=(255, 255, 255, 245))
    ld = 84; lay.alpha_composite(lg.resize((ld, ld)), (cx + 20, cy + (ch - ld) // 2))
    fn = ImageFont.truetype(BOLD, 29); fu = ImageFont.truetype(SEMI, 20)
    d.text((cx + 20 + ld + 16, cy + ch / 2 - 16), seite["name"], font=fn, fill=(28, 30, 33, 255), anchor="lm")
    d.text((cx + 20 + ld + 16, cy + ch / 2 + 22), seite["unter"] if kopf else seite["oben"], font=fu, fill=(101, 103, 107, 255), anchor="lm")
    # Knopf: Tipp bei 1,25 s
    tap = 1.25; gefolgt = t >= tap + 0.12
    sk = 1.0 - 0.08 * max(0, 1 - abs(t - tap - 0.05) / 0.1) if t >= tap - 0.05 else 1.0
    k = knopf(gefolgt, sk * 0.92); bx = cx + cw - 18 - 180 + (180 - k.width) // 2; by = cy + (ch - k.height) // 2
    lay.alpha_composite(k, (bx, by))
    # Welle beim Tippen
    mx, my = cx + cw - 18 - 90, cy + ch // 2
    if tap <= t <= tap + 0.45:
        p = (t - tap) / 0.45; r = 20 + 70 * p
        w = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(w).ellipse((mx - r, my - r, mx + r, my + r), outline=(255, 255, 255, int(220 * (1 - p))), width=6)
        lay.alpha_composite(w)
    # Gesamte Ebene einblenden
    if alpha < 255:
        a = lay.getchannel("A").point(lambda v: v * alpha // 255); lay.putalpha(a)
    # Ebene um die Kartenmitte verkleinern (Kev 2.12.)
    kx, ky = W / 2, H * mitte
    gross = lay.resize((int(W * SKALA), int(H * SKALA)), Image.LANCZOS)
    can.alpha_composite(gross, (int(kx - kx * SKALA), int(ky - ky * SKALA)))
    mx, my = kx + (mx - kx) * SKALA, ky + (my - ky) * SKALA
    # Finger: kommt 0,55–1,15 s von rechts unten, tippt, verschwindet ab 2,0 s
    if 0.55 <= t <= 2.4:
        p = ease((t - 0.55) / 0.6)
        fx0, fy0 = W + 40, H * mitte + 260; fx1, fy1 = mx - 18 * SKALA, my - 8 * SKALA
        fx = fx0 + (fx1 - fx0) * p; fy = fy0 + (fy1 - fy0) * p
        druck = 1.0 - 0.12 * max(0, 1 - abs(t - tap) / 0.12)
        f = finger.resize((int(finger.width * druck * SKALA), int(finger.height * druck * SKALA)), Image.LANCZOS)
        if t > 2.0:
            fa = int(255 * (1 - (t - 2.0) / 0.4)); f.putalpha(f.getchannel("A").point(lambda v: v * fa // 255))
        can.alpha_composite(f, (int(fx), int(fy)))
    return can

def main():
    aus = os.path.join(ROOT, "folgen"); os.makedirs(aus, exist_ok=True)
    finger = emoji("👆", 120)
    for key, seite in SEITEN.items():
        tmp = os.path.join(aus, "_frames"); shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
        lg = logo(seite, 184)
        for i in range(int(DAUER * FPS)):
            bild(seite, i / FPS, lg, finger).save(os.path.join(tmp, f"f{i:03d}.png"))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(tmp, "f%03d.png"),
                        "-c:v", "qtrle", "-pix_fmt", "argb", os.path.join(aus, f"{key}_folgen.mov")], check=True)
        # Fassung „hoch“ (Kev 30.11., 23:30): ohne Überschrift, Karte ganz oben (Mitte 15 %, vorher 12 %), für Videos mit Essen bis weit nach oben
        shutil.rmtree(tmp); os.makedirs(tmp)
        for i in range(int(DAUER * FPS)):
            bild(seite, i / FPS, lg, finger, mitte=0.15, kopf=False).save(os.path.join(tmp, f"f{i:03d}.png"))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(tmp, "f%03d.png"),
                        "-c:v", "qtrle", "-pix_fmt", "argb", os.path.join(aus, f"{key}_hoch_folgen.mov")], check=True)
        shutil.rmtree(tmp); print("OK", key)

if __name__ == "__main__":
    main()
