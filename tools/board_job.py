# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow", "numpy", "scipy", "opencv-python-headless", "playwright", "rembg[cpu]>=2.0.60"]
# ///
# Rezept-Boards komplett als HF-Job bauen (seit So 27.12.2026, weil die Fotos nur im HF-Datensatz liegen und nicht mehr in die Session kopiert werden dürfen).
# Weg: Repo (nur tools/) holen → Arbeitsordner /home/claude/ws wie in der Session → Fotos aus dem Datensatz nach raw/ → prep → render (OHNE_BOX) → Prüfungen → hochladen.
# env SERIE = g140 · env COMMIT = voller Hash (Skripte und Rezepte müssen dort unter tools/<serie>/ liegen, order_best.json vorher lokal mit ordnen.py bestimmen)
# env KEYS = "A,B" (leer: alle aus <serie>_data.ALLE) · env FOTOS = JSON {"Key": "ordner/datei.jpg"} (Standard <serie>/<Key>_s1.jpg)
# env TEIL = b (Kennung für _sicht_b_1.jpg und _bau_b.json, wenn mehrere Aufträge gleichzeitig laufen) · env ZIEL = boards140 (Standard boards<Nummer>) · env BOGEN = JSON [["Mittwoch-Teil1", [["Mi 06:00", "Key"], …]], …] (Bögen für Kev) · env ORDNEN=1: Kachel-Reihenfolge im Job suchen
# env SCHNITT = isnet-general-use (Standard: Gericht mit Teller über ein Freistell-Modell ausschneiden; die Tischplatte bleibt blass, kein Holz-Kasten links) · birefnet-general (genauer, langsam) · grabcut (alter Weg)
# Ergebnis: <ZIEL>/<SERIE>-<Key>-ohneBox.jpg, <ZIEL>/_sicht_<n>.jpg (je 6 groß zum Prüfen), <ZIEL>/<Bogen>.jpg, <ZIEL>/_bau.json (Prüfwerte, Abstände zu alten Boards, Reihenfolge)
import os, io, sys, json, subprocess, shutil, requests
R = '/home/claude/fitmitkev-bilder'; W = '/home/claude/ws'; DRY = bool(os.environ.get('DRY')); DS = 'kevrsztorm/fitmitkev-bilder'
SERIE = os.environ['SERIE']; NR = SERIE[1:]; COMMIT = os.environ.get('COMMIT', ''); ZIEL = os.environ.get('ZIEL') or f'boards{NR}'; D = f'{W}/{SERIE}'
def lauf(*a, **k):
    r = subprocess.run(a, capture_output=True, text=True, **k)
    if r.returncode: print('FEHLER', a[:4], r.stdout[-1500:], r.stderr[-2500:], flush=True); raise SystemExit(1)
    return r.stdout
if not DRY:
    os.makedirs(os.path.dirname(R), exist_ok=True)
    lauf('git', 'clone', '-q', '--depth', '1', '--filter=blob:none', '--sparse', '--no-checkout', 'https://github.com/phj4t84dpj-byte/fitmitkev-bilder.git', R)
    lauf('git', '-C', R, 'sparse-checkout', 'set', 'tools'); lauf('git', '-C', R, 'fetch', '-q', '--depth', '1', 'origin', COMMIT); lauf('git', '-C', R, 'checkout', '-q', COMMIT); print('Repo', COMMIT[:7], flush=True)
    lauf(sys.executable, '-m', 'playwright', 'install', '--with-deps', 'chromium'); print('Browser da', flush=True)
    print(lauf(sys.executable, f'{R}/tools/einrichten.py', W).strip()[-200:], flush=True)
    for d in ('assets', 'raw', 'hero', 'hero_cut', 'hero_cut_m', 'out'): os.makedirs(f'{D}/{d}', exist_ok=True)
    for f in ('vorher_nachher.jpg', 'ig_icon.png'): shutil.copy(f'{R}/tools/render/{f}', f'{D}/assets/{f}')
    # neue Zutaten-Kacheln, die nur im Datensatz liegen (tools/kachel_job.py), in die Kachel-Bibliothek holen
    try: neu_k = [x['path'] for x in requests.get(f'https://huggingface.co/api/datasets/{DS}/tree/main/kacheln', timeout=60).json() if isinstance(x, dict) and str(x.get('path', '')).endswith('.png')]
    except Exception as e: neu_k = []; print('Kacheln nicht gelesen', repr(e)[:200], flush=True)
    for x in neu_k:
        q = requests.get(f'https://huggingface.co/datasets/{DS}/resolve/main/{x}', timeout=60); q.raise_for_status(); open(f'{W}/tilex/tiles_orig/{os.path.basename(x)}', 'wb').write(q.content)
    print('Neue Kacheln', [os.path.basename(x)[:-4] for x in neu_k], flush=True)
