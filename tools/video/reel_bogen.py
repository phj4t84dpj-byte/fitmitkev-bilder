# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow", "imageio-ffmpeg"]
# ///
# Higgsfield-Videos (cloudfront, ohne Token) holen, als MP4 in den Datensatz legen und je Video einen Bogen mit 8 Standbildern bauen.
# env JOBS = JSON [[url, "ordner/<Name>.mp4"], ...]
# Für die genaue Prüfung (Hände, Finger): env ANZAHL (Standbilder, Standard 8), BREITE (Pixel je Bild, Standard 270),
# SPALTEN (Standard 4), NUR_BOGEN=1 (Video nicht noch einmal hochladen), ENDUNG (Standard "_bogen.jpg").
import os, json, subprocess, requests, glob
from PIL import Image, ImageDraw
from huggingface_hub import HfApi
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"
N = int(os.environ.get("ANZAHL", "8")); B = int(os.environ.get("BREITE", "270")); SP = int(os.environ.get("SPALTEN", "4"))
ENDUNG = os.environ.get("ENDUNG", "_bogen.jpg")
for url, ziel in json.loads(os.environ["JOBS"]):
    open("v.mp4", "wb").write(requests.get(url, timeout=300).content)
    if not os.environ.get("NUR_BOGEN"):
        api.upload_file(path_or_fileobj="v.mp4", path_in_repo=ziel, repo_id=REPO, repo_type="dataset")
    for f in glob.glob("f*.jpg"): os.remove(f)
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", "v.mp4", "-vf", f"fps={N}/15,scale={B}:-2", "f%02d.jpg"], check=True)
    fr = sorted(glob.glob("f*.jpg"))[:N]; ims = [Image.open(f) for f in fr]
    w, h = ims[0].size; sh = Image.new("RGB", (w * SP, h * ((len(ims) + SP - 1) // SP)), "white")
    for i, im in enumerate(ims): sh.paste(im, ((i % SP) * w, (i // SP) * h))
    sh.save("sheet.jpg", quality=88)
    api.upload_file(path_or_fileobj="sheet.jpg", path_in_repo=ziel.replace(".mp4", ENDUNG), repo_id=REPO, repo_type="dataset")
    print("OK", ziel, len(fr), flush=True)
