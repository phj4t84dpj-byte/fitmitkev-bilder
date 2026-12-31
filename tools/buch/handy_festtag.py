# -*- coding: utf-8 -*-
# Smartphone-CTA für alle Plan-Reels (Kev Di 29.12.2026, 16:49: „Blende lieber generell ein Smartphone ein was ganz schnell durch das Ebook scrollt“)
#   Handy fährt von unten herein, das E-Book rauscht durch (Titelseite, Wochenplan, Einkaufsliste, Rezeptseiten) und bleibt auf der Seite des Gerichts stehen; am Schluss fährt es wieder heraus (Schleife zum Anfang).
#   Ergebnis: <key>-<FB|IG>.mp4 mit Bild links und Deckkraft (Graustufen) rechts, 1440×1280, 24 Bilder/s → tools/video/handy_ende.py legt es über das Reel.
#   python3 handy.py <key> <Seite> <Tag> <Dauer in s> <Paket ab s> [probe]     Tag 0 = Rezept steht nicht im Plan (Kev Mi 30.12.2026: virale Rezepte mit Hinweis auf die E-Books), Zielseite dann 24 (Wochenplan)
import sys, os, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = '/home/claude/ws/fk'; F = '/home/claude/fitmitkev-bilder/tools/fonts'
W, H, FPS, S = 720, 1280, 24, 2
BLAU, ROT, CREME, GOLD, GELB = (22,59,125), (193,32,43), (252,246,234), (200,163,75), (243,201,105)
SEITEN = [43,36,20,41,50,42]     # Titelseite, Wochenplan, Einkaufsliste, dann die leckersten Rezeptseiten
# Gerät: Bildschirm 356×726 bei 24 px Rand oben 176 … unten ~ 930
PX, PY, PB, PH, R = 223, 276, 274, 548, 36       # Lage und Maße des Geräts, Eckenradius
RAND = 8
def schrift(n, g): return ImageFont.truetype(f'{F}/{n}', g * S)
def rund(b, h, r):
    m = Image.new('L', (b * 2, h * 2), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, b * 2 - 1, h * 2 - 1], r * 2, fill=255); return m.resize((b, h), Image.LANCZOS)
