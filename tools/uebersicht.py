# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow"]
# ///
# Übersicht fertiger Boards für Kev: env LISTE = JSON [["So 06:00", "Link"], …] · env ZIEL = "boards144/Sonntag-Teil1.jpg" · env SPALTEN = 5
import os, io, json, requests
from huggingface_hub import HfApi
from PIL import Image, ImageDraw, ImageFont
L = json.loads(os.environ['LISTE']); sp = int(os.environ.get('SPALTEN', '5')); w, h, k = 540, 675, 60
f = ImageFont.truetype(io.BytesIO(requests.get('https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/tools/fonts/Poppins-Bold.ttf', timeout=60).content), 38)
s = Image.new('RGB', (sp * w, ((len(L) + sp - 1) // sp) * (h + k)), 'white'); d = ImageDraw.Draw(s)
for i, (t, u) in enumerate(L):
    r = requests.get(u, timeout=120); r.raise_for_status(); x, y = (i % sp) * w, (i // sp) * (h + k)
    d.text((x + 12, y + 4), t, font=f, fill=(0, 0, 0)); s.paste(Image.open(io.BytesIO(r.content)).convert('RGB').resize((w - 8, h), Image.LANCZOS), (x + 4, y + k)); print('ok', t, flush=True)
b = io.BytesIO(); s.save(b, 'JPEG', quality=88)
HfApi(token=os.environ['HF_TOKEN']).upload_file(path_or_fileobj=b.getvalue(), path_in_repo=os.environ['ZIEL'], repo_id='kevrsztorm/fitmitkev-bilder', repo_type='dataset'); print('FERTIG', os.environ['ZIEL'])
