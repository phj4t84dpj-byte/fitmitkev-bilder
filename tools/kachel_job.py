# /// script
# dependencies = ["huggingface_hub>=0.34", "pillow", "numpy", "scipy", "requests"]
# ///
# Neue Zutaten-Kacheln aus Fotos mit weißem Hintergrund freistellen und als PNG in den Datensatz legen: kacheln/<name>.png
# (board_job.py holt alle PNG aus kacheln/ vor dem Bauen in die Kachel-Bibliothek; die Fotos macht tools/hfbild/hf_bild.py).
# env KACHELN = JSON {"schupfnudeln": "g142/k_schupfnudeln_z1.jpg", …} · env BOGEN = kacheln/_bogen_1.jpg (Übersicht auf Board-Beige) · env TARGET = längste Seite (Standard 150)
import os, io, json, requests, numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageFont
from scipy import ndimage as ndi
from huggingface_hub import HfApi, CommitOperationAdd
DS = 'kevrsztorm/fitmitkev-bilder'; TARGET = int(os.environ.get('TARGET', '150'))
def cut_white(im, target=TARGET):                          # gleiche Rechnung wie tools/g93/tiles_new.py
    im = im.convert('RGB'); w, h = im.size; fill = im.copy()
    for pt in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1), (w // 2, 0), (0, h // 2), (w - 1, h // 2), (w // 2, h - 1)]:
        try: ImageDraw.floodfill(fill, pt, (255, 0, 255), thresh=40)
        except Exception: pass
    fa = np.asarray(fill); bg = (fa[:, :, 0] == 255) & (fa[:, :, 1] == 0) & (fa[:, :, 2] == 255)
    ia = np.asarray(im).astype(int); neutral = (ia.min(axis=2) > 150) & ((ia.max(axis=2) - ia.min(axis=2)) < 26)
    lab0, n0 = ndi.label(bg | neutral)
    if n0: bg = np.isin(lab0, np.unique(lab0[bg])) & (lab0 > 0)
    obj = ndi.binary_fill_holes(~bg); lab, n = ndi.label(obj)
    if n > 1:
        sizes = ndi.sum(obj, lab, range(1, n + 1)); keep = [i + 1 for i, s in enumerate(sizes) if s >= 0.02 * sizes.max()]; obj = np.isin(lab, keep)
    a = ndi.gaussian_filter(obj.astype(float), 1.0); ys, xs = np.where(obj); y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    t = Image.fromarray(np.dstack([np.asarray(im), (a * 255).astype(np.uint8)]).astype(np.uint8), 'RGBA').crop((max(0, x0 - 4), max(0, y0 - 4), x1 + 5, y1 + 5))
    s = target / max(t.width, t.height); t = t.resize((round(t.width * s), round(t.height * s)), Image.LANCZOS)
    pad = 24; canvas = Image.new('RGBA', (t.width + 2 * pad, t.height + 2 * pad), (0, 0, 0, 0)); sh = Image.new('RGBA', canvas.size, (0, 0, 0, 0)); alpha = Image.new('L', canvas.size, 0); alpha.paste(t.split()[3], (pad + 3, pad + 10))
    alpha = alpha.filter(ImageFilter.GaussianBlur(7)).point(lambda v: int(v * 0.45)); sh.paste((45, 32, 20, 255), (0, 0), alpha)
    canvas = Image.alpha_composite(canvas, sh); canvas.alpha_composite(t, (pad, pad)); return canvas
ops = []; fertig = []
for name, pfad in json.loads(os.environ['KACHELN']).items():
    q = requests.get(f'https://huggingface.co/datasets/{DS}/resolve/main/{pfad}', timeout=120); q.raise_for_status()
    k = cut_white(Image.open(io.BytesIO(q.content))); b = io.BytesIO(); k.save(b, 'PNG'); ops.append(CommitOperationAdd(path_in_repo=f'kacheln/{name}.png', path_or_fileobj=b.getvalue())); fertig.append((name, k)); print('OK', name, k.size, flush=True)
s = Image.new('RGB', (420 * len(fertig), 470), (240, 228, 208)); d = ImageDraw.Draw(s); f = ImageFont.load_default(28)
for i, (n, k) in enumerate(fertig):
    g = k.resize((k.width * 2, k.height * 2), Image.LANCZOS); s.paste(g, (i * 420 + (420 - g.width) // 2, 40 + (400 - g.height) // 2), g); d.text((i * 420 + 10, 6), n, fill=(0, 0, 0), font=f)
b = io.BytesIO(); s.save(b, 'JPEG', quality=92); ops.append(CommitOperationAdd(path_in_repo=os.environ.get('BOGEN') or 'kacheln/_bogen.jpg', path_or_fileobj=b.getvalue()))
HfApi(token=os.environ['HF_TOKEN']).create_commit(repo_id=DS, repo_type='dataset', operations=ops, commit_message='Neue Kacheln'); print('HOCHGELADEN', len(ops), flush=True)
