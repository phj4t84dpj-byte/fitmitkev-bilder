# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow", "imageio-ffmpeg"]
# ///
# Eine einzelne Einstellung eines Videos am Rand beschneiden (z. B. Fingerspitze am oberen Bildrand) – der ORIGINALTON BLEIBT.
# Gedacht für die Kuchenherz-Reels mit Originalton (ASMR): tools/video/umschnitt.py liefert ein stummes Video und passt dort nicht.
# env QUELLE = Pfad des Videos im Datensatz kevrsztorm/fitmitkev-bilder (z. B. "nischenreels1912/KH_Erdnussberge.mp4")
# env ZIEL = Zielpfad im Datensatz
# env ZEIT = eine Sekunde, die in der betroffenen Einstellung liegt (die Schnitte davor und danach werden gesucht)
# env AUSSCHNITT = JSON [x0, y0, x1, y1] in Anteilen von Breite/Höhe, gleiches Seitenverhältnis (z. B. [0.04, 0.08, 0.96, 1.0])
# env SCHWELLE (Schnitt-Erkennung, Standard 0.30)
# Ergebnis: ZIEL (H.264, Ton unverändert kopiert) + <Name>_bogen24.jpg (24 Standbilder rund um die Einstellung).
import os, re, json, subprocess, requests
from PIL import Image
from huggingface_hub import HfApi
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"
SRC = os.environ["QUELLE"]; ZIEL = os.environ["ZIEL"]; T = float(os.environ["ZEIT"]); X0, Y0, X1, Y1 = json.loads(os.environ["AUSSCHNITT"])
SCHWELLE = float(os.environ.get("SCHWELLE", "0.30"))
open("v.mp4", "wb").write(requests.get(f"https://huggingface.co/datasets/{REPO}/resolve/main/{SRC}", timeout=300).content)
e = subprocess.run([FF, "-i", "v.mp4"], capture_output=True, text=True).stderr
h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e).groups(); dv = int(h) * 3600 + int(m) * 60 + float(s)
w, hh = map(int, re.search(r"Video: .*?, (\d{3,4})x(\d{3,4})", e).groups())
r = subprocess.run([FF, "-i", "v.mp4", "-vf", f"select='gt(scene,{SCHWELLE})',showinfo", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
cuts = [float(x) for x in re.findall(r"pts_time:([\d.]+)", r)]
print("Dauer", dv, w, hh, "Schnitte", cuts, "Ton", "Audio:" in e, flush=True)
a = max([c for c in cuts if c <= T] or [0.0]); b = min([c for c in cuts if c > T] or [dv])
print("Einstellung", a, b, flush=True)
cw, ch = round(w * (X1 - X0) / 2) * 2, round(hh * (Y1 - Y0) / 2) * 2
teile = []
if a > 0.01: teile.append(f"[0:v]trim=0:{a:.3f},setpts=PTS-STARTPTS[v0]")
teile.append(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,crop={cw}:{ch}:{round(w * X0)}:{round(hh * Y0)},scale={w}:{hh}:flags=lanczos,setsar=1[v1]")
if b < dv - 0.01: teile.append(f"[0:v]trim={b:.3f},setpts=PTS-STARTPTS[v2]")
namen = "".join(re.findall(r"\[v\d\]$", t)[0] for t in teile)
fc = ";".join(teile) + f";{namen}concat=n={len(teile)}:v=1:a=0,format=yuv420p[v]"
x = subprocess.run([FF, "-y", "-loglevel", "error", "-i", "v.mp4", "-filter_complex", fc, "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-preset", "medium",
                    "-crf", "16", "-c:a", "copy", "-movflags", "+faststart", "out.mp4"], capture_output=True, text=True)
if x.returncode: print(x.stderr); raise SystemExit(1)
e2 = subprocess.run([FF, "-i", "out.mp4"], capture_output=True, text=True).stderr
h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e2).groups(); d2 = int(h) * 3600 + int(m) * 60 + float(s)
print("neu", d2, "Ton", "Audio:" in e2, flush=True)
assert abs(d2 - dv) < 0.15 and "Audio:" in e2, (dv, d2)
ims = []
for i in range(24):
    t = max(0.0, min(dv - 0.05, a - 0.5 + (b - a + 1.0) * i / 23))
    subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", "out.mp4", "-frames:v", "1", "-q:v", "3", f"f{i}.jpg"])
    ims.append(Image.open(f"f{i}.jpg").convert("RGB").resize((270, 480)))
S = Image.new("RGB", (270 * 8, 480 * 3))
for i, im in enumerate(ims): S.paste(im, ((i % 8) * 270, (i // 8) * 480))
S.save("bogen.jpg", quality=88)
api.upload_file(path_or_fileobj="out.mp4", path_in_repo=ZIEL, repo_id=REPO, repo_type="dataset")
api.upload_file(path_or_fileobj="bogen.jpg", path_in_repo=ZIEL[:-4] + "_bogen24.jpg", repo_id=REPO, repo_type="dataset")
print("OK", ZIEL, flush=True)
