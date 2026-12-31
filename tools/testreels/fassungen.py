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
# Probe-Reels (Kev 21.12.2026: „5x4 ist super“): aus EINEM Rohvideo vier Fassungen A–D schneiden, ohne neue Credits.
#   A fertiges Gericht zuerst, Stimme + Untertitel · B Ofen/Hitze zuerst, Stimme + Untertitel
#   C Nahaufnahme/Gießen zuerst, nur Originalgeräusche (ASMR, ohne Text) · D Zubereitung zuerst, Text-Hook + Stimme + Untertitel
#   (Bedeutung am 22.12.; welche Fassung was testet, steht je Tag in plan<Datum>.py unter ART/TON. Mit "asmr" geht seit 23.12. auch "hook".)
# Die Schnitte folgen der Stimme: jedes Teilstück endet kurz vor dem Wort, bei dem die nächste Szene anfangen soll.
# env JOBS = JSON [{
#   "name": "Zimtschnecken", "roh": url, "voice": url, "text": "Sprechertext", "ziel": "testreels2212",
#   "fassungen": {"A": {"teile": [{"q":[0.05,3.4], "bis":7}, …, {"q":[12.1,15], "bis":"ende"}]},
#                 "C": {"asmr": true, "teile": [{"q":[12.1,15.0]}, …]},
#                 "D": {"hook": "Zeile 1|Zeile 2", "teile": […]}}}]
#   roh  = Link oder Liste von Links (ab 24.12.2026: zwei Rohvideos je Gericht; Zeiten im zweiten Video + 15,0)
#   q    = Ausschnitt im Rohvideo in Sekunden
#   bis  = Nummer des Worts (ab 0), bei dem die nächste Szene beginnt; "ende" = Stimme zu Ende + NACH Sekunden; oder "d": feste Dauer
#   crop = [x0,y0,x1,y1] in Anteilen (gleiches Seitenverhältnis), schneidet Finger oder Schrift am Rand weg
#   halt = "anfang" (Standard: vom Anfang des Ausschnitts an), "ende" (die letzten Sekunden) oder "ganz" (alles zeigen, notfalls schneller, höchstens 1,6-fach)
#   Ist der Ausschnitt zu kurz, wird er gedehnt (Zwischenbilder); über 1,4-fach gibt es eine Warnung.
# Kürzer: env PLAN = "tools/testreels/plan_2212.json" (liegt im Repo, voice leer) und STIMMEN = {"Zimtschnecken": "https://…mp3"} statt JOBS.
# env RAW = Basis der Repo-Dateien (mit Commit), MUSIK = Musik-Datei, VOR = Schnitt so viele s vor dem Wort (0.10), NACH = Nachlauf (1.5)
# env NUR_PLAN = 1: nur messen und die Zeiten je Szene ausgeben, nichts rendern (schnelle Probe).  env NUR = z. B. "A,D" (nur diese Fassungen), DRY = 1 (nichts hochladen, "roh"/"voice" dürfen lokale Dateien sein, "worte" ersetzt die Ausrichtung)
# Nachträglich eine weitere Fassung (seit 22.12.2026 abends): statt "voice" im Job "ton_aus": Link zu einer fertigen Stimm-Fassung desselben Rezepts. Ton (Stimme + Musik) wird unverändert übernommen,
#   die Wortzeiten werden daran gemessen; "bogen_name": anderer Name für die beiden Bögen, damit die ersten nicht überschrieben werden.
# Seit 23.12.2026 (ältere fertige Reels neu schneiden, 0 Credits): "ton_teile": [[von, bis], …] nimmt nur diese Abschnitte aus "ton_aus" (z. B. ohne „Rezept im ersten Kommentar“), "ton_tempo": 1.06 macht ihn etwas schneller;
#   der Schluss wird weich ausgeblendet. In den Teilen: "bis": "schluss" = bis der Ton zu Ende ist, "zeit": 9.5 = bis zu dieser Sekunde. Rohvideos ohne Ton gehen jetzt auch in einer Liste ("roh_laenge" gilt für alle).
#   "tafeln": [{"text": "Kloß-Waffeln|140 kcal", "gelb": "140", "von": Wort, "bis": Wort}] = Texttafeln nach dem Hook (Sammel-Reels), "von"/"bis" sind Wort-Nummern, ohne "bis" bis zum Ende.
# Seit 23.12.2026, 16 Uhr (Kev: „sieht sowas von ai slop fake aus“): Schnelle Szenen (Rühren, Wälzen, Streuen, Gabeln) werden nie mehr mit errechneten Zwischenbildern gedehnt, dabei reißen Löffel und Essen auf.
#   Jede Szene wird vorher gemessen (bewegung). Fehlt einer schnellen Szene Material, bekommt die Nachbarszene bis zu 0,45 s ab; was dann noch fehlt, wird ohne Zwischenbilder gedehnt (Hinweis im Log → längeren Ausschnitt wählen).
#   Im Teil geht auch "flink": true/false, um die Messung zu überstimmen. AUSGLEICH=0 (env) schaltet das Verschieben ab.
#   Texttafeln (Sammel-Reels) wandern mit dem verschobenen Schnitt mit.
# Seit So 27.12.2026 (Airfryer-Reihe): Fassung mit "reihe": {"titel": {"zeilen": [["100","Sattmacher"],…]}, "schild": {"text": "Rezept 1 von 100", "bis": Wort}, "liste": {"kopf": …, "bis": Wort, "zeilen": [["2 EL Pesto", Wort], …]}, "untertitel_ab": Wort}
#   (Einblendungen aus tools/video/reihe_text.py; der Titel ersetzt die Untertitel bis zum Wort "untertitel_ab"). Im Job: "gesprochen" = Text in Worten zum Ausrichten („Hundert … eins“), "text" = Anzeige mit Ziffern (gleich viele Wörter);
#   "tempo": 1.08 = Stimme etwas schneller (ohne Tonhöhe zu ändern).
# Seit Do 31.12.2026: env WARM = 1 tönt jedes Bild etwas wärmer (colorbalance), 0 = aus.
# Seit Do 31.12.2026, 16:30 (Kev spricht die Airfryer-Reihe selbst): im Job "stimme_fertig": true = die Stimme ist schon fertig bearbeitet (kein PUTZEN), "stimme_pegel": 1.0 = Lautstärke der Stimme im Mix (sonst 1.6).
# Ergebnis: <ziel>/<Name>_<A–D>.mp4, <ziel>/<Name>_bogen.jpg (für Kev), <ziel>/<Name>_pruef.jpg (alle 0,5 s, für mich)
import os, re, json, subprocess, requests, sys, time
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); DRY = bool(os.environ.get("DRY"))
RAW = os.environ.get("RAW", "https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main")
MUSIK = os.environ.get("MUSIK", "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/fmkreels/Mutzen_musik.mp4")
WARM = float(os.environ.get("WARM", "0") or 0)   # Bild wärmer tönen (Kev 31.12.2026: Küchenlicht wärmer); 1 = normal, 0 = aus
VOR = float(os.environ.get("VOR", "0.10")); NACH = float(os.environ.get("NACH", "1.5")); PEGEL = float(os.environ.get("MUSIK_PEGEL", "0.10"))
def lade(u, p):
    if os.path.exists(u): open(p, "wb").write(open(u, "rb").read()); return
    for _ in range(4):
        r = requests.get(u, timeout=300)
        if r.ok: open(p, "wb").write(r.content); return
        time.sleep(5)
    r.raise_for_status()
