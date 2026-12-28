# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "pillow"]
# ///
# Textproben für die Airfryer-Reihe auf einem Standbild: Titel mittig (Sofia Sans, wie die normale Instagram-Schrift), Zahl rot mit weißem Rand rechts darunter, Untertitel im unteren Viertel.
# env RAW (Repo-Stand), VIDEO (HF-Link), PROBEN = JSON [{"nr":1,"titel":["Zeile 1","Zeile 2"],"zahl":"1/100","ut":"…","t":1.2}], ZIEL (Ordner auf HF)
import os, json, subprocess, requests, imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont
from huggingface_hub import HfApi
FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"; RAW = os.environ["RAW"]; Z = os.environ["ZIEL"]
def lade(u, p):
    r = requests.get(u, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
lade(RAW + "/tools/fonts/SofiaSans-ExtraBold.ttf", "t.ttf"); lade(RAW + "/tools/fonts/" + os.environ.get("ZAHL_SCHRIFT", "CherryBombOne-Regular.ttf"), "z.ttf"); lade(os.environ["VIDEO"], "v.mp4")
W, H = 1080, 1920; ROT = (235, 64, 84)
def zeile(d, txt, y, gr, pfad="t.ttf", cx=W / 2, farbe=(255, 255, 255), rand=(0, 0, 0), dick=0.055, maxb=0.86):
    f = ImageFont.truetype(pfad, gr)
    while f.getlength(txt) > W * maxb: gr -= 1; f = ImageFont.truetype(pfad, gr)
    d.text((cx, y), txt, font=f, fill=farbe, stroke_width=max(3, round(gr * dick)), stroke_fill=rand, anchor="mm"); return gr
ims = []
for p in json.loads(os.environ["PROBEN"]):
    subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{p.get('t', 1.2):.2f}", "-i", "v.mp4", "-frames:v", "1", "-vf", f"scale={W}:{H}:flags=lanczos", "f.png"], check=True)
    im = Image.open("f.png").convert("RGB"); d = ImageDraw.Draw(im); y = H * 0.205
    for z in p["titel"]: zeile(d, z, y, 94); y += H * 0.0495
    fz = ImageFont.truetype("z.ttf", 92); b = fz.getlength(p["zahl"]); cx = min(W * 0.71, W * 0.93 - b / 2)
    zeile(d, p["zahl"], y + H * 0.004, 92, "z.ttf", cx, ROT, (255, 255, 255), 0.07)
    zeile(d, p["ut"], H * 0.757, 88)
    n = f"Titel-{p['nr']:02d}.jpg"; im.save(n, quality=92); api.upload_file(path_or_fileobj=n, path_in_repo=f"{Z}/{n}", repo_id=REPO, repo_type="dataset"); ims.append((p["nr"], im)); print("OK", n, flush=True)
w, h = 540, 960; sp = 5; sh = Image.new("RGB", (w * sp + 20 * (sp + 1), (h + 90) * ((len(ims) + sp - 1) // sp) + 20), (255, 255, 255)); d = ImageDraw.Draw(sh); f = ImageFont.truetype("t.ttf", 64)
for i, (nr, im) in enumerate(ims):
    x = 20 + (i % sp) * (w + 20); y = 80 + (i // sp) * (h + 90); sh.paste(im.resize((w, h), Image.LANCZOS), (x, y)); d.text((x + w / 2, y - 38), f"Nr. {nr}", font=f, fill=(0, 0, 0), anchor="mm")
sh.save("bogen.jpg", quality=90); api.upload_file(path_or_fileobj="bogen.jpg", path_in_repo=f"{Z}/Titel-Bogen.jpg", repo_id=REPO, repo_type="dataset"); print("FERTIG")
