# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow", "imageio-ffmpeg", "numpy"]
# ///
# Sprung-Prüfung („Keine KI-Fehler“): findet Stellen, an denen mitten in einer ruhigen Szene von einem Bild zum nächsten ein Teil des Bildes
# plötzlich anders ist – eine Zange, ein Löffel oder eine Schale ist auf einmal weg, oder das Rohvideo springt unbemerkt auf eine andere Einstellung.
# (Do 24.12.2026: Schinken-Zange, Stärke-Schale und Honiglöffel waren im Rohvideo von einem Bild zum nächsten verschwunden; auf den Bögen mit
#  0,25–0,35 s Abstand sieht man das nicht.)
# env VIDEOS = JSON [["Name", Link, 0|1], …]   (1 = fertiges Reel: Untertitel-Band und in den ersten 3 s die Frage oben werden ausgeblendet; 0 = Rohvideo)
# env ZIEL = Ordner im Datensatz → <ZIEL>/spruenge_1.jpg, _2.jpg … (je Fund 4 Bilder: zwei vor, zwei nach dem Sprung) · env FAKTOR (2.0) · env MIN (18)
# Ausgabe je Video: Schnitte (das ganze Bild ändert sich in genau einem Bild; mit dem Schnittplan vergleichen – ein Schnitt, der nicht im Plan steht, ist ein
#   versteckter Sprung im Rohvideo), Sprünge (nur ein kleiner Teil ändert sich, 4 Bilder davor und danach ist es ruhiger) und Abrisse (ein Teil bewegt sich schnell
#   und ist im nächsten Bild einfach weg: danach ist es schlagartig ruhig – so verschwand die Schinken-Zange). Anhaltend starke Bewegung zählt nicht.
# env DEBUG = JSON ["Name", von, bis] druckt für diesen Abschnitt die Werte je Bild (zum Einstellen der Schwellen).
import os, json, re, subprocess, requests, time
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from huggingface_hub import HfApi
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); W, H = 90, 160
FAKTOR = float(os.environ.get("FAKTOR", "2.0")); MIN = float(os.environ.get("MIN", "18")); DEBUG = json.loads(os.environ.get("DEBUG", "null")); font = ImageFont.load_default(size=24); funde_alle = []
for name, link, *rest in json.loads(os.environ["VIDEOS"]):
    fertig = bool(rest and rest[0])
    for v in range(5):
        r = requests.get(link, timeout=300)
        if r.ok: break
        time.sleep(6 * (v + 1))
    r.raise_for_status(); open("v.mp4", "wb").write(r.content)
    e = subprocess.run([FF, "-i", "v.mp4"], capture_output=True, text=True).stderr; fps = float(re.search(r"([\d.]+) fps", e).group(1))
    roh = subprocess.run([FF, "-loglevel", "error", "-i", "v.mp4", "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    F = np.frombuffer(roh, np.uint8).reshape(-1, H, W).astype(np.float32); D = np.abs(F[1:] - F[:-1])   # D[i] = Unterschied zwischen Bild i und Bild i+1
    if fertig:
        D[:, int(H * 0.69):int(H * 0.81), :] = 0                       # Untertitel
        D[:int(3.0 * fps), int(H * 0.09):int(H * 0.26), :] = 0          # Frage oben (steht 2,8 s)
    flach = D.reshape(len(D), -1); g = flach.mean(1); k = int(W * H * 0.03); l = np.sort(flach, axis=1)[:, -k:].mean(1)
    schnitt = np.zeros(len(D), bool); funde = []
    for i in range(len(D)):   # Schnitt = einzelne Spitze im ganzen Bild (nicht: viele Bilder hintereinander mit starker Bewegung)
        nb = np.concatenate([g[max(0, i - 6):i], g[i + 1:i + 7]])
        schnitt[i] = g[i] > max(10.0, 5 * float(np.median(g))) and g[i] > 2.5 * float(np.median(nb))
    for i in range(len(D)):
        if schnitt[i] or l[i] < MIN or schnitt[max(0, i - 2):i + 3].any(): continue
        nb = np.concatenate([l[max(0, i - 4):i], l[i + 1:i + 5]])
        if len(nb) and l[i] > FAKTOR * nb.max(): funde.append(i)
    abriss = [i for i in range(2, len(D) - 3) if i not in funde and l[i] >= 40 and not schnitt[i - 2:i + 3].any() and l[i + 1:i + 4].max() <= 0.25 * l[i]]
    if DEBUG and DEBUG[0] == name:
        for i in range(len(D)):
            if DEBUG[1] <= (i + 1) / fps <= DEBUG[2]: print(f"   {(i + 1) / fps:6.2f}  örtlich {l[i]:5.1f}  gesamt {g[i]:5.1f}", flush=True)
    print(name, f"| {len(F)} Bilder, {fps:g} fps | Schnitte:", [round(float((i + 1) / fps), 2) for i in np.where(schnitt)[0]],
          "| Sprünge (Zeit, örtlich, gesamt):", [(round((i + 1) / fps, 2), round(float(l[i])), round(float(g[i]), 1)) for i in funde],
          "| Abrisse:", [(round((i + 1) / fps, 2), round(float(l[i]))) for i in abriss], flush=True)
    for i in sorted(funde + abriss):
        ims = []
        for j in range(i - 1, i + 3):
            subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{(max(0, j) + 0.5) / fps:.3f}", "-i", "v.mp4", "-frames:v", "1", "-vf", "scale=270:-2", "f.png"], check=True)
            ims.append(Image.open("f.png").convert("RGB"))
        funde_alle.append((f"{name} · {(i + 1) / fps:.2f} s" + (" · Abriss" if i in abriss else ""), ims))
for s in range(0, len(funde_alle), 10):
    teil = funde_alle[s:s + 10]; S = Image.new("RGB", (2 * 4 * 270 + 20, 514 * ((len(teil) + 1) // 2)), "white"); d = ImageDraw.Draw(S)
    for n, (titel, ims) in enumerate(teil):
        x0, y0 = (n % 2) * (4 * 270 + 20), (n // 2) * 514; d.text((x0 + 6, y0 + 2), titel, font=font, fill=(190, 0, 0))
        for m, im in enumerate(ims): S.paste(im.resize((270, 480)), (x0 + m * 270, y0 + 34))
        d.line((x0 + 2 * 270, y0 + 34, x0 + 2 * 270, y0 + 514), fill=(255, 230, 0), width=4)   # gelber Strich = hier ist der Sprung
    S.save("s.jpg", quality=85); ziel = f"{os.environ['ZIEL']}/spruenge_{s // 10 + 1}.jpg"
    for v in range(5):
        try: api.upload_file(path_or_fileobj="s.jpg", path_in_repo=ziel, repo_id="kevrsztorm/fitmitkev-bilder", repo_type="dataset"); break
        except Exception as f:
            if v == 4: raise
            time.sleep(8 * (v + 1))
    print("Bogen:", ziel, S.size, flush=True)
print("FERTIG", len(funde_alle), "Funde", flush=True)