for mod in ("tools/video/reel_untertitel.py", "tools/video/text_hook.py", "tools/video/reihe_text.py"):
    if not os.path.exists(os.path.basename(mod)): lade(f"{RAW}/{mod}", os.path.basename(mod))
if not os.path.exists("font.ttf"): lade(f"{RAW}/tools/fonts/Poppins-Bold.ttf", "font.ttf")
sys.path.insert(0, os.getcwd())
from reel_untertitel import ausrichten, untertitel, ki_markieren, norm
from text_hook import hook, tafeln
from reihe_text import reihe
AF = "aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo"
PUTZEN = "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,highpass=f=100:poles=2,adeclick,acompressor=threshold=-18dB:ratio=3:attack=2:release=60,afade=t=in:st=0:d=0.08"
def ff(*a):
    r = subprocess.run([FF, "-y", "-loglevel", "error", *a], capture_output=True, text=True)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
def info(p):
    e = subprocess.run([FF, "-i", p], capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e).groups()
    v = re.search(r"Video:.*?, (\d{2,5})x(\d{2,5})[ ,\[]", e); f = re.search(r"([\d.]+) fps", e)
    return int(h) * 3600 + int(m) * 60 + float(s), (int(v.group(1)), int(v.group(2))) if v else None, float(f.group(1)) if f else None, "Audio:" in e
