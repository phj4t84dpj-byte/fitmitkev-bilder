# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow", "imageio-ffmpeg"]
# ///
# Mehrere Higgsfield-Clips (cloudfront, ohne Token) zu einem Reel zusammensetzen, ohne Ton.
# env TEILE = JSON [url1, url2, ...], ZIEL = "ordner/<Name>.mp4"
# Ist der letzte Clip schon eine Verlängerung (enthält alle vorherigen, also deutlich länger), wird nur er genommen.
# Ergebnis: ZIEL (stumm, H.264) + ZIEL mit _bogen.jpg (16 Standbilder über die ganze Länge).
import os, json, re, subprocess, requests
from PIL import Image
from huggingface_hub import HfApi
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"
def info(p):
    e = subprocess.run([FF, "-i", p], capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e).groups()
    w, hh = re.search(r"Video: .*?, (\d{3,4})x(\d{3,4})", e).groups()
    return int(h) * 3600 + int(m) * 60 + float(s), int(w), int(hh)
def ff(*a):
    r = subprocess.run([FF, "-y", "-loglevel", "error", *a], capture_output=True, text=True)
    if r.returncode: print(r.stderr); raise SystemExit(1)
teile = json.loads(os.environ["TEILE"]); ziel = os.environ["ZIEL"]; dateien = []
for i, u in enumerate(teile):
    r = requests.get(u, timeout=300); r.raise_for_status(); open(f"t{i}.mp4", "wb").write(r.content)
    d, w, h = info(f"t{i}.mp4"); print("Teil", i, round(d, 2), w, h, flush=True); dateien.append((f"t{i}.mp4", d, w, h))
summe_vorher = sum(d for _, d, _, _ in dateien[:-1])
if len(dateien) > 1 and dateien[-1][1] >= summe_vorher + dateien[0][1] * 0.5:
    print("Letzter Teil ist schon die Verlängerung – nehme nur ihn", flush=True); dateien = [dateien[-1]]
W, H = dateien[0][2], dateien[0][3]
args, fc = [], ""
for i, (p, d, w, h) in enumerate(dateien):
    args += ["-i", p]; fc += f"[{i}:v]scale={W}:{H}:flags=lanczos,fps=24,setsar=1,format=yuv420p[v{i}];"
fc += "".join(f"[v{i}]" for i in range(len(dateien))) + f"concat=n={len(dateien)}:v=1:a=0[v]"
ff(*args, "-filter_complex", fc, "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-movflags", "+faststart", "out.mp4")
dv, _, _ = info("out.mp4"); print("Gesamt", round(dv, 2), flush=True)
ims = []
for k in range(16):
    t = dv * (k + 0.5) / 16; ff("-ss", f"{t:.2f}", "-i", "out.mp4", "-frames:v", "1", "-vf", "scale=240:-2", f"b{k:02d}.jpg"); ims.append(Image.open(f"b{k:02d}.jpg"))
bw, bh = ims[0].size; bogen = Image.new("RGB", (bw * 8, bh * 2), "white")
for k, im in enumerate(ims): bogen.paste(im, ((k % 8) * bw, (k // 8) * bh))
bogen.save("bogen.jpg", quality=85)
api.upload_file(path_or_fileobj="out.mp4", path_in_repo=ziel, repo_id=REPO, repo_type="dataset")
api.upload_file(path_or_fileobj="bogen.jpg", path_in_repo=ziel.replace(".mp4", "_bogen.jpg"), repo_id=REPO, repo_type="dataset")
print("OK", ziel, flush=True)
