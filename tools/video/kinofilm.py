# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow", "imageio-ffmpeg"]
# ///
# Setzt einen Kurzfilm aus mehreren Szenen zusammen: Szenen hintereinander (kurze Abblende zwischen den Szenen),
# deutsche Texteinblendungen (ohne Sprecher), Text auf einer Leuchtreklame/Plakatwand, eine durchgehende Musik
# unter dem Originalton der Szenen. Ausgabe 1080 x 1920 (9:16).
# env CLIPS   = JSON-Liste der Szenen im Datensatz kevrsztorm/fitmitkev-bilder (z. B. ["gesundheit2027/szene1.mp4", ...])
# env MUSIK   = Link (oder Pfad im Datensatz) der Musik
# env TEXTE   = JSON-Liste [[start, ende, "Text", "stil", (Höhe 0–1, optional)], ...]; stil: "klein" (Jahreszahl/Alter), "zitat", "satz"
# env PLAKAT  = JSON {"rect": [x0, y0, x1, y1] (Anteile des Bildes), "start": s, "ende": s, "zeilen": [["2027", 1.0, "#12213f"], ["DEIN NEUSTART", 0.42, "#c1202b"]], "leuchten": false}
#             (helle Leuchtwand: dunkle Schrift ohne Leuchten; dunkle Wand: weiße Schrift mit "leuchten": true)
# env TON_PEGEL (Originalton, Standard 0.45) · MUSIK_PEGEL (Standard 0.9) · ABBLENDE (Sekunden, Standard 0.35)
# env ZIEL    = Zielpfad im Datensatz (z. B. "gesundheit2027/Gesundheit2027.mp4"); dazu <Name>_bogen.jpg und <Name>_texte.jpg
import os, re, json, subprocess, requests
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from huggingface_hub import HfApi
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"
RAW = "https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/tools/fonts/"
W, H = 1080, 1920
CLIPS = json.loads(os.environ["CLIPS"]); TEXTE = json.loads(os.environ["TEXTE"]); PLAKAT = json.loads(os.environ.get("PLAKAT", "null"))
TP = float(os.environ.get("TON_PEGEL", "0.45")); MP = float(os.environ.get("MUSIK_PEGEL", "0.9")); AB = float(os.environ.get("ABBLENDE", "0.35"))
ZIEL = os.environ["ZIEL"]

def hole(quelle, datei):
    url = quelle if quelle.startswith("http") else f"https://huggingface.co/datasets/{REPO}/resolve/main/{quelle}"
    r = requests.get(url, timeout=300); r.raise_for_status(); open(datei, "wb").write(r.content)

def dauer(datei):
    e = subprocess.run([FF, "-i", datei], capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e).groups(); return int(h) * 3600 + int(m) * 60 + float(s), "Audio:" in e

for f in ("Poppins-SemiBold.ttf", "Poppins-Bold.ttf", "Anton-Regular.ttf"): hole(RAW + f, f)

