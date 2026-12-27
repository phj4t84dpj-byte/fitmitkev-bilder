# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow", "imageio-ffmpeg"]
# ///
# Mehrere fertige Videos auf einen Blick prüfen: je Video 16 Bilder (2 Zeilen zu 8, 250 px breit), 3 Videos je Bogen. Für Shorts und TikTok aus schon gezeigten Reels (So 27.12.2026).
# env VIDEOS = JSON [["Name", "ordner/datei.mp4"], …] (Pfade im Datensatz) · env ZIEL = Ordner · Ergebnis <ZIEL>/_sammel_<n>.jpg, dazu Dauer, Größe und Tonspur im Protokoll
import os, json, re, subprocess, requests
from PIL import Image, ImageDraw, ImageFont
from huggingface_hub import HfApi
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"; HF = f"https://huggingface.co/datasets/{REPO}/resolve/main/"
B, N, SP, JE = 250, 16, 8, 3; font = ImageFont.load_default(size=22); V = json.loads(os.environ["VIDEOS"]); teile = []
for name, pfad in V:
    r = requests.get(HF + pfad, timeout=300, headers={"Authorization": f"Bearer {os.environ['HF_TOKEN']}"}); r.raise_for_status(); open("v.mp4", "wb").write(r.content)
    e = subprocess.run([FF, "-i", "v.mp4"], capture_output=True, text=True).stderr; h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e).groups(); d = int(h) * 3600 + int(m) * 60 + float(s)
    w = re.search(r"Video:.*?, (\d{2,5})x(\d{2,5})[ ,\[]", e).groups(); print(name, pfad, f"{d:.2f} s", "x".join(w), "Ton" if "Audio:" in e else "OHNE TON", flush=True)
    ims = []
    for i in range(N):
        t = .1 + (d - .3) * i / (N - 1)
        subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", "v.mp4", "-frames:v", "1", "-vf", f"scale={B}:-2", "f.png"], check=True)
        im = Image.open("f.png").convert("RGB"); k = ImageDraw.Draw(im); k.rectangle([0, 0, 60, 26], fill=(0, 0, 0)); k.text((4, 1), f"{t:.1f}", font=font, fill=(255, 230, 0)); ims.append(im)
    a, b = ims[0].size; S = Image.new("RGB", (a * SP, b * 2 + 30), "white"); ImageDraw.Draw(S).text((6, 2), f"{name}  {d:.1f} s", font=font, fill="black")
    for i, im in enumerate(ims): S.paste(im, (i % SP * a, 30 + i // SP * b))
    teile.append(S)
for n in range(0, len(teile), JE):
    g = teile[n:n + JE]; S = Image.new("RGB", (g[0].width, sum(x.height for x in g)), "white"); y = 0
    for x in g: S.paste(x, (0, y)); y += x.height
    S.save("s.jpg", quality=88); z = f"{os.environ['ZIEL']}/_sammel_{n // JE + 1}.jpg"; api.upload_file(path_or_fileobj="s.jpg", path_in_repo=z, repo_id=REPO, repo_type="dataset"); print("OK", z, S.size, flush=True)