from PIL import Image, ImageDraw, ImageFont
PFAD = [D] + [f'{R}/tools/{d}' for d in sorted(os.listdir(f'{R}/tools')) if d[:1] == 'g' and os.path.isdir(f'{R}/tools/{d}')]; sys.path[:0] = PFAD
os.chdir(D); G = __import__(f'{SERIE}_data'); ALLE = list(G.ALLE); KEYS = [k for k in (os.environ.get('KEYS') or '').split(',') if k] or ALLE
F = json.loads(os.environ.get('FOTOS') or '{}'); aus = {}
for k in KEYS:
    n = F.get(k, f'{os.environ.get("FOTO_DIR") or SERIE}/{k}_s1.jpg'); p = f'{D}/raw/{k}_s1.jpg'
    if not DRY:
        q = requests.get(f'https://huggingface.co/datasets/{DS}/resolve/main/{n}', timeout=180)
        if q.status_code != 200: print('KEIN FOTO', k, n, q.status_code, flush=True); continue
        im = Image.open(io.BytesIO(q.content)).convert('RGB'); w, h = im.size
        if abs(w / h - 0.8) > 0.004:                      # auf 4:5 zuschneiden (freie Modelle liefern 3:4 oder 7:9)
            if w / h > 0.8: nw = round(h * .8); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
            else: nh = round(w / .8); y = round((h - nh) * float(os.environ.get('OBEN_ANTEIL', '0.5'))); im = im.crop((0, y, w, y + nh))
        im.resize((1024, 1280), Image.LANCZOS).save(p, 'JPEG', quality=95)
    if os.path.exists(p): aus[k] = f'{k}_s1'