def laut(p, a, b):
    r = subprocess.run([FF, "-ss", f"{a:.2f}", "-t", f"{b - a:.2f}", "-i", p, "-vn", "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.search(r"mean_volume: (-?[\d.]+)", r); return float(m.group(1)) if m else -99.0
TON_LAENGE = 0.0
SCHNITTE = []      # (geplante, verschobene) Schnittzeiten der letzten Fassung
def am_schnitt(t):
    """Texttafel genau am Schnitt wechseln, auch wenn er verschoben wurde (sonst steht der alte Gerichtsname noch über dem neuen Bild)."""
    g0, g = min(SCHNITTE, key=lambda x: abs(x[0] - t), default=(9e9, 0.0)); return g if abs(g0 - t) < 0.3 else t
def ton_schneiden(ein, teile, tempo, aus):
    """Aus einem fertigen Ton (Stimme + Musik) nur bestimmte Abschnitte nehmen, mit kurzen Übergängen, dazu Tempo und weicher Schluss."""
    f = [f"[0:a]{AF},atrim=start={a:.3f}:end={b:.3f},asetpts=N/SR/TB[t{i}]" for i, (a, b) in enumerate(teile)]; akt = "[t0]"
    for i in range(1, len(teile)): f.append(f"{akt}[t{i}]acrossfade=d=0.06:c1=tri:c2=tri[x{i}]"); akt = f"[x{i}]"
    L = (sum(b - a for a, b in teile) - 0.06 * (len(teile) - 1)) / tempo
    f.append(f"{akt}atempo={tempo:.4f},afade=t=out:st={L - 0.9:.3f}:d=0.9[a]"); ff("-i", ein, "-filter_complex", ";".join(f), "-map", "[a]", "-ar", "44100", "-ac", "2", aus); return L
def bewegung(datei, a, b, box=None):
    """Wie schnell bewegt sich etwas? → (Weg der schnellsten 3 % der Bildpunkte je Bild bei 180 Punkten Breite, Rest nach der Vorhersage, Szenenwechsel). Ruhig: Gießen, Ofen. Schnell: Rühren, Wälzen, Streuen.
    Szenenwechsel = Bildnummern im Ausschnitt, ab denen schon die nächste Szene des Rohvideos zu sehen ist (sonst blitzt sie am Schnitt kurz auf)."""
    import numpy as np, cv2
    c = "" if not box else f",crop=iw*{box[2] - box[0]}:ih*{box[3] - box[1]}:iw*{box[0]}:ih*{box[1]}"
    x = subprocess.run([FF, "-loglevel", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", datei, "-vf", f"setpts=PTS-STARTPTS{c},scale=180:320,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    F = np.frombuffer(x, np.uint8).reshape(-1, 320, 180); M, R = [0.0], [0.0]; gx, gy = np.meshgrid(np.arange(180, dtype=np.float32), np.arange(320, dtype=np.float32))
    for u, v in zip(F, F[1:]):
        f = cv2.calcOpticalFlowFarneback(v, u, None, 0.5, 4, 21, 3, 5, 1.2, 0); M.append(np.percentile(np.hypot(f[..., 0], f[..., 1]), 97))
        w = cv2.remap(u, gx + f[..., 0], gy + f[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); R.append(np.percentile(np.abs(w.astype(np.int16) - v.astype(np.int16)), 97))
    d = np.array([0.0] + [float(np.abs(u.astype(np.int16) - v.astype(np.int16)).mean()) for u, v in zip(F, F[1:])]); ruhe = float(np.median(d[1:])) if len(d) > 1 else 0.0
    return float(np.percentile(M, 85)), float(np.percentile(R, 85)), [i for i, x in enumerate(d) if x > 22 and x > 4 * ruhe]
def ausgleich(teile, G, flink, weit=0.45, still=()):
    """Schnelle Szenen nicht dehnen: lieber die Schnittstellen verschieben (höchstens „weit“ Sekunden), wenn eine Nachbarszene noch Material hat. Kleinste Summe aus Dehnung (schnelle Szenen zählen viel) und Verschiebung."""
    L = [float(p["q"][1]) - float(p["q"][0]) for p in teile]; G0 = list(G); lang = [l / (0.97 if f else 0.55 if n in still else 0.80) for n, (l, f) in enumerate(zip(L, flink))]; kurz = [min(0.45, G0[i + 1] - G0[i]) for i in range(len(L))]
    def kosten(i, x):           # nur die beiden Szenen an der Schnittstelle i
        k = 0.5 * (x - G0[i]) ** 2
        for n, D in ((i - 1, x - G[i - 1]), (i, G[i + 1] - x)): k += (40 if flink[n] else 10) * max(0.0, D - lang[n]) ** 2 + 400 * max(0.0, kurz[n] - D) ** 2
        return k
    for schritt in (0.04, 0.02, 0.01):
        for _ in range(400):
            ruhig = True
            for i in range(1, len(G) - 1):
                x = min((G[i] - schritt, G[i], G[i] + schritt), key=lambda x: (kosten(i, x) if abs(x - G0[i]) <= weit else 1e9, abs(x - G[i])))
                if x != G[i] and kosten(i, x) < kosten(i, G[i]) - 1e-7: G[i] = x; ruhig = False
            if ruhig: break
    v = [f"{i}: {G0[i]:.2f}→{G[i]:.2f}" for i in range(1, len(G) - 1) if abs(G[i] - G0[i]) > 0.02]
    if v: print("  Schnitte verschoben (schnelle Szenen nicht dehnen):", " · ".join(v), flush=True)
    return G
def plan(teile, worte, stimm_ende, roh="roh.mp4"):
    """Aus Wort-Ankern feste Dauern machen → [(a, b, dauer, crop, schnell)]"""
    G, out, flink, still = [0.0], [], [], set(); teile = [dict(p, q=list(map(float, p["q"]))) for p in teile]; takt = info(roh)[2] if os.path.exists(roh) else 24.0
    for n, p in enumerate(teile):
        a, b = map(float, p["q"]); t = G[-1]
        if p.get("d") is not None: ende = t + float(p["d"])
        elif p.get("zeit") is not None: ende = float(p["zeit"])
        elif p.get("bis") == "schluss": ende = TON_LAENGE
        elif p.get("bis") == "ende": ende = stimm_ende + NACH
        elif p.get("bis") is not None: ende = worte[int(p["bis"])]["s"] - VOR
        else: ende = t + b - a
        G.append(ende)
        try: m, r, wechsel = bewegung(roh, a, b, p.get("crop"))
        except Exception as e: print("  Messung geht nicht:", str(e)[:120], flush=True); m, r, wechsel = 99.0, 99.0, []
        for i in wechsel:       # fremde Bilder am Rand abschneiden
            if i / takt < 0.25: p["q"][0] = round(a + (i + 0.5) / takt, 3)
            elif (b - a) - i / takt < 0.25: p["q"][1] = round(a + (i - 0.5) / takt, 3)
            print(f"  Szene {n}: Szenenwechsel im Rohvideo bei {a + i / takt:.2f} s → Ausschnitt {p['q'][0]:.2f}–{p['q'][1]:.2f}", flush=True)
        if wechsel and p["q"] != [a, b]: m, r, _ = bewegung(roh, *p["q"], p.get("crop"))
        if m < 1.0 and r < 8: still.add(n)      # Standbild-artig: verträgt starke Zeitlupe
        if p.get("flink") is not None: flink.append(bool(p["flink"])); continue
        flink.append(m > 12 or r > 28); print(f"  Szene {n}: Bewegung {m:.1f}, Rest {r:.0f} → {'schnell' if flink[-1] else 'ruhig'}", flush=True)
    global SCHNITTE; G0 = list(G)
    if os.environ.get("AUSGLEICH", "1") != "0": G = ausgleich(teile, G, flink, float(os.environ.get("AUSGLEICH", "0.45")), still)
    SCHNITTE = list(zip(G0, G))
    for n, p in enumerate(teile):
        a, b = map(float, p["q"]); L = b - a; t, ende = G[n], G[n + 1]; D = ende - t
        if D < 0.35: print(f"  FEHLER Teil {n}: nur {D:.2f} s"); raise SystemExit(1)
        halt = p.get("halt", "anfang")
        if D < L:
            if halt == "ganz":
                if L / D > 1.6: a, b = a, a + D * 1.6
            elif halt == "ende": a = b - D
            else: b = a + D
        f = D / (b - a)
        if f > 1.4: print(f"  WARNUNG Teil {n}: {f:.2f}-fach gedehnt")
        if flink[n] and f > 1.08: print(f"  HINWEIS Teil {n}: schnelle Szene {f:.2f}-fach gedehnt (ohne Zwischenbilder, kann ruckeln) → längeren Ausschnitt wählen")
        print(f"  Teil {n}: {a:5.2f}–{b:5.2f} → {t:5.2f}–{ende:5.2f} ({D:.2f} s, Tempo {1 / f:.2f}{', schnell' if flink[n] else ''})" + (f" Ausschnitt {p['crop']}" if p.get("crop") else ""), flush=True)
        out.append((a, b, D, p.get("crop"), flink[n]))
    return out, G[-1]
def bildschnitt(teile, W, H, fps, aus):
    filt, namen = [], []
    for i, (a, b, D, box, flink) in enumerate(teile):
        f = D / (b - a); k = f"[0:v]trim=start={a:.3f}:end={b:.3f},setpts=(PTS-STARTPTS)*{f:.5f}"
        if box:
            x0, y0, x1, y1 = box
            if abs((x1 - x0) - (y1 - y0)) > 0.011: print("Ausschnitt muss das Seitenverhältnis behalten:", box); raise SystemExit(1)
            cw, ch = int(W * (x1 - x0)) // 2 * 2, int(H * (y1 - y0)) // 2 * 2
            k += f",crop={cw}:{ch}:{int(W * x0)}:{int(H * y0)},scale={W}:{H}:flags=lanczos"
        if f > 1.05 and not flink: k += f",minterpolate=fps={fps:g}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
        if WARM: k += f",colorbalance=rm={0.06 * WARM:.3f}:bm={-0.09 * WARM:.3f}:rh={0.05 * WARM:.3f}:bh={-0.08 * WARM:.3f}:rs={0.02 * WARM:.3f}:bs={-0.03 * WARM:.3f}"
        n = round(D * fps); k += f",fps={fps:g},tpad=stop_mode=clone:stop_duration=0.5,trim=end_frame={n},setpts=N/({fps:g}*TB),setsar=1,format=yuv420p[v{i}]"
        filt.append(k); namen.append(f"[v{i}]")
    filt.append("".join(namen) + f"concat=n={len(namen)}:v=1:a=0[v]")
    ff("-i", "roh.mp4", "-filter_complex", ";".join(filt), "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "13", "-pix_fmt", "yuv420p", aus)
STIMME_PEGEL = 1.6   # je Job änderbar: "stimme_pegel" (seit Do 31.12.2026: Kevs eigene, fertig bearbeitete Aufnahme läuft mit "stimme_fertig": true ohne PUTZEN und mit Pegel 1.0)
def musik(dv):
    fade = f"afade=t=in:d=0.5,afade=t=out:st={dv - 1.2:.2f}:d=1.2"
    ff("-i", "m.audio", "-vn", "-af", f"{AF},atrim=0:{dv:.2f},asetpts=N/SR/TB,volume={PEGEL},{fade},apad,atrim=0:{dv:.2f}", "-ar", "44100", "-ac", "2", "musik.wav")
def ton_stimme(dv, aus):
    ff("-i", "s.wav", "-af", f"{AF},adelay=300:all=1,volume={STIMME_PEGEL:g},apad,atrim=0:{dv:.2f},asetpts=N/SR/TB", "-ar", "44100", "-ac", "2", "stimme.wav"); musik(dv)
    ff("-i", "stimme.wav", "-i", "musik.wav", "-filter_complex", "[0:a][1:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.97[a]", "-map", "[a]", "-ar", "44100", "-ac", "2", "mix.wav")
    ff("-i", "schnitt.mp4", "-i", "mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{dv:.2f}", "-movflags", "+faststart", aus)
def ton_asmr(teile, dv, aus):
    filt, namen = [], []
    for i, (a, b, D, *_) in enumerate(teile):
        tempo = (b - a) / D
        filt.append(f"[0:a]{AF},atrim=start={a:.3f}:end={b:.3f},asetpts=N/SR/TB,atempo={tempo:.4f},apad,atrim=0:{D:.3f},afade=t=in:d=0.04,afade=t=out:st={D - 0.06:.3f}:d=0.06[a{i}]"); namen.append(f"[a{i}]")
    filt.append("".join(namen) + f"concat=n={len(namen)}:v=0:a=1,highpass=f=60,acompressor=threshold=-24dB:ratio=2.5:attack=5:release=80,volume=1.4,apad,atrim=0:{dv:.2f},asetpts=N/SR/TB[a]")
    ff("-i", "roh.mp4", "-filter_complex", ";".join(filt), "-map", "[a]", "-ar", "44100", "-ac", "2", "g0.wav"); musik(dv)
    # Geräusche auf etwa die Lautstärke der Stimm-Fassungen heben (Ziel -25 dB im Mittel, höchstens +14 dB), sonst hört man am Handy fast nichts
    m = laut("g0.wav", 0, dv); plus = max(0.0, min(14.0, -25.0 - m)); print(f"  Geräusche im Mittel {m:.1f} dB, angehoben um {plus:.1f} dB", flush=True)
    ff("-i", "g0.wav", "-af", f"volume={plus:.1f}dB,alimiter=limit=0.9:level=false", "-ar", "44100", "-ac", "2", "geraeusch.wav")
    ff("-i", "geraeusch.wav", "-i", "musik.wav", "-filter_complex", "[0:a][1:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]", "-map", "[a]", "-ar", "44100", "-ac", "2", "mix.wav")
    ff("-i", "schnitt.mp4", "-i", "mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", f"{dv:.2f}", "-movflags", "+faststart", aus)
def bilder(video, zeiten, breite):
    ims = []
    for n, t in enumerate(zeiten):
        ff("-ss", f"{t:.2f}", "-i", video, "-frames:v", "1", "-vf", f"scale={breite}:-2", f"b{n}.jpg"); ims.append(Image.open(f"b{n}.jpg").convert("RGB"))
    return ims
ART = {"A": "Fertiges Gericht zuerst · Stimme + Untertitel", "B": "Hitze zuerst · Stimme + Untertitel", "C": "Nahaufnahme zuerst · nur Geräusche, ohne Text", "D": "Zubereitung zuerst · Text-Hook + Stimme"}
def bogen(zeilen, datei, titel, breite, schrift):
    f = ImageFont.truetype("font.ttf", schrift); kopf = int(schrift * 1.9); w, h = zeilen[0][1][0].size; sp = max(len(z[1]) for z in zeilen)
    im = Image.new("RGB", (sp * w + (sp - 1) * 6, kopf + len(zeilen) * (h + kopf)), "white"); d = ImageDraw.Draw(im)
    d.text((8, int(schrift * 0.3)), titel, font=f, fill=(0, 0, 0)); y = kopf
    for text, ims in zeilen:
        d.rectangle([0, y, im.size[0], y + kopf], fill=(30, 30, 30)); d.text((8, y + int(schrift * 0.3)), text, font=f, fill=(255, 212, 0)); y += kopf
        for i, b in enumerate(ims): im.paste(b, (i * (w + 6), y))
        y += h
    im.save(datei, quality=88)
if __name__ == "__main__":
    api = None
    if not DRY:
        from huggingface_hub import HfApi
        api = HfApi(token=os.environ["HF_TOKEN"])
    def hoch(p, ziel):
        for v in range(5 if api else 0):          # Hugging Face antwortet manchmal mit 502: dann noch einmal, statt den ganzen Job zu verlieren
            try: api.upload_file(path_or_fileobj=p, path_in_repo=ziel, repo_id="kevrsztorm/fitmitkev-bilder", repo_type="dataset"); break
            except Exception as e:
                if v == 4: raise
                print("   Hochladen noch einmal:", ziel, str(e)[:90], flush=True); time.sleep(8 * (v + 1))
    lade(MUSIK, "m.audio"); nur = [x for x in os.environ.get("NUR", "").split(",") if x]
    if os.environ.get("PLAN"):   # Plan aus dem Repo, nur die Stimm-Links kommen über env
        lade(f"{RAW}/{os.environ['PLAN']}", "plan.json"); st = json.loads(os.environ.get("STIMMEN", "{}")); JOBS = [dict(j, voice=st.get(j["name"])) for j in json.load(open("plan.json")) if j["name"] in st or (j.get("ton_aus") and j["name"] in os.environ.get("NAMEN", j["name"]).split(","))]
    else: JOBS = json.loads(os.environ["JOBS"])
    for j in JOBS:
        n = j["name"]
        if isinstance(j["roh"], list):   # seit 24.12.2026: mehrere Rohvideos je Gericht → hintereinander zu EINEM Rohvideo (jedes auf 15,0 s gekürzt; das zweite beginnt also bei 15,0)
            for i, u in enumerate(j["roh"]): lade(u, f"r{i}.mp4")
            f0 = info("r0.mp4")[2]; k = len(j["roh"]); LG = float(j.get("roh_laenge", 15.0)); N = round(LG * f0)
            G0 = info("r0.mp4")[1]; hat = [info(f"r{i}.mp4")[3] for i in range(k)]
            fk = ";".join(f"[{i}:v]fps={f0:g},scale={G0[0]}:{G0[1]}:flags=lanczos,tpad=stop_mode=clone:stop_duration={LG:g},trim=end_frame={N},setpts=N/({f0:g}*TB),setsar=1,format=yuv420p[v{i}];"
                          + (f"[{i}:a]{AF},apad" if hat[i] else f"anullsrc=r=44100:cl=stereo,{AF}") + f",atrim=0:{N / f0:.5f},asetpts=N/SR/TB[a{i}]" for i in range(k))
            ff(*[x for i in range(k) for x in ("-i", f"r{i}.mp4")], "-filter_complex", fk + ";" + "".join(f"[v{i}][a{i}]" for i in range(k)) + f"concat=n={k}:v=1:a=1[v][a]",
               "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "9", "-c:a", "aac", "-b:a", "256k", "roh.mp4")
        else: lade(j["roh"], "roh.mp4")
        dr, (W, H), fps, ton = info("roh.mp4"); print(f"===== {n}: {dr:.2f} s, {W}x{H}, {fps} fps, Ton {ton}", flush=True)
        STIMME_PEGEL = float(j.get("stimme_pegel", 1.6))
        fertig = j.get("ton_aus"); lade(fertig or j["voice"], "s.audio"); vs = 0.0 if fertig else 0.3      # fertiger Ton hat die 0,3 s Vorlauf schon
        if fertig and (j.get("ton_teile") or j.get("ton_tempo")): ton_schneiden("s.audio", j.get("ton_teile") or [[0.0, round(info("s.audio")[0] - 0.02, 2)]], float(j.get("ton_tempo", 1.0)), "s.wav")
        else: ff("-i", "s.audio", "-vn", "-af", AF if (fertig or j.get("stimme_fertig")) else f"{AF},{PUTZEN}" + (f",atempo={float(j['tempo']):.4f}" if j.get("tempo") else ""), "-ar", "44100", "-ac", "2", "s.wav")
        TON_LAENGE = info("s.wav")[0]
        w = j.get("worte") or ausrichten(j.get("gesprochen") or j["text"], "s.wav")
        if j.get("gesprochen") and not j.get("worte"):
            zeige = [x for x in j["text"].split() if norm(x)]
            if len(zeige) != len(w): print("FEHLER: text und gesprochen haben verschieden viele Wörter", len(zeige), len(w)); raise SystemExit(1)
            w = [dict(x, w=y) for x, y in zip(w, zeige)]
        worte = [{"w": x["w"], "s": vs + x["s"], "e": vs + x["e"]} for x in w]; ende = worte[-1]["e"]
        print("Wörter:", " ".join(f"{i}:{x['w']}@{x['s']:.2f}" for i, x in enumerate(worte)), f"| Stimme endet {ende:.2f}", flush=True)
        if ende > 13.0: print("  WARNUNG: Stimme endet nach 13,0 s")
        kev, pruef = [], []
        for fa, spez in j["fassungen"].items():
            if nur and fa not in nur: continue
            print(f"--- {n} {fa}", flush=True); teile, dv = plan(spez["teile"], worte, ende); dv = round(dv * fps) / fps
            if os.environ.get("NUR_PLAN"): continue
            bildschnitt(teile, W, H, fps, "schnitt.mp4"); d2 = info("schnitt.mp4")[0]; dv = min(dv, d2); aus = f"{n}_{fa}.mp4"
            if spez.get("asmr"):
                if not ton: print("FEHLER: Rohvideo ohne Ton"); raise SystemExit(1)
                ton_asmr(teile, dv, "asmr.mp4")   # ab 23.12.: auch ohne Stimme mit Text-Hook (Kurzfassung)
                if spez.get("hook"): hook("asmr.mp4", spez["hook"], aus, "font.ttf", min(dv, float(spez.get("hook_dauer", 2.8))), spez.get("hook_gelb"))
                else: os.replace("asmr.mp4", aus); ki_markieren(aus)
            else:
                if fertig: ff("-i", "schnitt.mp4", "-i", "s.wav", "-map", "0:v", "-map", "1:a", "-af", "apad", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{dv:.2f}", "-movflags", "+faststart", "ton.mp4")
                else: ton_stimme(dv, "ton.mp4")
                if spez.get("show"):   # Airfryer-Reihe seit Mo 28.12.2026: bewegte Texte in 1080 x 1920 (tools/airfryer/textshow.py), ersetzt Untertitel und Titel
                    for q, zi in (("tools/airfryer/textshow.py", "textshow.py"), ("tools/fonts/SofiaSans-ExtraBold.ttf", "SofiaSans-ExtraBold.ttf"), ("tools/fonts/DynaPuff-Bold.ttf", "DynaPuff-Bold.ttf")):
                        if not os.path.exists(zi): lade(f"{RAW}/{q}", zi)
                    from textshow import show
                    show("ton.mp4", aus, worte, spez["show"], ki=ki_markieren)
                else: untertitel("ton.mp4", j["text"], "ut.mp4", words=worte, fontpfad="font.ttf", groesse=0.068, hoehe_anteil=0.75, gelb="kalorien", ab=int((spez.get("reihe") or {}).get("untertitel_ab", 0)))
                hd = min(dv, float(spez.get("hook_dauer", 2.8)))
                if spez.get("show"): pass
                elif spez.get("reihe"): R = spez["reihe"]; reihe("ut.mp4", aus, "font.ttf", R["titel"], R["schild"], worte, R.get("liste"), ki=ki_markieren)
                elif spez.get("tafeln"):
                    L = [dict(text=spez["hook"], von=0, bis=hd, gelb=spez.get("hook_gelb"))] if spez.get("hook") else []
                    for x in spez["tafeln"]:
                        a = am_schnitt(worte[x["von"]]["s"] - VOR); b = dv if x.get("bis") is None else am_schnitt(worte[x["bis"]]["s"] - VOR) - 0.02
                        a = max(a, L[-1]["bis"] + 0.02) if L else max(0.0, a); L.append(dict(x, von=round(a, 2), bis=round(b, 2)))
                    print("  Tafeln:", " · ".join(f"{x['text']} {x['von']:.2f}–{x['bis']:.2f}" for x in L), flush=True); tafeln("ut.mp4", L, aus, "font.ttf")
                elif spez.get("hook"): hook("ut.mp4", spez["hook"], aus, "font.ttf", hd, spez.get("hook_gelb"))
                else: os.replace("ut.mp4", aus); ki_markieren(aus)
            d3, gr, f3, t3 = info(aus); stufen = [laut(aus, a, min(a + 3, d3 - 0.3)) for a in range(0, int(d3 - 1), 3)]
            print(f"  FERTIG {aus}: {d3:.2f} s, {gr}, {f3} fps, {os.path.getsize(aus) / 1e6:.1f} MB, Lautstärke je 3 s {stufen}", flush=True)
            if min(stufen) < -60 or not t3: print("FEHLER: Stille im Video"); raise SystemExit(1)
            hoch(aus, f"{j['ziel']}/{aus}")
            z = [0.15, 1.0] + [1.0 + (d3 - 1.6) * i / 5 for i in range(1, 6)]
            for i, x in enumerate(z[2:], 2):      # nicht genau auf einen Schnitt: sonst steht auf dem Bogen der alte Untertitel unter dem neuen Bild
                von = max([g for _, g in SCHNITTE if g <= x + 0.08] or [0.0]); bis = min([g for _, g in SCHNITTE if g > x + 0.08] or [d3])
                if x - von < 0.3 and bis - von > 0.5: z[i] = von + min(0.45, 0.6 * (bis - von))
            kev.append((f"{fa} · {spez.get('art') or ART.get(fa, '')} · {d3:.0f} s".replace(".", ","), bilder(aus, z, 270)))
            pruef.append((f"{fa}  {d3:.2f} s", bilder(aus, [min(d3 - 0.06, 0.05 + 0.5 * i) for i in range(int(d3 / 0.5) + 1)], 150)))
        if os.environ.get("NUR_PLAN"): print("OK", n, "(nur Plan)", flush=True); continue
        if nur: print("OK", n, "(nur", ",".join(nur) + ", Bögen unverändert)", flush=True); continue
        bn = j.get("bogen_name", n)
        bogen(kev, "bogen.jpg", j.get("titel") or n, 270, 26); hoch("bogen.jpg", f"{j['ziel']}/{bn}_bogen.jpg")
        bogen(pruef, "pruef.jpg", n, 150, 16); hoch("pruef.jpg", f"{j['ziel']}/{bn}_pruef.jpg")
        if DRY: os.replace("bogen.jpg", f"{n}_bogen.jpg"); os.replace("pruef.jpg", f"{n}_pruef.jpg")
        print("OK", n, flush=True)
