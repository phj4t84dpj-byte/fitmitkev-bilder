# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "pillow"]
# ///
# Kurzbogen: je Video eine Zeile mit gleichmäßig verteilten Standbildern (schneller Blick auf viele fertige Reels, z. B. für die TikTok-Sets).
# env VIDEOS = JSON [["Name", "Pfad im Datensatz oder URL"], …] · env BILDER (10) · env BREITE (200) · env ZIEL = Pfad im Datensatz (…jpg)
# Druckt je Video Dauer, Größe und ob eine Tonspur da ist. Kostet keine Credits.
import os, json, re, subprocess, requests, imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont
from huggingface_hub import HfApi
FF = imageio_ffmpeg.get_ffmpeg_exe(); REPO = "kevrsztorm/fitmitkev-bilder"; BASIS = f"https://huggingface.co/datasets/{REPO}/resolve/main/"
N = int(os.environ.get("BILDER", "10")); B = int(os.environ.get("BREITE", "200")); H = round(B * 16 / 9); KOPF = 30
font = ImageFont.load_default(size=22); klein = ImageFont.load_default(size=18); zeilen = []
for name, u in json.loads(os.environ["VIDEOS"]):
    r = requests.get(u if u.startswith("http") else BASIS + u, timeout=300)
    if r.status_code != 200: print("FEHLT", name, u, r.status_code, flush=True); continue
    open("v.mp4", "wb").write(r.content); e = subprocess.run([FF, "-i", "v.mp4"], capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e).groups(); d = int(h) * 3600 + int(m) * 60 + float(s)
    g = re.search(r"Video:.*?, (\d{2,5}x\d{2,5})", e).group(1); print(f"{name}: {d:.2f} s, {g}, Ton {'Audio:' in e}", flush=True)
    z = Image.new("RGB", (B * N, H + KOPF), (20, 20, 20)); q = ImageDraw.Draw(z); q.text((6, 3), f"{name}  ({d:.1f} s)  {u.rsplit('/', 1)[-1]}", fill=(255, 230, 0), font=font)
    for i in range(N):
        t = 0.35 + (d - 0.6) * i / (N - 1); subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", "v.mp4", "-frames:v", "1", "-vf", f"scale={B}:{H}", "-q:v", "3", "f.jpg"], check=True)
        z.paste(Image.open("f.jpg").convert("RGB"), (i * B, KOPF)); q.rectangle((i * B, KOPF, i * B + 48, KOPF + 21), fill=(0, 0, 0)); q.text((i * B + 3, KOPF), f"{t:.1f}", fill=(255, 230, 0), font=klein)
    zeilen.append(z)
aus = Image.new("RGB", (B * N, sum(z.height for z in zeilen))); y = 0
for z in zeilen: aus.paste(z, (0, y)); y += z.height
aus.save("k.jpg", quality=85); HfApi(token=os.environ["HF_TOKEN"]).upload_file(path_or_fileobj="k.jpg", path_in_repo=os.environ["ZIEL"], repo_id=REPO, repo_type="dataset"); print("OK", os.environ["ZIEL"], aus.size)