KEYS = [k for k in KEYS if k in aus]; json.dump(aus, open(f'{D}/hero/_auswahl.json', 'w')); print('Fotos', len(KEYS), flush=True)
env = dict(os.environ, OHNE_BOX='1', PYTHONPATH=':'.join(PFAD)); py = sys.executable
print(lauf(py, 'prep.py', *KEYS, env=env)[-3000:], flush=True)
if os.environ.get('ORDNEN'): print(lauf(py, 'ordnen.py', *KEYS, env=env)[-1500:], flush=True)
SCHNITT = os.environ.get('SCHNITT') or 'isnet-general-use'
if SCHNITT != 'grabcut' and not DRY:
    import cv2, numpy as np
    from rembg import new_session, remove
    ses = new_session(SCHNITT)
    for k in KEYS:
        im = Image.open(f'{D}/hero/{k}.jpg').convert('RGB'); m = np.asarray(remove(im, session=ses, only_mask=True).convert('L').resize(im.size)); h, w = m.shape
        fest = (m > 110).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(fest); gross = [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 0.004 * h * w]
        a = np.where(cv2.dilate(np.isin(lab, gross).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0, m, 0).astype(np.uint8); a = cv2.GaussianBlur(a, (0, 0), 1.6)
        if os.environ.get('WARM'):                          # Hintergrund wärmer färben (Tisch honigbraun wie bis 30.12.), Essen nur leicht; ohne neues Foto
            x = np.asarray(im, dtype=float); mm = cv2.GaussianBlur(m.astype(float) / 255, (0, 0), 3)[..., None]; t = x[int(h * .9):, :int(w * .3)][m[int(h * .9):, :int(w * .3)] < 40]
            z0 = np.array([float(v) for v in os.environ.get('WARM_TISCH', '196,138,90').split(',')]); gain = np.clip(z0 / np.maximum(np.median(t, 0), 1), .35, 1.05) if len(t) > 500 else np.array([.88, .72, .55])
            food = np.array([1.0, .955, .87]); im = Image.fromarray(np.clip(x * (mm * food + (1 - mm) * gain), 0, 255).astype(np.uint8)); im.save(f'{D}/hero/{k}.jpg', quality=95); print('WARM', k, gain.round(2), flush=True)
        im.putalpha(Image.fromarray(a)); im.save(f'{D}/hero_cut/{k}.png'); print('Schnitt', k, SCHNITT, f'{(a > 128).mean() * 100:.0f} % der Fläche', flush=True)
print(lauf(py, 'render.py', *KEYS, env=env)[-6000:], flush=True)
pg = lauf(py, 'pruef_gross.py', *KEYS, env=env); print(pg, flush=True)
SER = G.SERIE; B = {k: f'{D}/out/{SER}-{k}-ohneBox.jpg' for k in KEYS}
# Abstand zu allen alten Boards (Fingerabdrücke in tools/board_hashes.json, gleiche Rechnung wie bild_pruefen.py)
import numpy as np
from scipy.fft import dctn
def ph(p, n=16, s=64):
    im = Image.open(p); im.draft('L', (s * 4, s * 4)); im = im.convert('L').resize((s, s), Image.LANCZOS); d = dctn(np.asarray(im, dtype=float), norm='ortho')[:n, :n].flatten()[1:]; return d > np.median(d)
H = json.load(open(f'{R}/tools/board_hashes.json')); HN = list(H); HB = np.array([[c == '1' for c in bin(int(H[x], 16))[2:].zfill(255)] for x in HN]); neu = {}; naehe = {}
for k, p in B.items():
    h = ph(p); neu[os.path.basename(p)] = f"{int(''.join('1' if b else '0' for b in h), 2):x}"; d = (HB != h).sum(axis=1); o = np.argsort(d)[:3]; naehe[k] = [[int(d[i]), HN[i]] for i in o]
    print(('NEU ' if d[o[0]] > 40 else 'ZU NAH ') + k, naehe[k], flush=True)
def bogen(L, ziel, sp, w, h, k=60, fs=34):
    z = (len(L) + sp - 1) // sp; s = Image.new('RGB', (sp * w, z * (h + k)), 'white'); d = ImageDraw.Draw(s); f = ImageFont.truetype(f'{R}/tools/fonts/Poppins-Bold.ttf', fs)
    for i, (t, key) in enumerate(L):
        x, y = (i % sp) * w, (i // sp) * (h + k); d.text((x + 10, y + 6), t, font=f, fill=(0, 0, 0)); s.paste(Image.open(B[key]).convert('RGB').resize((w, h), Image.LANCZOS), (x, y + k))
    s.save(ziel, quality=88)
S = []
TEIL = ('_' + os.environ['TEIL']) if os.environ.get('TEIL') else ''      # Kennung, damit zwei Aufträge in denselben Ordner schreiben können
for i in range(0, len(KEYS), 6): z = f'{D}/out/_sicht{TEIL}_{i // 6 + 1}.jpg'; bogen([(k, k) for k in KEYS[i:i + 6]], z, 3, 660, 825); S.append(z)
for name, L in json.loads(os.environ.get('BOGEN') or '[]'): z = f'{D}/out/{name}.jpg'; bogen([x for x in L if x[1] in B], z, 4, 540, 675, fs=36); S.append(z)
json.dump(dict(serie=SERIE, commit=COMMIT, keys=KEYS, pruef_gross=pg.splitlines(), naehe=naehe, hashes=neu, meta=json.load(open(f'{D}/hero/_meta.json')), order=(json.load(open(f'{D}/order_best.json')) if os.path.exists(f'{D}/order_best.json') else {})), open(f'{D}/out/_bau{TEIL}.json', 'w'), ensure_ascii=False, indent=1)
if not DRY:
    from huggingface_hub import HfApi, CommitOperationAdd
    api = HfApi(token=os.environ['HF_TOKEN']); L = list(B.values()) + S + [f'{D}/out/_bau{TEIL}.json']
    api.create_commit(repo_id=DS, repo_type='dataset', operations=[CommitOperationAdd(path_in_repo=f'{ZIEL}/{os.path.basename(p)}', path_or_fileobj=p) for p in L], commit_message=f'Boards {SERIE}')
    print('HOCHGELADEN', ZIEL, len(L), 'Dateien', flush=True)
