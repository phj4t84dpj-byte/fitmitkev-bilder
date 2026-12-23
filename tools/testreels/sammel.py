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
# Sammel-Reel (23.12.2026, 0 Credits): kurze Sätze aus vorhandenen Stimm-Aufnahmen werden zu einer neuen Tonspur aneinandergesetzt,
# dazu Szenen aus mehreren Rohvideos und je Gericht eine Texttafel mit Name und Kalorien. Schneiden und Untertitel macht danach fassungen.py.
# env RAW = Basis der Repo-Dateien (mit Commit), PLAN = tools/testreels/plan_sammel.json, NAMEN = "ResteFest,…" (ohne = alle)
# env STIMMEN = JSON {"Gericht": {"text": "ganzer Sprechertext der Aufnahme", "links": [Aufnahme a, b, c], "fertig": Link zu einem fertigen Reel mit der richtigen Aufnahme (optional)}}
#   Bei mehreren Aufnahmen wird die genommen, die im fertigen Reel zu hören ist (Vergleich der Lautstärke-Verläufe). Die Links bleiben privat, die reine Stimme wird nicht hochgeladen.
import os, sys, json, subprocess, time, wave, requests, numpy as np
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); RAW = os.environ["RAW"]; SR = 44100
def lade(u, p):
    for _ in range(4):
        r = requests.get(u, timeout=300)
        if r.ok: open(p, "wb").write(r.content); return
        time.sleep(5)
    r.raise_for_status()
for mod in ("tools/video/reel_untertitel.py", "tools/video/text_hook.py", "tools/testreels/fassungen.py"): lade(f"{RAW}/{mod}", os.path.basename(mod))
lade(f"{RAW}/tools/fonts/Poppins-Bold.ttf", "font.ttf"); sys.path.insert(0, os.getcwd())
from reel_untertitel import ausrichten, norm
def wav(ein, aus): subprocess.run([FF, "-y", "-loglevel", "error", "-i", ein, "-vn", "-ac", "1", "-ar", str(SR), "-c:a", "pcm_s16le", aus], check=True)
def lies(p):
    w = wave.open(p); return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
def huelle(x):
    k = SR // 100; n = len(x) // k; return np.log(np.sqrt((x[:n * k].reshape(n, k) ** 2).mean(1)) + 1e-3)
def passt(auf, fertig):
    """Beste Übereinstimmung der Lautstärke-Verläufe von Aufnahme und fertigem Reel (Verschiebung bis 1,5 s)."""
    a = huelle(auf); laut = np.where(a > a.max() - 3.0)[0]; a = a[laut[0]:laut[-1]]; f = huelle(fertig); best = -1.0
    for v in range(0, 150):
        g = f[v:v + len(a)]
        if len(g) < len(a) * 0.9: break
        best = max(best, float(np.corrcoef(a[:len(g)], g)[0, 1]))
    return best
ST = json.loads(os.environ["STIMMEN"]); lade(f"{RAW}/{os.environ['PLAN']}", "plan_sammel.json"); nur = [x for x in os.environ.get("NAMEN", "").split(",") if x]
for j in json.load(open("plan_sammel.json")):
    if nur and j["name"] not in nur: continue
    teile, worte = [], {}
    for g in dict.fromkeys(k["gericht"] for k in j["schnipsel"]):
        s = ST[g]; proben = []
        for i, u in enumerate(s["links"]): lade(u, f"a{i}.mp3"); wav(f"a{i}.mp3", f"a{i}.wav"); proben.append(lies(f"a{i}.wav"))
        i = 0
        if s.get("fertig") and len(proben) > 1:
            lade(s["fertig"], "f.mp4"); wav("f.mp4", "f.wav"); r = [passt(p, lies("f.wav")) for p in proben]; i = int(np.argmax(r)); print(f"{g}: Aufnahme {'abc'[i]} passt zum fertigen Reel", [round(x, 3) for x in r], flush=True)
        worte[g] = (proben[i], ausrichten(s["text"], f"a{i}.wav"))
    for k in j["schnipsel"]:
        x, w = worte[k["gericht"]]; a, b = w[k["von"]]["s"], w[k["bis"]]["e"]
        a0 = 0.0 if k["von"] == 0 else (w[k["von"] - 1]["e"] + a) / 2; b0 = len(x) / SR if k["bis"] + 1 >= len(w) else (b + w[k["bis"] + 1]["s"]) / 2
        a, b = max(a0, a - 0.06), min(b0, b + 0.16); y = x[int(a * SR):int(b * SR)].copy(); n1, n2 = int(0.008 * SR), int(0.03 * SR); y[:n1] *= np.linspace(0, 1, n1); y[-n2:] *= np.linspace(1, 0, n2)
        h = np.sqrt((y[:len(y) // 441 * 441].reshape(-1, 441) ** 2).mean(1)); laut = float(np.sqrt((h[h > h.max() * 0.1] ** 2).mean())); y *= 0.10 / max(laut, 1e-4)       # alle Sätze gleich laut
        print(f"  {k['gericht']} {a:.2f}–{b:.2f} s ({b - a:.2f} s) „{k['anzeige']}“, Pause {k['pause']}", flush=True); teile += [y, np.zeros(int(k["pause"] * SR), np.float32)]
    z = np.clip(np.concatenate(teile), -0.98, 0.98); o = wave.open("sammel.wav", "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((z * 32767).astype(np.int16).tobytes()); o.close()
    if j.get("tempo"): os.replace("sammel.wav", "s0.wav"); subprocess.run([FF, "-y", "-loglevel", "error", "-i", "s0.wav", "-af", f"atempo={float(j['tempo']):.4f}", "-ar", str(SR), "-c:a", "pcm_s16le", "sammel.wav"], check=True)
    print(f"===== {j['name']}: Tonspur {len(z) / SR / float(j.get('tempo', 1)):.2f} s", flush=True)
    job = {k: v for k, v in j.items() if k not in ("schnipsel", "tempo")}; job["voice"] = os.path.abspath("sammel.wav"); env = {k: v for k, v in os.environ.items() if k not in ("PLAN", "STIMMEN", "NAMEN")}; env["JOBS"] = json.dumps([job], ensure_ascii=False)
    r = subprocess.run([sys.executable, "fassungen.py"], env=env)
    if r.returncode: raise SystemExit(r.returncode)
