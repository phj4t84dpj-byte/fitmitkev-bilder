# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "pillow", "numpy", "num2words", "opencv-python-headless",
#                 "torch==2.5.1", "torchaudio==2.5.1"]
# [[tool.uv.index]]
# name = "pytorch-cpu"
# url = "https://download.pytorch.org/whl/cpu"
# explicit = true
# [tool.uv.sources]
# torch = { index = "pytorch-cpu" }
# torchaudio = { index = "pytorch-cpu" }
# ///
# Airfryer-Reels auf Kevs EIGENE Stimme schneiden (Do 31.12.2026).
#   Seine Aufnahmen (Sprachmemos, .m4a) liegen nur im PRIVATEN Datensatz (er lädt sie selbst hoch); reine Tondateien kommen nie in den öffentlichen Datensatz.
#   Welche Abschnitte je Rezept bleiben (Versprecher raus, lange Pausen kürzer) und die Klang-Kette stehen in tools/airfryer/kev_schnitte.json (nur Zeiten, lokal ermittelt).
#   Die Aufnahme wird hier geschnitten und bearbeitet, dann läuft fassungen.py mit "stimme_fertig" (kein PUTZEN) und richtet die Wörter an der echten Stimme aus.
# env RAW = Basis der Repo-Dateien (mit Commit) · PLAENE = "tools/testreels/plan_airfryer001g.json,…" · NRN = "1,2" · ZIEL = Ordner im öffentlichen Datensatz · WARM = 1
import json, os, sys, re, runpy, subprocess, wave
import requests, numpy as np, imageio_ffmpeg
from huggingface_hub import HfApi, hf_hub_download
PRIVAT = os.environ.get("PRIVAT", "kevrsztorm/fitmitkev-karussells"); FF = imageio_ffmpeg.get_ffmpeg_exe(); SR = 48000
RAW = os.environ["RAW"]; nrn = [int(x) for x in os.environ["NRN"].split(",")]; tok = os.environ["HF_TOKEN"]
def lade(u, p): r = requests.get(u, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
lade(RAW + "/tools/airfryer/kev_schnitte.json", "schnitte.json"); S = json.load(open("schnitte.json"))
def dauer(p):
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", subprocess.run([FF, "-i", p], capture_output=True, text=True).stderr)
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3)) if m else 0.0
QUELLE = {}
for f in HfApi(token=tok).list_repo_files(PRIVAT, repo_type="dataset"):
    if not f.lower().endswith((".m4a", ".mp3", ".wav", ".aac")): continue
    p = hf_hub_download(PRIVAT, f, repo_type="dataset", token=tok); d = dauer(p)
    for k, soll in S["dateien"].items():
        if abs(d - soll) < 0.6: QUELLE[k] = p
    print(f"Aufnahme im privaten Ordner: {os.path.basename(f)} · {d:.1f} s", flush=True)
TON = {}
def klang(k):
    if k not in QUELLE: print("FEHLER: Aufnahme", k, "fehlt im privaten Ordner (erwartet", S["dateien"][k], "s)"); raise SystemExit(1)
    if k not in TON:
        r = subprocess.run([FF, "-loglevel", "error", "-i", QUELLE[k], "-af", "pan=mono|c0=0.5*c0+0.5*c1," + S.get("klang_" + k, S["klang"]), "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
        TON[k] = np.frombuffer(r.stdout, dtype=np.float32)
    return TON[k]
def stimme(n):
    z = S["rezepte"].get(str(n))
    if not z: print("FEHLER: keine Schnittkarte für Rezept", n); raise SystemExit(1)
    x = klang(z["datei"]); f = int(0.008 * SR); y = np.zeros(0, dtype=np.float32)
    for a, b, _ in z["karte"]:
        s = x[int(a * SR):int(b * SR)].copy(); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f); y = np.concatenate([y, s])
    e = int(0.06 * SR); y[-e:] *= np.linspace(1, 0, e); p = os.path.abspath(f"K{n:03d}.wav")
    w = wave.open(p, "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    print(f"Stimme {n}: {len(y) / SR:.2f} s (Soll {z['laenge']:.2f}), {len(z['karte'])} Abschnitte", flush=True); return p
lade(RAW + "/tools/testreels/fassungen.py", "fassungen.py"); J = []
for k, pl in enumerate(os.environ["PLAENE"].split(",")):
    lade(RAW + "/" + pl.strip(), f"p{k}.json")
    for j in json.load(open(f"p{k}.json")):
        n = int(re.search(r"(\d+)", j["name"]).group(1))
        if n not in nrn: continue
        j = dict(j, voice=stimme(n), stimme_fertig=True, stimme_pegel=float(j.get("stimme_pegel", 1.1)), ziel=os.environ.get("ZIEL", j["ziel"])); j.pop("tempo", None); J.append(j)
print("Jobs:", [j["name"] for j in J], flush=True)
os.environ.update(JOBS=json.dumps(J), AUSGLEICH="0", NACH="1.2"); os.environ.pop("PLAN", None); sys.argv = ["fassungen.py"]; runpy.run_path("fassungen.py", run_name="__main__")