# 1) Szenen auf 1080x1920, kurze Abblende am Anfang und Ende jeder Szene, Originalton leiser
teile = []; laengen = []
for i, c in enumerate(CLIPS):
    hole(c, f"c{i}.mp4"); d, ton = dauer(f"c{i}.mp4"); laengen.append(d)
    vf = f"scale={W}:{H}:flags=lanczos,setsar=1,fps=24"
    if i > 0: vf += f",fade=t=in:st=0:d={AB}"
    if i < len(CLIPS) - 1: vf += f",fade=t=out:st={d - AB:.3f}:d={AB}"
    af = f"volume={TP}" if ton else None
    cmd = [FF, "-y", "-loglevel", "error", "-i", f"c{i}.mp4"]
    if not ton: cmd += ["-f", "lavfi", "-t", f"{d:.3f}", "-i", "anullsrc=r=44100:cl=stereo"]
    cmd += ["-vf", vf]
    if ton: cmd += ["-af", af + ",aresample=44100", "-ac", "2"]
    else: cmd += ["-map", "0:v", "-map", "1:a"]
    cmd += ["-c:v", "libx264", "-crf", "15", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-t", f"{d:.3f}", f"s{i}.mp4"]
    x = subprocess.run(cmd, capture_output=True, text=True)
    if x.returncode: print(x.stderr); raise SystemExit(1)
    print("Szene", i, c, round(d, 2), "Ton", ton, flush=True)
open("liste.txt", "w").write("".join(f"file 's{i}.mp4'\n" for i in range(len(CLIPS))))
subprocess.run([FF, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "liste.txt", "-c", "copy", "kette.mp4"], check=True)
GES, _ = dauer("kette.mp4"); print("Gesamt", round(GES, 2), flush=True)

# 2) Texttafeln als PNG
def tafel(text, stil, n):
    if stil == "klein": f = ImageFont.truetype("Poppins-SemiBold.ttf", 46); sp = 14; farbe = (235, 230, 220, 255)
    elif stil == "zitat": f = ImageFont.truetype("Poppins-SemiBold.ttf", 60); sp = 1; farbe = (255, 255, 255, 255)
    else: f = ImageFont.truetype("Poppins-SemiBold.ttf", 58); sp = 1; farbe = (255, 255, 255, 255)
    if stil == "klein": text = " ".join(text.upper())
    d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    while max(d0.textlength(z, font=f) for z in text.split("\n")) > W * 0.86 and f.size > 30:
        f = ImageFont.truetype("Poppins-SemiBold.ttf", f.size - 2)   # lange Zeilen verkleinern, damit 7 % Rand bleiben
    zeilen = text.split("\n"); lh = int(f.size * 1.32)
    im = Image.new("RGBA", (W, lh * len(zeilen) + 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k, z in enumerate(zeilen):
        bw = d.textlength(z, font=f); d.text(((W - bw) / 2, 60 + k * lh), z, font=f, fill=farbe)
    sch = im.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v: min(255, int(v * 1.6)))
    out = Image.new("RGBA", im.size, (0, 0, 0, 0)); out.paste(Image.new("RGBA", im.size, (0, 0, 0, 200)), (0, 0), sch)
    out.alpha_composite(im); out.save(f"t{n}.png"); return out.size

def plakat(p):
    x0, y0, x1, y1 = p["rect"]; bw, bh = int((x1 - x0) * W), int((y1 - y0) * H)
    im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    gesamt = sum(z[1] for z in p["zeilen"]); basis = bh * 0.72 / gesamt; y = bh * 0.12
    for z in p["zeilen"]:
        txt, s = z[0], z[1]; farbe = z[2] if len(z) > 2 else "#ffffff"
        gr = int(basis * s * 0.86); f = ImageFont.truetype("Anton-Regular.ttf", gr)
        while d.textlength(txt, font=f) > bw * 0.86 and gr > 10: gr -= 2; f = ImageFont.truetype("Anton-Regular.ttf", gr)
        tw = d.textlength(txt, font=f); d.text(((bw - tw) / 2, y), txt, font=f, fill=farbe); y += basis * s
    if p.get("leuchten", True):
        glow = im.split()[3].filter(ImageFilter.GaussianBlur(max(4, bh // 40)))
        g = Image.new("RGBA", im.size, (0, 0, 0, 0)); g.paste(Image.new("RGBA", im.size, (255, 214, 150, 230)), (0, 0), glow)
        g.alpha_composite(im); im = g
    else:
        im = im.filter(ImageFilter.GaussianBlur(0.8))   # wie auf einem echten Bildschirm, nicht gestochen scharf
    im.save("plakat.png"); return int(x0 * W), int(y0 * H)

eing = ["-i", "kette.mp4"]; fc = []; last = "0:v"; n_in = 1
for n, eintrag in enumerate(TEXTE):
    a, b, text, stil = eintrag[:4]
    sw, sh = tafel(text, stil, n)
    ybase = eintrag[4] if len(eintrag) > 4 else {"klein": 0.70, "zitat": 0.755, "satz": 0.755}[stil]
    eing += ["-loop", "1", "-t", f"{GES:.2f}", "-i", f"t{n}.png"]
    fd = min(0.6, (b - a) / 3)
    fc.append(f"[{n_in}:v]format=rgba,fade=t=in:st={a}:d={fd}:alpha=1,fade=t=out:st={b - fd:.2f}:d={fd}:alpha=1[o{n}]")
    fc.append(f"[{last}][o{n}]overlay=0:{int(H * ybase) - sh // 2}:enable='between(t,{a},{b})'[v{n}]"); last = f"v{n}"; n_in += 1
if PLAKAT:
    px, py = plakat(PLAKAT); a, b = PLAKAT["start"], PLAKAT.get("ende", GES)
    eing += ["-loop", "1", "-t", f"{GES:.2f}", "-i", "plakat.png"]
    fc.append(f"[{n_in}:v]format=rgba,fade=t=in:st={a}:d=0.8:alpha=1[pk]")
    fc.append(f"[{last}][pk]overlay={px}:{py}:enable='between(t,{a},{b})'[vp]"); last = "vp"; n_in += 1
fc.append(f"[{last}]fade=t=out:st={GES - 0.8:.2f}:d=0.8,format=yuv420p[vout]")

# 3) Musik + Originalton
hole(os.environ["MUSIK"], "musik.mp3")
eing += ["-i", "musik.mp3"]
fc.append(f"[{n_in}:a]atrim=0:{GES:.2f},asetpts=PTS-STARTPTS,volume={MP},afade=t=in:st=0:d=1.2,afade=t=out:st={GES - 2.0:.2f}:d=2.0[m]")
fc.append(f"[0:a][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[aout]")
x = subprocess.run([FF, "-y", "-loglevel", "error"] + eing + ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]", "-t", f"{GES:.2f}",
                    "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "out.mp4"], capture_output=True, text=True)
if x.returncode: print(x.stderr[-3000:]); raise SystemExit(1)
d2, ton2 = dauer("out.mp4"); print("Film", round(d2, 2), "Ton", ton2, flush=True)
l = subprocess.run([FF, "-i", "out.mp4", "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
print([z.strip() for z in l.splitlines() if "mean_volume" in z or "max_volume" in z], flush=True)

# 4) Prüfbögen: 40 Bilder gleichmäßig + je ein Bild in der Mitte jeder Einblendung
def bogen(zeiten, datei, spalten=8):
    ims = []
    for i, t in enumerate(zeiten):
        subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{min(t, d2 - 0.05):.2f}", "-i", "out.mp4", "-frames:v", "1", "-q:v", "3", f"b{i}.jpg"])
        ims.append(Image.open(f"b{i}.jpg").convert("RGB").resize((270, 480)))
    zeilen = (len(ims) + spalten - 1) // spalten; S = Image.new("RGB", (270 * spalten, 480 * zeilen))
    for i, im in enumerate(ims): S.paste(im, ((i % spalten) * 270, (i // spalten) * 480))
    S.save(datei, quality=88)
bogen([d2 * i / 40 for i in range(40)], "bogen.jpg")
zt = [(e[0] + e[1]) / 2 for e in TEXTE] + ([PLAKAT["start"] + 1.5, d2 - 1.2] if PLAKAT else [])
bogen(zt, "texte.jpg", spalten=min(6, len(zt)))
api.upload_file(path_or_fileobj="out.mp4", path_in_repo=ZIEL, repo_id=REPO, repo_type="dataset")
api.upload_file(path_or_fileobj="bogen.jpg", path_in_repo=ZIEL[:-4] + "_bogen.jpg", repo_id=REPO, repo_type="dataset")
api.upload_file(path_or_fileobj="texte.jpg", path_in_repo=ZIEL[:-4] + "_texte.jpg", repo_id=REPO, repo_type="dataset")
print("OK", ZIEL, flush=True)
