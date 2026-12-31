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
# Airfryer-Reels auf Kevs EIGENE Stimme schneiden (Do 31.12.2026). Seine Aufnahme ist schon geschnitten und bearbeitet (lokal: Versprecher raus, Lautstärke, Klang)
#   und liegt nur im PRIVATEN Datensatz, in Textstücken: <STIMMEN>/K001.ogg.b64.00, .01, … (hintereinander = base64 der Datei). Reine Tondateien kommen nie in den öffentlichen Datensatz.
# env RAW = Basis der Repo-Dateien (mit Commit) · PLAENE = "tools/testreels/plan_airfryer001g.json,…" · NRN = "1,2" · ZIEL = Ordner im öffentlichen Datensatz · WARM = 1
import json, os, sys, re, base64, runpy
import requests
from huggingface_hub import HfApi, hf_hub_download
PRIVAT = os.environ.get("PRIVAT", "kevrsztorm/fitmitkev-karussells"); STIMMEN = os.environ.get("STIMMEN_ORDNER", "airfryer/stimme")
RAW = os.environ["RAW"]; nrn = [int(x) for x in os.environ["NRN"].split(",")]; tok = os.environ["HF_TOKEN"]
def lade(u, p): r = requests.get(u, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
dateien = HfApi(token=tok).list_repo_files(PRIVAT, repo_type="dataset")
def stimme(n):
    teile = sorted(f for f in dateien if f.startswith(f"{STIMMEN}/K{n:03d}.ogg.b64."))
    if not teile: print("FEHLER: keine Stimme für Rezept", n); raise SystemExit(1)
    b = "".join(open(hf_hub_download(PRIVAT, f, repo_type="dataset", token=tok)).read().strip() for f in teile)
    p = os.path.abspath(f"K{n:03d}.ogg"); open(p, "wb").write(base64.b64decode(b)); print(f"Stimme {n}: {len(teile)} Teile, {os.path.getsize(p)} Bytes", flush=True); return p
lade(RAW + "/tools/testreels/fassungen.py", "fassungen.py"); J = []
for k, pl in enumerate(os.environ["PLAENE"].split(",")):
    lade(RAW + "/" + pl.strip(), f"p{k}.json")
    for j in json.load(open(f"p{k}.json")):
        n = int(re.search(r"(\d+)", j["name"]).group(1))
        if n not in nrn: continue
        j = dict(j, voice=stimme(n), stimme_fertig=True, stimme_pegel=float(j.get("stimme_pegel", 1.1)), ziel=os.environ.get("ZIEL", j["ziel"])); j.pop("tempo", None); J.append(j)
print("Jobs:", [j["name"] for j in J], flush=True)
os.environ.update(JOBS=json.dumps(J), AUSGLEICH="0", NACH="1.2"); os.environ.pop("PLAN", None); sys.argv = ["fassungen.py"]; runpy.run_path("fassungen.py", run_name="__main__")
