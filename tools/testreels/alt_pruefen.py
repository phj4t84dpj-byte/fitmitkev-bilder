# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow", "numpy", "imageio-ffmpeg", "faster-whisper==1.1.1"]
# ///
# Ältere fertige Reels für eine zweite Runde als Probe-Reel vorbereiten (23.12.2026, ohne neue Credits):
#   je Gericht ein 60er-Bogen vom Rohvideo (alle 0,25 s, mit Sekundenangabe) und der gesprochene Text aus der fertigen Stimm-Fassung mit Wortzeiten.
# env JOBS = JSON [["Name", Rohvideo-Link, Link der Stimm-Fassung], …] · env ZIEL = Ordner im Datensatz · env MODELL (Standard large-v3-turbo)
# Ergebnis: <ZIEL>/<Name>_bogen60.jpg; Dauer, Größe, Schnitte und Text stehen im Protokoll.
import os, json, re, subprocess, requests, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from huggingface_hub import HfApi
import imageio_ffmpeg
from faster_whisper import WhisperModel
FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"
B, SP = 190, 10; font = ImageFont.load_default(size=26); ZIEL = os.environ["ZIEL"]
M = WhisperModel(os.environ.get("MODELL", "large-v3-turbo"), device="cpu", compute_type="int8")
def hol(u, p):
    r = requests.get(u, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
for name, roh, stimme in json.loads(os.environ["JOBS"]):
    hol(roh, "v.mp4"); hol(stimme, "s.mp4")
    for p in ("v.mp4", "s.mp4"):
        e = subprocess.run([FF, "-i", p], capture_output=True, text=True).stderr
        h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e).groups(); d = int(h) * 3600 + int(m) * 60 + float(s)
        w, hh = map(int, re.search(r"Video:.*?, (\d{2,5})x(\d{2,5})[ ,\[]", e).groups()); print(name, p, f"{d:.2f} s", f"{w}x{hh}", re.search(r"([\d.]+) fps", e).group(1), "fps", "Ton", "Audio:" in e)
        if p == "v.mp4": dv = d
    x = subprocess.run([FF, "-i", "v.mp4", "-vf", "select='gt(scene,0.30)',showinfo", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    print("  Schnitte", [round(float(t), 2) for t in re.findall(r"pts_time:([\d.]+)", x)])
    ims = []
    for i in range(0 if name in os.environ.get("OHNE_BOGEN", "").split(",") else int(dv / 0.25)):
        t = i * 0.25 + 0.05
        subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", "v.mp4", "-frames:v", "1", "-vf", f"scale={B}:-2", "f.jpg"], check=True)
        im = Image.open("f.jpg").convert("RGB"); d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 74, 32], fill=(0, 0, 0)); d.text((5, 1), f"{t:.2f}", font=font, fill=(255, 230, 0)); ims.append(im)
    if ims:
        a, b = ims[0].size; S = Image.new("RGB", (a * SP, b * ((len(ims) + SP - 1) // SP)), "white")
        for i, im in enumerate(ims): S.paste(im, ((i % SP) * a, (i // SP) * b))
        S.save("bogen.jpg", quality=86); api.upload_file(path_or_fileobj="bogen.jpg", path_in_repo=f"{ZIEL}/{name}_bogen60.jpg", repo_id=REPO, repo_type="dataset")
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", "s.mp4", "-vn", "-ar", "16000", "-ac", "1", "s.wav"], check=True)
    x = wave.open("s.wav"); ton = np.frombuffer(x.readframes(x.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0      # als Zahlenreihe übergeben: das Datei-Lesen von faster-whisper verträgt sich nicht mit dem neuen PyAV
    seg, _ = M.transcribe(ton, language="de", word_timestamps=True, beam_size=5); W = [w for g in seg for w in g.words]
    print("  TEXT:", "".join(w.word for w in W).strip()); print("  ZEITEN:", " ".join(f"{i}:{w.word.strip()}@{w.start:.2f}" for i, w in enumerate(W)), f"| Ende {W[-1].end:.2f}" if W else "", flush=True)
