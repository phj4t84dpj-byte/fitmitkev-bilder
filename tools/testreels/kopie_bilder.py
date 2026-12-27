# /// script
# dependencies = ["requests", "pillow", "numpy"]
# ///
# Prüft für Bilder, ob Metricool beim Einplanen wirklich die aktuelle Fassung kopiert hat (wie kopie_pruefen.py, nur für viele Bilder und mit kurzer Eingabe).
# env NR = "ordner,seite,dateinummer,name;…"  (Metricool-Datei <seite>-file-<dateinummer>.jpeg im Ordner env MONAT, Quelle boards<ordner>/<name>.jpg auf Hugging Face; ordner "gh" = GitHub-Repo, name dann mit Pfad)
import os, io, hashlib, time, requests, numpy as np
from PIL import Image
M = "https://static.metricool.com/planner/" + os.environ.get("MONAT", "202612") + "/"; H = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"; G = "https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/"
def hole(u):
    for v in range(5):
        r = requests.get(u, timeout=120)
        if r.ok: return r.content
        time.sleep(4 * (v + 1))
    return b""
def klein(b): return np.asarray(Image.open(io.BytesIO(b)).convert("RGB").resize((108, 135)), np.int16)
gut = 0; E = [e.split(",") for e in os.environ["NR"].split(";") if e.strip()]
for o, s, n, name in E:
    a = hole(f"{M}{s}-file-{n}.jpeg") or hole(f"{M}{s}-file-{n}.jpg"); b = hole((G + name if o == "gh" else f"{H}boards{o}/{name}") + ".jpg")
    if not a or not b: print("NICHT GELADEN", name, len(a), len(b), flush=True); continue
    if hashlib.sha256(a).digest() == hashlib.sha256(b).digest(): gut += 1; continue
    d = float(np.abs(klein(a) - klein(b)).mean()); ok = d < 1.5; gut += ok; print("GLEICHES BILD" if ok else "ANDERS", name, len(a), len(b), f"Abweichung {d:.2f}", flush=True)
print(gut, "von", len(E), "in Ordnung")
