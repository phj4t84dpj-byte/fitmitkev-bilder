# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow", "numpy", "scipy", "opencv-python-headless", "playwright"]
# ///
# Bilder für Kuchenherz, Omas Kochtopf und Heißluftheld komplett als HF-Job bauen (Gegenstück zu board_job.py, seit So 27.12.2026).
# Weg: Repo (nur tools/) holen → Arbeitsordner wie in der Session → Fotos aus dem Datensatz → prep → renderP (Zettel: KH, OK) und renderH (Board mit Airfryer: HH) → hochladen.
# env SERIE = n34 · env COMMIT = voller Hash · env KEYS = "A,B" (leer: alle) · env FOTOS = JSON {"Key": "ordner/datei.jpg"} (Standard <serie>/<Key>_s1.jpg) · env ZIEL = boards140
# env BOGEN = JSON-Bögen für Kev (wie in board_job.py)
# Ergebnis: <ZIEL>/N34-<Key>.jpg und <ZIEL>/_sicht_n34.jpg (alle nebeneinander zum Prüfen)
import os, io, sys, json, glob, shutil, subprocess, requests
R = '/home/claude/fitmitkev-bilder'; W = '/home/claude/ws'; DS = 'kevrsztorm/fitmitkev-bilder'; SP = '/tmp/claude-0/-home-claude/62a14d94-6bfc-5e5c-b2da-15988fbe030e/scratchpad'
SERIE = os.environ['SERIE']; COMMIT = os.environ['COMMIT']; ZIEL = os.environ['ZIEL']; D = f'{W}/{SERIE}'; DRY = bool(os.environ.get('DRY')); py = sys.executable
def lauf(*a, **k):
    r = subprocess.run(a, capture_output=True, text=True, **k)
    if r.returncode: print('FEHLER', a[:4], r.stdout[-1500:], r.stderr[-2500:], flush=True); raise SystemExit(1)
    return r.stdout
if not DRY:
    os.makedirs(os.path.dirname(R), exist_ok=True)
    lauf('git', 'clone', '-q', '--depth', '1', '--filter=blob:none', '--sparse', '--no-checkout', 'https://github.com/phj4t84dpj-byte/fitmitkev-bilder.git', R)
    lauf('git', '-C', R, 'sparse-checkout', 'set', 'tools'); lauf('git', '-C', R, 'fetch', '-q', '--depth', '1', 'origin', COMMIT); lauf('git', '-C', R, 'checkout', '-q', COMMIT); print('Repo', COMMIT[:7], flush=True)
    lauf(py, '-m', 'playwright', 'install', '--with-deps', 'chromium'); lauf(py, f'{R}/tools/einrichten.py', W); print('Browser und Ordner da', flush=True)
    for d in ('raw', 'hero', 'hero_cut', 'hero_cut_m', 'out'): os.makedirs(f'{D}/{d}', exist_ok=True)
    for f in glob.glob(f'{R}/tools/{SERIE}/*.py'): shutil.copy(f, D)
    os.makedirs(f'{W}/fonts/gf/ofl/caveat', exist_ok=True)
    for f in glob.glob(f'{R}/tools/fonts/caveat-latin-*.woff2'): shutil.copy(f, f'{W}/fonts/gf/ofl/caveat/')
    os.makedirs(SP, exist_ok=True); shutil.copytree(f'{W}/fonts', f'{SP}/fonts', dirs_exist_ok=True); shutil.copytree(f'{R}/tools/logos', f'{SP}/logos', dirs_exist_ok=True)
from PIL import Image, ImageDraw, ImageFont
os.chdir(D); sys.path.insert(0, D); N = __import__(f'{SERIE}_data'); ART = {r['key']: r['stil'] for r in N.R}
KEYS = [k for k in (os.environ.get('KEYS') or '').split(',') if k] or list(ART); F = json.loads(os.environ.get('FOTOS') or '{}'); aus = {}
for k in KEYS:
    n = F.get(k, f'{SERIE}/{k}_s1.jpg'); p = f'{D}/raw/{k}_s1.jpg'
    if not DRY:
        q = requests.get(f'https://huggingface.co/datasets/{DS}/resolve/main/{n}', timeout=180)
        if q.status_code != 200: print('KEIN FOTO', k, n, q.status_code, flush=True); continue
        im = Image.open(io.BytesIO(q.content)).convert('RGB'); w, h = im.size
        if w / h > 0.804: nw = round(h * .8); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
        elif w / h < 0.796: nh = round(w / .8); im = im.crop((0, h - nh, w, h))           # unten bündig: das Gericht liegt in der unteren Hälfte
        im.resize((1024, 1280), Image.LANCZOS).save(p, 'JPEG', quality=95)
    if os.path.exists(p): aus[k] = f'{k}_s1'
KEYS = [k for k in KEYS if k in aus]; json.dump(aus, open(f'{D}/hero/_auswahl.json', 'w')); print('Fotos', KEYS, flush=True)
print(lauf(py, 'prep.py', *KEYS)[-1500:], flush=True); PRE = SERIE.upper()
for skript, art in (('renderP.py', 'zettel'), ('renderH.py', 'board')):
    L = [k for k in KEYS if ART[k] == art]
    if L: print(lauf(py, skript, *L)[-2500:], flush=True)
B = [f'{D}/out/{PRE}-{k}.jpg' for k in KEYS]; w, h = 720, 900; s = Image.new('RGB', (len(B) * w, h + 60), 'white'); d = ImageDraw.Draw(s); f = ImageFont.truetype(f'{R}/tools/fonts/Poppins-Bold.ttf', 34)
for i, p in enumerate(B): d.text((i * w + 10, 6), KEYS[i], font=f, fill=(0, 0, 0)); s.paste(Image.open(p).convert('RGB').resize((w, h), Image.LANCZOS), (i * w, 60))
s.save(f'{D}/out/_sicht_{SERIE}.jpg', quality=88)
BB = []
for name, L in json.loads(os.environ.get('BOGEN') or '[]'):        # Bögen für Kev: [["Nischen-Donnerstag", [["Kuchenherz 12:00", "KHSpritzkuchen"], …]]], 4 nebeneinander
    L = [x for x in L if x[1] in KEYS]; z = (len(L) + 3) // 4; w2, h2 = 660, 825; q = Image.new('RGB', (4 * w2, z * (h2 + 60)), 'white'); d = ImageDraw.Draw(q)
    for i, (txt, k) in enumerate(L):
        x, y = (i % 4) * w2, (i // 4) * (h2 + 60); d.text((x + 10, y + 6), txt, font=f, fill=(0, 0, 0)); q.paste(Image.open(f'{D}/out/{PRE}-{k}.jpg').convert('RGB').resize((w2, h2), Image.LANCZOS), (x, y + 60))
    q.save(f'{D}/out/{name}.jpg', quality=88); BB.append(f'{D}/out/{name}.jpg')
if not DRY:
    from huggingface_hub import HfApi, CommitOperationAdd
    HfApi(token=os.environ['HF_TOKEN']).create_commit(repo_id=DS, repo_type='dataset', operations=[CommitOperationAdd(path_in_repo=f'{ZIEL}/{os.path.basename(p)}', path_or_fileobj=p) for p in B + BB + [f'{D}/out/_sicht_{SERIE}.jpg']], commit_message=f'Boards {SERIE}'); print('HOCHGELADEN', ZIEL, len(B) + len(BB) + 1, flush=True)
