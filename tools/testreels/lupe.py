# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "pillow"]
# ///
# Lupe für Rohvideos: einzelne Zeitpunkte groß ansehen (Finger am Rand, Schrift, doppelte Bewegungen), wahlweise nur ein Teil des Bilds.
# env LUPE = JSON [{"video": "testreels2212/roh/Bratapfel.mp4", "zeiten": [8.3, 8.5, …], "ziel": "testreels2212/roh/_lupe1.jpg",
#                   "teil": [0, 0, 1, 0.45], "linien": [0.10, 0.14], "breite": 400, "spalten": 5}]
#   teil = Ausschnitt in Anteilen (Standard ganzes Bild), linien = waagerechte Hilfslinien (Anteil der ganzen Höhe) für den Zuschnitt.
import os, json, subprocess, requests, imageio_ffmpeg
from PIL import Image, ImageDraw
from huggingface_hub import HfApi
FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"
for j in json.loads(os.environ["LUPE"]):
    r = requests.get(f"https://huggingface.co/datasets/{REPO}/resolve/main/{j['video']}", timeout=300); r.raise_for_status(); open("v.mp4", "wb").write(r.content)
    x0, y0, x1, y1 = j.get("teil", [0, 0, 1, 1]); ims = []
    for t in j["zeiten"]:
        subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", "v.mp4", "-frames:v", "1", "-vf",
                        f"crop=iw*{x1 - x0:.4f}:ih*{y1 - y0:.4f}:iw*{x0:.4f}:ih*{y0:.4f},scale={j.get('breite', 400)}:-2", "f.jpg"], check=True)
        im = Image.open("f.jpg").convert("RGB"); d = ImageDraw.Draw(im); d.rectangle([0, 0, 44, 14], fill=(0, 0, 0)); d.text((3, 1), f"{t:.2f}", fill=(255, 230, 0))
        for a in j.get("linien", []):
            y = int(im.size[1] * (a - y0) / (y1 - y0)); d.line([(0, y), (im.size[0], y)], fill=(255, 0, 0))
        ims.append(im)
    w, h = ims[0].size; sp = j.get("spalten", 5); sh = Image.new("RGB", (w * sp, h * ((len(ims) + sp - 1) // sp)))
    for i, im in enumerate(ims): sh.paste(im, ((i % sp) * w, (i // sp) * h))
    sh.save("s.jpg", quality=88); api.upload_file(path_or_fileobj="s.jpg", path_in_repo=j["ziel"], repo_id=REPO, repo_type="dataset"); print("OK", j["ziel"], sh.size, flush=True)
