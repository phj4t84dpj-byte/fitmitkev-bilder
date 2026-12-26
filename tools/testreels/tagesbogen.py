# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow"]
# ///
# Tagesbogen für Kev: setzt die einzelnen Bögen <Name>_bogen.jpg (aus fassungen.py) untereinander, mit Kopf, Zwischenbändern und einer roten Marke je Reel.
# Läuft als HF-Auftrag, damit ich nur den fertigen Bogen ansehen muss (zehn einzelne Bögen kosten sonst viel Platz im Verlauf).
# env ZEILEN = JSON [{"bild": "testreels3112/Name_bogen.jpg", "marke": "1 · 07:40 Uhr", "band": "Silvester-Snacks"}, …]   ("band" nur, wo ein gelbes Zwischenband davor stehen soll)
# env KOPF   = JSON ["Überschrift", "Zeile 2", "Zeile 3"]   (Zeile 2 und 3 dürfen fehlen)
# env ZIEL   = Pfad im Datensatz für den fertigen Bogen · env RAW = Basis der Repo-Dateien (für die Schrift) · env GUETE = JPEG-Qualität (88)
import os, json, io, time, requests
from PIL import Image, ImageDraw, ImageFont
from huggingface_hub import HfApi, hf_hub_download
REPO = "kevrsztorm/fitmitkev-bilder"; TOKEN = os.environ["HF_TOKEN"]; api = HfApi(token=TOKEN)
RAW = os.environ.get("RAW", "https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main")
def lade(url):
    for v in range(5):
        r = requests.get(url, timeout=120)
        if r.ok: return r.content
        time.sleep(5 * (v + 1))
    r.raise_for_status()
SCHRIFT = {n: lade(f"{RAW}/tools/fonts/Poppins-{n}.ttf") for n in ("Bold", "SemiBold")}
def font(n, s): return ImageFont.truetype(io.BytesIO(SCHRIFT[n]), s)
Z = json.loads(os.environ["ZEILEN"]); K = json.loads(os.environ["KOPF"])
ims = []
for z in Z:
    for v in range(5):
        try: p = hf_hub_download(REPO, z["bild"], repo_type="dataset", token=TOKEN, force_download=True); break
        except Exception as e:
            if v == 4: raise
            time.sleep(6 * (v + 1))
    ims.append(Image.open(p).convert("RGB")); print(z["bild"], ims[-1].size, flush=True)
W = max(im.size[0] for im in ims); gap = 26; zw = 70; kopf = 108 + 44 * (len(K) - 1)
H = kopf + sum(im.size[1] + gap for im in ims) + zw * sum(1 for z in Z if z.get("band"))
out = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(out)
d.text((14, 14), K[0], font=font("Bold", 50), fill="black")
for i, t in enumerate(K[1:]): d.text((14, 86 + 44 * i), t, font=font("SemiBold", 30), fill="#444")
y = kopf
for z, im in zip(Z, ims):
    if z.get("band"):
        d.rectangle((0, y, W, y + zw - 14), fill="#ffd400"); d.text((14, y + 4), z["band"], font=font("Bold", 38), fill="black"); y += zw
    out.paste(im, (0, y)); m = z.get("marke")
    if m:
        ft = font("Bold", 34); w = d.textlength(m, font=ft); yy = y + 51
        d.rounded_rectangle((W - w - 44, yy, W - 12, yy + 44), 10, fill="#c62828"); d.text((W - w - 28, yy - 4), m, font=ft, fill="white")
    y += im.size[1] + gap
out.save("tag.jpg", quality=int(os.environ.get("GUETE", "88")))
for v in range(5):
    try: api.upload_file(path_or_fileobj="tag.jpg", path_in_repo=os.environ["ZIEL"], repo_id=REPO, repo_type="dataset"); break
    except Exception as e:
        if v == 4: raise
        time.sleep(6 * (v + 1))
print("FERTIG", os.environ["ZIEL"], out.size, os.path.getsize("tag.jpg"), flush=True)
