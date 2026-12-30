# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "pillow"]
# ///
# Smartphone-CTA in ein fertiges Reel legen (Kev Di 29.12.2026: „Blende lieber generell ein Smartphone ein was ganz schnell durch das Ebook scrollt“). Ersetzt bei Plan-Reels die Karte aus buch_ende.py.
# env RAW = Basis der Repo-Dateien (mit Commit) · env JOBS = JSON [{"name", "video": url, "handy": url (aus tools/buch/handy.py: links Bild, rechts Deckkraft), "ziel": Ordner, "endung": "_handyFB", "ab": Sekunde}]
# Ergebnis: <ziel>/<name><endung>.mp4 und <ziel>/<name><endung>_check.jpg (10 Standbilder). Kostet keine Credits.
import os, sys, json, re, subprocess, requests, imageio_ffmpeg
from PIL import Image
from huggingface_hub import HfApi
FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"
def lade(u, p): r = requests.get(u, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
lade(os.environ["RAW"] + "/tools/video/ki_markieren.py", "ki_markieren.py"); sys.path.insert(0, os.getcwd())
from ki_markieren import ki_markieren
def dauer(p):
    e = subprocess.run([FF, "-i", p], capture_output=True, text=True).stderr; h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e).groups(); return int(h) * 3600 + int(m) * 60 + float(s)
def ff(*a):
    r = subprocess.run([FF, "-y", "-loglevel", "error", *a], capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2500:]); raise SystemExit(1)
for j in json.loads(os.environ["JOBS"]):
    lade(j["video"], "v.mp4"); lade(j["handy"], "h.mp4"); dv, dh = dauer("v.mp4"), dauer("h.mp4"); ab = round(dv - dh, 3) if j["ab"] == "auto" else float(j["ab"]); n = j["name"] + j.get("endung", "_handy")
    print(n, "Reel", dv, "Handy", dh, "ab", ab, "bis", round(ab + dh, 2), flush=True); assert abs(ab + dh - dv) < 0.35, "Handy passt nicht zum Ende"
    fk = (f"[1:v]split[x][y];[x]crop=720:1280:0:0,format=rgb24[b];[y]crop=720:1280:720:0,format=gray[a];[b][a]alphamerge,setpts=PTS+{ab:.3f}/TB[h];"
          f"[0:v][h]overlay=0:0:eof_action=pass:format=auto,format=yuv420p[v]")
    ff("-i", "v.mp4", "-i", "h.mp4", "-filter_complex", fk, "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-c:a", "copy", "-t", f"{dv:.3f}", "-movflags", "+faststart", "out.mp4")
    assert abs(dauer("out.mp4") - dv) < 0.15; ims = []
    for i, t in enumerate([ab - 0.2, ab + 0.15, ab + 0.5, ab + 0.95, ab + 1.3, ab + 1.9, ab + 2.6, ab + 3.6, dv - 0.6, dv - 0.12]):
        ff("-ss", f"{t:.2f}", "-i", "out.mp4", "-frames:v", "1", "-vf", "scale=360:-2", "-q:v", "3", "c.jpg"); ims.append(Image.open("c.jpg").convert("RGB"))
    s = Image.new("RGB", (366 * 5, 646 * 2), "white"); [s.paste(x, ((i % 5) * 366, (i // 5) * 646)) for i, x in enumerate(ims)]; s.save("check.jpg", quality=88); ki_markieren("out.mp4")
    for a, b in (("out.mp4", ".mp4"), ("check.jpg", "_check.jpg")): api.upload_file(path_or_fileobj=a, path_in_repo=f"{j['ziel']}/{n}{b}", repo_id=REPO, repo_type="dataset")
    print("OK", n, flush=True)
