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
# Vorschau der Airfryer-Reels OHNE Stimme (Di 29.12.2026): Bild, Titel und Untertitel im geschätzten Sprechtempo, dazu nur Musik.
#   Damit die Videos angesehen werden können, bevor die Aufnahme da ist. Nur zum Prüfen, wird nie veröffentlicht. Der fertige Schnitt folgt später der echten Stimme (fassungen.py mit STIMMEN).
# env RAW = Basis der Repo-Dateien (mit Commit) · NRN = "2,3,4" · ZIEL = Ordner im Datensatz.   Lokal: python3 -B vorschau_ohne_stimme.py pruefen
import json, os, sys, re, subprocess, runpy
from num2words import num2words
def worte(text):
    """Wortzeiten schätzen; Zahlen so lang wie ausgesprochen."""
    t, out = 0.35, []
    for w in text.split():
        k = re.sub(r"\d+", lambda m: num2words(int(m.group()), lang="de"), w); n = len(re.sub(r"\W", "", k)); d = 0.09 + 0.043 * n
        out.append({"w": w, "s": round(t, 3), "e": round(t + d, 3)}); t += d + (0.24 if w[-1] in ".:" else 0.12 if w[-1] == "," else 0.02)
    return out
if __name__ == "__main__":
    if sys.argv[1:] == ["pruefen"]:
        for j in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../testreels/plan_airfryer_2_20.json"))):
            w = worte(j["text"]); t = 0; ende = w[-1]["e"]; m = []
            for k, p in enumerate(j["fassungen"]["D"]["teile"]):
                e = t + p["d"] if "d" in p else ende + 1.2 if p["bis"] == "ende" else w[p["bis"]]["s"] - 0.10; D = e - t; L = p["q"][1] - p["q"][0]
                if D < 0.5 or D / L > 1.3: m.append(f"{k}: {D:.2f} aus {L:.2f}")
                t = e
            print(j["name"], f"{t:.1f} s", " · ".join(m))
        raise SystemExit
    import requests, imageio_ffmpeg
    RAW = os.environ["RAW"]; nrn = [int(x) for x in os.environ["NRN"].split(",")]
    def lade(u, p): r = requests.get(u, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
    lade("https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/fmkreels/Mutzen_musik.mp4", "musik0.mp4"); lade(RAW + "/tools/testreels/fassungen.py", "fassungen.py"); lade(RAW + "/tools/testreels/plan_airfryer_2_20.json", "p.json")
    J = []
    for j in json.load(open("p.json")):
        n = int(j["name"][-3:])
        if n not in nrn: continue
        w = worte(j["text"]); L = w[-1]["e"] + 1.2; ton = f"musik_{n}.wav"
        subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", "musik0.mp4", "-vn", "-t", f"{L:.2f}", "-af", f"volume=0.3,afade=t=in:d=0.4,afade=t=out:st={L - 0.8:.2f}:d=0.8", "-ar", "44100", "-ac", "2", ton], check=True)
        J.append(dict(j, voice=None, ton_aus=ton, worte=w, ziel=os.environ["ZIEL"]))
    os.environ.update(JOBS=json.dumps(J), AUSGLEICH="0", NACH="1.2"); os.environ.pop("PLAN", None); sys.argv = ["fassungen.py"]; runpy.run_path("fassungen.py", run_name="__main__")
