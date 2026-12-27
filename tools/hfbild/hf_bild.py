# /// script
# dependencies = ["huggingface_hub>=0.34", "pillow"]
# ///
# Bilder über Hugging Face Inference (Guthaben von Kevs HF-Konto) erzeugen und als JPG 1024x1280 in den Datensatz legen.
# env JOBS = JSON (oder JOBS_URL = Link auf eine JSON-Datei mit derselben Liste) [[prompt, "ordner/<Key>_s1.jpg", "<modell oder leer>", <Startzahl oder nichts>], ...]; env MODEL = Standardmodell
# env BOGEN = "g141/_auswahl_1.jpg": alle neuen Bilder klein auf einen Übersichtsbogen (6 pro Reihe, mit Namen)
# Erfahrung So 27.12.2026: Tongyi-MAI/Z-Image-Turbo ist am besten (5–6 s je Bild, natürlich wie in einer echten Küche, hält den Bildaufbau „Essen nur in der unteren Hälfte“ ein).
#   Qwen/Qwen-Image: genau beim Gericht, füllt aber das ganze Bild · FLUX.1-Krea-dev: schönes Licht, erfindet Böden und Lichterketten · FLUX.2-dev: nur Bild-zu-Bild.
#   Nie „no …“ in den Prompt schreiben: das Verbotene erscheint dann oft (Kleeblatt, Wunderkerze, Sektglas). Nur beschreiben, was zu sehen sein soll.
import os, io, json, time
from huggingface_hub import HfApi, InferenceClient
from PIL import Image
TOK = os.environ["HF_TOKEN"]; api = HfApi(token=TOK); REPO = "kevrsztorm/fitmitkev-bilder"
MODEL = os.environ.get("MODEL", "Qwen/Qwen-Image"); PROVIDER = os.environ.get("PROVIDER", "auto")
cli = InferenceClient(provider=PROVIDER, api_key=TOK); FERTIG = []
import urllib.request
J = json.loads(urllib.request.urlopen(os.environ["JOBS_URL"]).read()) if os.environ.get("JOBS_URL") else json.loads(os.environ["JOBS"])
for item in J:
    prompt, ziel = item[0], item[1]; model = (item[2] if len(item) > 2 and item[2] else MODEL)
    for versuch in range(3):
        try:
            t = time.time()
            kw = {"seed": int(item[3])} if len(item) > 3 and item[3] not in (None, "") else {}
            im = cli.text_to_image(prompt, model=model, width=1024, height=1280, **kw)
            break
        except Exception as e:
            print("FEHLER", ziel, model, repr(e)[:400], flush=True); im = None; time.sleep(5)
    if im is None: continue
    im = im.convert("RGB"); w, h = im.size; r = 4 / 5
    if w / h > r: nw = round(h * r); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    elif w / h < r: nh = round(w / r); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    im = im.resize((1024, 1280), Image.LANCZOS); b = io.BytesIO(); im.save(b, "JPEG", quality=93)
    api.upload_file(path_or_fileobj=b.getvalue(), path_in_repo=ziel, repo_id=REPO, repo_type="dataset")
    print("OK", ziel, model, (w, h), f"{time.time()-t:.0f}s", flush=True); FERTIG.append((ziel, im))
if os.environ.get("BOGEN") and FERTIG:
    from PIL import ImageDraw, ImageFont
    B, H, N = 340, 425, 6; Z = -(-len(FERTIG) // N); s = Image.new("RGB", (B * N, (H + 26) * Z), "white"); d = ImageDraw.Draw(s); f = ImageFont.load_default(20)
    for i, (z, im) in enumerate(FERTIG):
        x, y = i % N * B, i // N * (H + 26); d.text((x + 4, y + 1), z.split("/")[-1][:-4], fill=(0, 0, 0), font=f); s.paste(im.resize((B - 6, H), Image.LANCZOS), (x, y + 25))
    b = io.BytesIO(); s.save(b, "JPEG", quality=88); api.upload_file(path_or_fileobj=b.getvalue(), path_in_repo=os.environ["BOGEN"], repo_id=REPO, repo_type="dataset"); print("BOGEN", os.environ["BOGEN"], len(FERTIG), flush=True)
