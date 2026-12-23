# /// script
# dependencies = ["requests", "numpy", "imageio-ffmpeg", "opencv-python-headless"]
# ///
# Misst je Szene, wie schnell sich etwas bewegt (23.12.2026). Hintergrund: Gedehnte Szenen bekommen in fassungen.py errechnete Zwischenbilder.
# Bei schnellen Bewegungen (Schüssel schütteln, Schneebesen) reißen die Bilder dabei auf und sehen nach KI aus. Ruhige Szenen (Gießen, Ofen) vertragen es.
# env PLAENE = "tools/testreels/plan_zusatz.json,…" · env RAW = Basis der Repo-Dateien · env NAMEN (optional)
# Ausgabe je Szene: fluss = Weg der schnellsten 3 % der Bildpunkte je Bild (bei 180 Punkten Breite), rest = Abweichung nach der Vorhersage (Zittern, Spritzen, Drahtbesen)
import os, json, subprocess, requests, numpy as np, cv2, imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); RAW = os.environ["RAW"]; nur = [x for x in os.environ.get("NAMEN", "").split(",") if x]
def hol(u, p):
    r = requests.get(u, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
def bewegung(datei, a, b, box=None):
    c = "" if not box else f",crop=iw*{box[2] - box[0]}:ih*{box[3] - box[1]}:iw*{box[0]}:ih*{box[1]}"
    x = subprocess.run([FF, "-loglevel", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", datei, "-vf", f"setpts=PTS-STARTPTS{c},scale=180:320,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    F = np.frombuffer(x, np.uint8).reshape(-1, 320, 180); M, R = [], []; gx, gy = np.meshgrid(np.arange(180, dtype=np.float32), np.arange(320, dtype=np.float32))
    for u, v in zip(F, F[1:]):
        f = cv2.calcOpticalFlowFarneback(v, u, None, 0.5, 4, 21, 3, 5, 1.2, 0); M.append(np.percentile(np.hypot(f[..., 0], f[..., 1]), 97))
        w = cv2.remap(u, gx + f[..., 0], gy + f[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); R.append(np.percentile(np.abs(w.astype(np.int16) - v.astype(np.int16)), 97))
    q = lambda z: float(np.percentile(z, 85)) if z else 0.0
    return q(M), q(R)
if __name__ == "__main__":
    for pl in os.environ["PLAENE"].split(","):
        hol(f"{RAW}/{pl}", "plan.json")
        for j in json.load(open("plan.json", encoding="utf-8")):
            if nur and j["name"] not in nur: continue
            R = j["roh"] if isinstance(j["roh"], list) else [j["roh"]]; LG = float(j.get("roh_laenge", 15.0))
            for i, u in enumerate(R): hol(u, f"r{i}.mp4")
            for fa, x in j["fassungen"].items():
                print("==", j["name"], fa)
                for n, p in enumerate(x["teile"]):
                    a, b = p["q"]; k = int(a // LG) if len(R) > 1 else 0; m, r = bewegung(f"r{k}.mp4", a - k * LG, b - k * LG, p.get("crop"))
                    print(f"   Teil {n}: {a:5.2f}–{b:5.2f}  fluss {m:5.2f}  rest {r:5.1f}", flush=True)