def text_mitte(d, x, y, t, f, fill, **k): d.text((x, y), t, font=f, fill=fill, anchor='mm', **k)
def kopf(netz, tag, z1=None, z2='SATT DURCH DEN JANUAR', pille='39,99 € · einmalig, kein Abo'):
    """Titel mit Foto (oben) und Hinweis-Pille (unten) als zwei Ebenen. Alles bleibt im freien Bereich von Instagram und Facebook:
    oben 14 % frei, Pille endet bei 70 % der Höhe, rechts Platz für die Symbole (Kev 29.12., 17:12). Die Pille berührt das Handy nie."""
    s = S; oben = Image.new('RGBA', (W * s, H * s), (0, 0, 0, 0)); unten = oben.copy()
    def schatten(im, box, r): sch = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sch).rounded_rectangle([v * s for v in box], r * s, fill=(0, 0, 0, 130)); im.alpha_composite(sch.filter(ImageFilter.GaussianBlur(7 * s)))
    schatten(oben, (92, 192, 628, 264), 20); d = ImageDraw.Draw(oben)
    d.rounded_rectangle([92*s, 186*s, 628*s, 258*s], 20*s, fill=BLAU + (255,), outline=GOLD + (255,), width=3*s)
    text_mitte(d, 318*s, 205*s, z1 or (f'Tag {tag} aus meinem 30-Tage-Plan:' if tag else 'Noch mehr Ideen? Mein 30-Tage-Plan:'), schrift('KaushanScript-Regular.ttf', 23), GELB + (255,))
    text_mitte(d, 318*s, 236*s, z2, schrift('Anton-Regular.ttf', 33), (255,255,255,255))
    g = 84*s; k = Image.open('/home/claude/ws/fk/kq.png').convert('RGB').resize((g, g), Image.LANCZOS); x, y = 552*s, 180*s
    d.ellipse([x-6*s, y-6*s, x+g+6*s, y+g+6*s], fill=(255,255,255,255)); d.ellipse([x-4*s, y-4*s, x+g+4*s, y+g+4*s], fill=GOLD + (255,)); oben.paste(k, (x, y), rund(g, g, g // 2))
    x0, x1, y0, y1 = 106, 614, 842, 896; schatten(unten, (x0, y0 + 6, x1, y1 + 6), 27); d = ImageDraw.Draw(unten)
    d.rounded_rectangle([x0*s, y0*s, x1*s, y1*s], 27*s, fill=ROT + (255,), outline=(255,255,255,255), width=3*s); my = (y0 + y1) // 2; f = schrift('Poppins-Bold.ttf', 25)
    if netz == 'FB':
        text_mitte(d, 344*s, my*s, 'Rezept + Plan im 1. Kommentar', f, (255,255,255,255)); a = 576
        d.line([a*s, (my-13)*s, a*s, (my+11)*s], fill=(255,255,255,255), width=5*s); d.line([(a-10)*s, (my+2)*s, a*s, (my+13)*s, (a+10)*s, (my+2)*s], fill=(255,255,255,255), width=5*s, joint='curve')
    else: text_mitte(d, 360*s, my*s, pille, f, (255,255,255,255))
    return [im.resize((W, H), Image.LANCZOS) for im in (oben, unten)]
def geraet():
    im = Image.new('RGBA', (PB + 80, PH + 80), (0,0,0,0)); m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([40, 52, 40+PB, 52+PH], R, fill=170); im.putalpha(m.filter(ImageFilter.GaussianBlur(14)))
    k = Image.new('RGB', (PB, PH), (24,25,28)); im.paste(k, (40, 40), rund(PB, PH, R)); k2 = Image.new('RGB', (PB-4, PH-4), (92,95,102)); im.paste(k2, (42, 42), rund(PB-4, PH-4, R-2)); k3 = Image.new('RGB', (PB-8, PH-8), (12,12,14)); im.paste(k3, (44, 44), rund(PB-8, PH-8, R-4)); return im
def streifen(ziel):
    b = PB - 2 * RAND; folge = [p for p in SEITEN if p != ziel] + [ziel]
    L = []
    for p in folge: x = Image.open(f'{D}/seiten/f{p}.png').convert('RGB'); L.append(x.resize((b, round(x.height * b / x.width)), Image.LANCZOS))
    ab = 10; h = sum(x.height + ab for x in L) + 1400; st = Image.new('RGB', (b, h), (214, 219, 228)); y = 0; ys = []
    for x in L: st.paste(x, (0, y)); ys.append(y); y += x.height + ab
    # darunter die nächste Buchseite, dann der Paket-Bildschirm (paket.py: Plan + 3 Rezeptbücher = 162 Rezepte)
    n = Image.open(f'{D}/seiten/f38.png').convert('RGB'); n = n.resize((b, round(n.height * b / n.width)), Image.LANCZOS); st.paste(n, (0, y)); y += n.height + ab
    p = Image.open(f'{D}/seiten/paket.png').convert('RGB').resize((b, PH - 2 * RAND), Image.LANCZOS); st.paste(p, (0, y)); return np.asarray(st, np.float32), ys, y
DUNKEL = Image.fromarray(np.repeat(np.clip((925 - np.arange(H)) / 70, 0, 1)[:, None] * 105, W, 1).astype(np.uint8))      # nur hinter dem Handy abdunkeln, die Untertitel bleiben weiß
def weich(x): return x * x * x * (x * (6 * x - 15) + 10)
def bauen(key, ziel, tag, dauer, paket, probe=False):      # paket = Sekunde, ab der auf den Paket-Bildschirm gewischt wird (Wort „Im Paket“)
    st, ys, ypaket = streifen(ziel); N = round(dauer * FPS); sh = PH - 2 * RAND; sb = PB - 2 * RAND; ge = geraet(); bm = rund(sb, sh, R - RAND + 2)
    REIN, RAUS = 0.38, 0.32; a, e = 0.42, min(2.45, paket - 0.8)     # Beginn und Ende des Schnelllaufs
    zielpos = ys[-1]; M = len(ys) - 1; WISCH = 3; halte = [0] + [ys[round(M * i / WISCH)] - (40 if i < WISCH else 0) for i in range(1, WISCH + 1)]
    def pos(t):
        if t <= a: return 0.0
        if t >= paket: return zielpos + (ypaket - zielpos) * (1 - (1 - min(1.0, (t - paket) / 0.5)) ** 3)
        if t >= e: return float(zielpos)
        # vier Wischer wie mit dem Daumen: schnell los, am Ende kurz ausrollen (so erkennt man die Gerichte)
        q = (t - a) / (e - a) * WISCH; i = min(WISCH - 1, int(q)); c = 1 - (1 - (q - i)) ** 2.6
        return halte[i] + (halte[i + 1] - halte[i]) * c
    for netz in ('AD',):
        ob, un = kopf(netz, tag, 'Aus meiner Festtagsküche:', 'FÄCHERKARTOFFELN', 'Eins von 162 Rezepten'); ob2, un2 = kopf(netz, tag, 'Plan + 3 Rezeptbücher im Paket:', '162 REZEPTE'); ziel_datei = f'{D}/aus/{key}-{netz}.mp4'; os.makedirs(D + '/aus', exist_ok=True)
        p = None if probe else subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{2*W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-pix_fmt', 'yuv420p', ziel_datei], stdin=subprocess.PIPE)
        P = []
        for n in range(N):
            t = n / FPS; y0 = pos(t); y1 = pos(t + 0.16 / FPS); k = max(1, min(24, int(abs(y1 - y0) / 2)))       # Bewegungsunschärfe wie bei einer Kamera
            schirm = np.zeros((sh, sb, 3), np.float32)
            for i in range(k): o = int(round(y0 + (y1 - y0) * i / k)); schirm += st[o:o+sh]
            schirm = Image.fromarray((schirm / k).astype(np.uint8)); f = Image.new('RGBA', (W, H), (0,0,0,0))
            # Einfahrt / Ausfahrt
            if t < REIN: q = 1 - (1 - t / REIN) ** 3
            elif t > dauer - RAUS: q = 1 - ((t - (dauer - RAUS)) / RAUS) ** 2
            else: q = 1.0
            q = max(0.0, q); ab = round((1 - q) * 1060); ab_k = Image.new('RGBA', (W, H), (10, 14, 24, 0)); ab_k.putalpha(DUNKEL.point(lambda v: round(v * q))); f.alpha_composite(ab_k)
            g = ge.copy(); g.paste(schirm, (40 + RAND, 40 + RAND), bm); dd = ImageDraw.Draw(g); mx = 40 + PB // 2; dd.ellipse([mx - 6, 40 + RAND + 7, mx + 6, 40 + RAND + 19], fill=(12,12,14,255))
            if PY - 40 + ab < H: f.alpha_composite(g.crop((0, 0, g.width, min(g.height, H - (PY - 40 + ab)))), (PX - 40, PY - 40 + ab))
            # Pille erst einblenden, wenn das Handy steht, und ausblenden, bevor es wieder herausfährt
            pq = max(0.0, min(1.0, (t - REIN) / 0.18, (dauer - RAUS - t) / 0.12))
            w = max(0.0, min(1.0, (t - paket) / 0.2))
            for e_, st_ in ((ob if w < 1 else ob2, q), (ob2, q * w if w < 1 else 0), (un if w < 1 else un2, pq), (un2, pq * w if w < 1 else 0)): kk = e_.copy(); kk.putalpha(kk.getchannel('A').point(lambda v, z=st_: round(v * z))); f.alpha_composite(kk)
            arr = np.asarray(f); al = arr[..., 3:4].astype(np.uint8); links = arr[..., :3]; aus = np.concatenate([links, np.repeat(al, 3, 2)], 1)
            if probe:
                if any(abs(t - z) < 0.5 / FPS for z in (0.2, 0.6, 0.9, 1.3, 1.8, 2.6, paket + 0.1, paket + 0.2, paket + 1, dauer - 0.15)): bg = Image.open(probe).convert('RGBA').resize((W, H)); bg.alpha_composite(f); P.append(bg.convert('RGB').resize((360, 640)))
            else: p.stdin.write(aus.tobytes())
        if probe:
            s = Image.new('RGB', (366 * len(P), 640), 'white'); [s.paste(x, (i * 366, 0)) for i, x in enumerate(P)]; s.save(f'{D}/_probe_{key}_{netz}.jpg', quality=90)
        else: p.stdin.close(); assert p.wait() == 0; print(ziel_datei, os.path.getsize(ziel_datei) // 1024, 'KB', N, 'Bilder')
if __name__ == '__main__': bauen(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6] if len(sys.argv) > 6 else False)
