# -*- coding: utf-8 -*-
# Aus einem fertigen Rezeptfoto eine ruhige Schluss-Szene machen (langsames Heranfahren), wenn die Video-Szene einen Fehler hat.
# Anlass: Kev 23.12.2026, 15:35 zur Pingui-Bowl: „fehlt ein porzelan stück vom gefäß, das sieht sowas von ai slop fake aus“. Beim Foto stimmt das Gefäß.
# Aufruf: python3 foto_szene.py <foto> <ziel.mp4> "Sekunden,Höhe0,Höhe1,xMitte0,xMitte1,y0,y1; …"   (Angaben in Bildpunkten des Fotos, Ausschnitt immer 9:16; mehrere Teile hintereinander)
import sys, subprocess
from PIL import Image
foto, ziel, plan = sys.argv[1:4]; im = Image.open(foto).convert("RGB"); W, H, FPS = 720, 1280, 24
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", ziel], stdin=subprocess.PIPE)
n = 0
for teil in plan.split(";"):
    sek, h0, h1, x0, x1, y0, y1 = [float(v) for v in teil.split(",")]; N = round(sek * FPS)
    for i in range(N):
        t = i / (N - 1); h = h0 * (h1 / h0) ** t; b = h * 9 / 16; x = x0 + (x1 - x0) * t; y = y0 + (y1 - y0) * t
        box = (x - b / 2, y, x + b / 2, y + h); assert box[0] >= 0 and box[1] >= 0 and box[2] <= im.width and box[3] <= im.height, box
        p.stdin.write(im.resize((W, H), Image.LANCZOS, box=box).tobytes()); n += 1
p.stdin.close(); p.wait(); print(ziel, n, "Bilder", n / FPS, "s")
