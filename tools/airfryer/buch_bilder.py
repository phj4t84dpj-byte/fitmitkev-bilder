# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "pillow"]
# ///
# Bilder fürs Airfryer-Rezeptbuch (Kev Fr 1.1.2027, 17:50): je Rezept ein sauberes Standbild OHNE Schrift,
# dieselbe Stelle im Rohvideo wie beim Reel-Cover (tools/airfryer/cover_fertig_a.json / _b.json). Keine neu erzeugten Essensfotos.
# Ergebnis: <ZIEL>/Airfryer-Bild-NNN.jpg (Hochformat 1080 × 1920) und Übersichts-Bögen <ZIEL>/Airfryer-Bilder-Bogen-N.jpg.
# env RAW (Repo-Stand), ZIEL (Ordner auf HF, Standard airfryer/buch).
import os, json, subprocess, requests, imageio_ffmpeg
from PIL import Image, ImageDraw
from huggingface_hub import HfApi, CommitOperationAdd
FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"
RAW = os.environ["RAW"]; Z = os.environ.get("ZIEL", "airfryer/buch"); W, H = 1080, 1920
HFU = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
L = []
for n in ("a", "b"): L += requests.get(f"{RAW}/tools/airfryer/cover_fertig_{n}.json", timeout=60).json()
NUR = [int(x) for x in os.environ.get("NUR", "").split(",") if x.strip()]   # z. B. NUR=100: nur diese Rezepte, Bogen heißt dann …-Bogen-neu-N.jpg
if NUR: L = [r for r in L if r["nr"] in NUR]
ops = []; zellen = []
for r in L:
    v = requests.get(HFU + r["video"], timeout=300); v.raise_for_status(); open("v.mp4", "wb").write(v.content)
    n = f"Airfryer-Bild-{r['nr']:03d}.jpg"
    subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{r['t'][0]:.2f}", "-i", "v.mp4", "-frames:v", "1", "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}", "f.png"], check=True)
    im = Image.open("f.png").convert("RGB"); im.save(n, quality=93)
    ops.append(CommitOperationAdd(path_in_repo=f"{Z}/{n}", path_or_fileobj=n)); zellen.append((str(r["nr"]) + " " + " ".join(r["name"]), im.resize((270, 480), Image.LANCZOS)))
    print("OK", r["nr"], " ".join(r["name"]), flush=True)
for b in range(0, len(zellen), 40):
    teil = zellen[b:b + 40]; zeil = (len(teil) + 9) // 10
    sh = Image.new("RGB", (10 * 278 + 8, zeil * 524 + 8), (255, 255, 255)); d = ImageDraw.Draw(sh)
    for i, (t, im) in enumerate(teil):
        x = 8 + (i % 10) * 278; y = 8 + (i // 10) * 524; sh.paste(im, (x, y)); d.text((x + 2, y + 484), t[:38], fill=(0, 0, 0))
    n = f"Airfryer-Bilder-Bogen-{'neu-' if NUR else ''}{b // 40 + 1}.jpg"; sh.save(n, quality=88); ops.append(CommitOperationAdd(path_in_repo=f"{Z}/{n}", path_or_fileobj=n))
api.create_commit(repo_id=REPO, repo_type="dataset", operations=ops, commit_message="Airfryer-Buch: saubere Standbilder je Rezept")
print("FERTIG", len(L), "Bilder in", Z)
