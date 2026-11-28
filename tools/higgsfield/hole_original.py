# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow"]
# ///
# Higgsfield-Ergebnisse (cloudfront) in ORIGINALGRÖSSE holen (kein Zuschnitt) und als JPG in einen Datensatz legen,
# dazu je Ordner einen Auswahlbogen. Für Karussell-Bilder aus Kevs Küche: Ziel ist der PRIVATE Datensatz.
# Der HF-Token geht nur an Hugging Face, nie an die Bild-Adresse.
# env JOBS = JSON [[url, "ordner/name.jpg"], ...]   env REPO (Standard: kevrsztorm/fitmitkev-karussells)   env MAXH (Standard 2160)
import os, io, json, requests
from huggingface_hub import HfApi
from PIL import Image, ImageDraw
TOK = os.environ["HF_TOKEN"]; api = HfApi(token=TOK); REPO = os.environ.get("REPO", "kevrsztorm/fitmitkev-karussells"); MAXH = int(os.environ.get("MAXH", "2160"))
J = json.loads(os.environ["JOBS"]); thumbs = []
for url, ziel in J:
    im = Image.open(io.BytesIO(requests.get(url, timeout=180).content)).convert("RGB"); w, h = im.size
    if h > MAXH: im = im.resize((round(w * MAXH / h), MAXH), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=94)
    api.upload_file(path_or_fileobj=b.getvalue(), path_in_repo=ziel, repo_id=REPO, repo_type="dataset"); print("OK", ziel, (w, h), "->", im.size, flush=True)
    t = im.copy(); t.thumbnail((360, 480)); thumbs.append((ziel, t))
cols = min(4, len(thumbs)); rows = (len(thumbs) + cols - 1) // cols
sh = Image.new("RGB", (cols * 360, rows * 510), "white"); d = ImageDraw.Draw(sh)
for i, (z, t) in enumerate(thumbs):
    x, y = (i % cols) * 360, (i // cols) * 510; sh.paste(t, (x, y + 30)); d.rectangle((x, y, x + 360, y + 30), fill=(0, 0, 0)); d.text((x + 6, y + 4), z.split("/")[-1][:-4], fill=(255, 255, 0), font_size=20)
b = io.BytesIO(); sh.save(b, "JPEG", quality=88); ordner = "/".join(J[0][1].split("/")[:-1])
api.upload_file(path_or_fileobj=b.getvalue(), path_in_repo=f"{ordner}/_auswahl_{os.environ.get('BOGEN', '1')}.jpg", repo_id=REPO, repo_type="dataset"); print("Bogen", ordner)
