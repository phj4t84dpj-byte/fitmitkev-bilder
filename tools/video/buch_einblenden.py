# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg"]
# ///
# Buch-Karte (buch_overlay/<buch>.png aus tools/video/buch_karte.py) in ein Reel einblenden, ab AB Sekunden bis zum Ende.
# Kev 2.12. 18:32: Karte immer nur in den letzten 5 Sekunden -> "letzte": 5 im Job.
# env JOBS = JSON [{"name":..., "video":url, "buch":"weihnachtsbaeckerei|wohlfuehlkueche|festtagskueche", "ziel":"ordner", "ab":0.8}]
# env OVL = Basis-URL des Ordners buch_overlay/ (raw GitHub mit Commit). Ergebnis: <ziel>/<name>_buch.mp4 + <name>_buch_check.jpg
import os, json, re, subprocess, requests
from huggingface_hub import HfApi
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"
OVL = os.environ["OVL"].rstrip("/")
def lade(u, p): r = requests.get(u, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
def info(p):
    e = subprocess.run([FF, "-i", p], capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e).groups()
    w, hh = re.search(r"Video: .*?, (\d{3,4})x(\d{3,4})", e).groups()
    return int(h) * 3600 + int(m) * 60 + float(s), int(w), int(hh), "Audio:" in e
def ff(*a):
    r = subprocess.run([FF, "-y", "-loglevel", "error", *a], capture_output=True, text=True)
    if r.returncode: print(r.stderr); raise SystemExit(1)
for j in json.loads(os.environ["JOBS"]):
    n = j["name"]; lade(j["video"], "v.mp4"); lade(f"{OVL}/{j['buch']}.png", "o.png")
    dv, w, h, ton = info("v.mp4"); ab = max(0.0, dv - float(j["letzte"])) if j.get("letzte") else float(j.get("ab", 0.8)); print(n, dv, w, h, ton, flush=True)
    fc = (f"[1:v]scale={w}:{h}:flags=lanczos,format=rgba,fade=t=in:st={ab:.2f}:d=0.4:alpha=1[o];"
          f"[0:v][o]overlay=0:0:enable='gte(t,{ab:.2f})',format=yuv420p[v]")
    args = ["-i", "v.mp4", "-loop", "1", "-t", f"{dv:.2f}", "-i", "o.png", "-filter_complex", fc, "-map", "[v]"]
    if ton: args += ["-map", "0:a", "-c:a", "copy"]
    ff(*args, "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-t", f"{dv:.2f}", "-movflags", "+faststart", "out.mp4")
    api.upload_file(path_or_fileobj="out.mp4", path_in_repo=f"{j['ziel']}/{n}_buch.mp4", repo_id=REPO, repo_type="dataset")
    ff("-ss", f"{min(dv - 0.5, ab + 3):.2f}", "-i", "out.mp4", "-frames:v", "1", "-vf", "scale=360:-2", "check.jpg")
    api.upload_file(path_or_fileobj="check.jpg", path_in_repo=f"{j['ziel']}/{n}_buch_check.jpg", repo_id=REPO, repo_type="dataset")
    print("OK", n, flush=True)
