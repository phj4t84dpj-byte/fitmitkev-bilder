# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "pillow"]
# ///
# Sammelvideo zum Anschauen für Kev (Mo 28.12.2026, 12:30: „Kann ich irgendwie anders feedback geben ohne jedes reel einzeln herunterzuladen? Das stört irgendwie und frisst zu viel zeit“).
# Alle Reels hintereinander in EINEM Video, über jedem ein Streifen mit Nummer und Name (verdeckt nichts vom Reel). Nur zum Prüfen, wird nie veröffentlicht.
# env LISTE = JSON [["Nr. 1", "Croissant-Waffeln", url], ...] · ZIEL = Pfad im Datensatz · RAW = Basis der Repo-Dateien (Schrift)
import os, json, re, subprocess, requests
from PIL import Image, ImageDraw, ImageFont
from huggingface_hub import HfApi
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); W, H, S = 720, 1280, 120; L = json.loads(os.environ["LISTE"])
def lade(u, p): r = requests.get(u, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
def ff(*a): subprocess.run([FF, "-y", "-loglevel", "error", *a], check=True)
lade(os.environ["RAW"] + "/tools/fonts/SofiaSans-ExtraBold.ttf", "f.ttf"); teile = []; t = 0.0
for i, (nr, name, u) in enumerate(L):
    lade(u, "v.mp4"); im = Image.new("RGB", (W, S), (20, 20, 20)); d = ImageDraw.Draw(im); f = ImageFont.truetype("f.ttf", 60); b = f.getlength(nr); d.text((24, S / 2), nr, font=f, fill=(255, 214, 48), anchor="lm"); g = 44
    while ImageFont.truetype("f.ttf", g).getlength(name) > W - b - 72: g -= 1
    d.text((24 + b + 24, S / 2), name, font=ImageFont.truetype("f.ttf", g), fill=(255, 255, 255), anchor="lm"); im.save("k.png")
    e = subprocess.run([FF, "-i", "v.mp4"], capture_output=True, text=True).stderr; h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e).groups(); dv = int(h) * 3600 + int(m) * 60 + float(s)
    ff("-i", "v.mp4", "-loop", "1", "-i", "k.png", "-filter_complex", f"[0:v]scale={W}:{H},fps=30,setsar=1[a];[1:v]setsar=1[k];[k][a]vstack=inputs=2:shortest=1,format=yuv420p[v]", "-map", "[v]", "-map", "0:a:0", "-t", f"{dv:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "26", "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-ac", "2", f"t{i}.mp4")
    print(f"{nr} {name}: ab {int(t // 60)}:{int(t % 60):02d}", flush=True); t += dv; teile.append(f"file 't{i}.mp4'")
open("l.txt", "w").write("\n".join(teile)); ff("-f", "concat", "-safe", "0", "-i", "l.txt", "-c", "copy", "-movflags", "+faststart", "aus.mp4"); print("Länge", round(t), "s, MB", round(os.path.getsize("aus.mp4") / 1e6, 1))
ff("-i", "aus.mp4", "-vf", f"fps=1/7,scale=200:-2,tile=10x3", "-frames:v", "1", "b.jpg"); api = HfApi(token=os.environ["HF_TOKEN"]); z = os.environ["ZIEL"]
for p, q in (("aus.mp4", z), ("b.jpg", z.replace(".mp4", "_bogen.jpg"))): api.upload_file(path_or_fileobj=p, path_in_repo=q, repo_id="kevrsztorm/fitmitkev-bilder", repo_type="dataset")
r = requests.get(f"https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/{z}", headers={"Range": "bytes=0-99"}, timeout=60); print("Abruf ohne download:", r.status_code, r.headers.get("content-type"), r.headers.get("content-disposition"))
