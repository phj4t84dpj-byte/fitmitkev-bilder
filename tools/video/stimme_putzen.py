# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg"]
# ///
# KI-Stimme säubern: Mikrofon-Ploppen (tiefe Druckstöße bei P/B/Sp) und Knackser am Anfang entfernen.
# env JOBS = JSON [[url, "ordner/<Name>.mp3"], ...]  (Higgsfield-Links ohne Token; der HF-Token geht nur an Hugging Face)
# Filter siehe PUTZEN – dieselbe Kette nutzt reel_ton.py.
import os, json, subprocess, requests
from huggingface_hub import HfApi
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"
PUTZEN = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,"
          "highpass=f=100:poles=2,"
          "adeclick,"
          "acompressor=threshold=-18dB:ratio=3:attack=2:release=60,"
          "afade=t=in:st=0:d=0.08")
def pegel(p, a, d):
    r = subprocess.run([FF, "-ss", str(a), "-t", str(d), "-i", p, "-af", "astats=metadata=0", "-f", "null", "-"], capture_output=True, text=True).stderr
    pk = [l.split(":")[-1].strip() for l in r.splitlines() if "Peak level dB" in l]
    return pk[-1] if pk else "?"
for url, ziel in json.loads(os.environ["JOBS"]):
    open("in.mp3", "wb").write(requests.get(url, timeout=300).content)
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", "in.mp3", "-af", PUTZEN, "-b:a", "192k", "out.mp3"], check=True)
    print(ziel, "vorher Spitze 0-0.4 s:", pegel("in.mp3", 0, 0.4), "| Rest:", pegel("in.mp3", 0.4, 30),
          "|| nachher 0-0.4 s:", pegel("out.mp3", 0, 0.4), "| Rest:", pegel("out.mp3", 0.4, 30), flush=True)
    api.upload_file(path_or_fileobj="out.mp3", path_in_repo=ziel, repo_id=REPO, repo_type="dataset")
print("fertig")
