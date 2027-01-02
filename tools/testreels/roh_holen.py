# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow", "imageio-ffmpeg"]
# ///
# Rohvideos (Muse) holen, in den Datensatz legen und je Video einen 60er-Bogen mit Sekundenangabe bauen.
# Druckt dazu die erkannten Schnitte (für die Teile in fassungen.py) und ob eine Tonspur da ist.
# env JOBS = JSON [[url, "ordner/<Name>.mp4"], ...] · env SCHWELLE (Schnitt-Erkennung, Standard 0.30)
# Alles geht in EINEM Commit hoch (Hugging Face erlaubt höchstens 256 Commits pro Stunde).
# Ergebnis: <Name>.mp4 und <Name>_bogen60.jpg (alle 0,25 s ein Bild, 10 Spalten).
import os, json, re, subprocess, requests
from PIL import Image, ImageDraw, ImageFont
from huggingface_hub import HfApi, CommitOperationAdd
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"
SCHWELLE = float(os.environ.get("SCHWELLE", "0.30")); B, SP = 190, 10
font = ImageFont.load_default(size=26); OPS = []
for nr, (url, ziel) in enumerate(json.loads(os.environ["JOBS"])):
    V, G = f"v{nr}.mp4", f"bogen{nr}.jpg"
    r = requests.get(url, timeout=300); r.raise_for_status(); open(V, "wb").write(r.content)
    e = subprocess.run([FF, "-i", V], capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e).groups(); dv = int(h) * 3600 + int(m) * 60 + float(s)
    w, hh = map(int, re.search(r"Video:.*?, (\d{2,5})x(\d{2,5})[ ,\[]", e).groups())
    x = subprocess.run([FF, "-i", V, "-vf", f"select='gt(scene,{SCHWELLE})',showinfo", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    cuts = [round(float(t), 2) for t in re.findall(r"pts_time:([\d.]+)", x)]
    print(ziel, "Dauer", dv, f"{w}x{hh}", "Ton", "Audio:" in e, "Schnitte", cuts, flush=True)
    n = int(dv / 0.25); ims = []
    for i in range(n):
        t = i * 0.25 + 0.05
        subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", V, "-frames:v", "1", "-vf", f"scale={B}:-2", "f.jpg"], check=True)
        im = Image.open("f.jpg").convert("RGB"); d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 74, 32], fill=(0, 0, 0)); d.text((5, 1), f"{t:.2f}", font=font, fill=(255, 230, 0)); ims.append(im)
    a, b = ims[0].size; S = Image.new("RGB", (a * SP, b * ((len(ims) + SP - 1) // SP)), "white")
    for i, im in enumerate(ims): S.paste(im, ((i % SP) * a, (i // SP) * b))
    S.save(G, quality=86)
    OPS += [CommitOperationAdd(path_in_repo=ziel, path_or_fileobj=V), CommitOperationAdd(path_in_repo=ziel.replace(".mp4", "_bogen60.jpg"), path_or_fileobj=G)]
    print("OK", ziel, S.size, flush=True)
api.create_commit(repo_id=REPO, repo_type="dataset", operations=OPS, commit_message=f"Rohvideos ({len(OPS)//2})")
print("HOCHGELADEN", len(OPS), flush=True)
