# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "numpy", "imageio-ffmpeg", "pillow"]
# ///
# Sucht in fertigen Reels nach „Blitzern“: Bilder einer fremden Szene, die am Schnitt für weniger als 0,2 s aufblitzen (23.12.2026).
# env VIDEOS = JSON-Liste mit Links · env ZIEL = Ordner im Datensatz für den Bogen (optional) · Ausgabe: je Video Anzahl Schnitte und Blitzer (Sekunde, Bilder)
# Schnelle Kamerafahrten im Rohvideo (Pfannkuchen fliegt, Hand wischt durchs Bild) können falsch anschlagen, deshalb den Bogen ansehen: je Blitzer 7 Bilder davor bis danach.
import os, json, re, subprocess, requests, time, numpy as np, imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont
FF = imageio_ffmpeg.get_ffmpeg_exe(); MAX = int(os.environ.get("BILDER", "4")); zeilen = []
def bild(datei, n, fps):
    subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{max(0.0, (n + 0.5) / fps):.4f}", "-i", datei, "-frames:v", "1", "-vf", "scale=200:-2", "b.png"], check=True); return Image.open("b.png").convert("RGB")
for u in json.loads(os.environ["VIDEOS"]):
    name = u.split("/")[-1].split("?")[0]
    for v in range(5):
        r = requests.get(u, timeout=300)
        if r.ok: break
        time.sleep(6 * (v + 1))
    if not r.ok: print("FEHLT", name, r.status_code, flush=True); continue
    open("v.mp4", "wb").write(r.content)
    e = subprocess.run([FF, "-i", "v.mp4"], capture_output=True, text=True).stderr; fps = float(re.search(r"([\d.]+) fps", e).group(1))
    # oberes Drittel (Text oben) und Untertitel-Zeile ausblenden: nur die Mitte zählt
    x = subprocess.run([FF, "-loglevel", "error", "-i", "v.mp4", "-vf", "crop=iw:ih*0.44:0:ih*0.25,scale=90:70,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    F = np.frombuffer(x, np.uint8).reshape(-1, 70, 90).astype(np.int16); d = np.array([0.0] + [float(np.abs(a - b).mean()) for a, b in zip(F, F[1:])])
    lokal = np.array([np.median(d[max(1, i - 8):i + 9]) for i in range(len(d))]); cut = [i for i in range(1, len(d)) if d[i] > 16 and d[i] > 3.5 * lokal[i]]
    blitz = [(a, b) for a, b in zip([0] + cut, cut + [len(F)]) if 0 < b - a <= MAX]
    print(f"{name}: {len(cut)} Schnitte, Blitzer: " + (", ".join(f"{a / fps:.2f} s ({b - a} Bilder)" for a, b in blitz) or "keine"), flush=True)
    for a, b in blitz: zeilen.append((f"{name} {a / fps:.2f}", [bild("v.mp4", n, fps) for n in range(max(0, a - 2), min(len(F) - 1, max(0, a - 2) + 7))]))
if zeilen and os.environ.get("ZIEL"):
    from huggingface_hub import HfApi
    f = ImageFont.load_default(size=22); w, h = zeilen[0][1][0].size; S = Image.new("RGB", (7 * w, len(zeilen) * (h + 30)), "white"); k = ImageDraw.Draw(S)
    for i, (t, ims) in enumerate(zeilen):
        k.text((6, i * (h + 30) + 2), t, font=f, fill=(200, 0, 0))
        for j, im in enumerate(ims): S.paste(im, (j * w, i * (h + 30) + 30))
    S.save("s.jpg", quality=84); HfApi(token=os.environ["HF_TOKEN"]).upload_file(path_or_fileobj="s.jpg", path_in_repo=f"{os.environ['ZIEL']}/blitzer.jpg", repo_id="kevrsztorm/fitmitkev-bilder", repo_type="dataset"); print("Bogen:", f"{os.environ['ZIEL']}/blitzer.jpg", S.size)
