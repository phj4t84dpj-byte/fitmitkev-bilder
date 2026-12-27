# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "pillow", "numpy"]
# ///
# Promo-Reel „Das ist kein Ausrutscher. Das ist Tag 13.“ zum 30-Tage-Plan „Satt durch den Januar“ (Kev So 27.12.2026, 12:27).
# Schneidet Szenen aus fertigen Rohvideos, legt Kalenderblätter, Namen und die Schlusskarte darüber (PNG aus buchkarten/promo/) und mischt Stimme + leise Musik.
# env STIMME = Link zur Stimme (nur über env, nie ins Repo) · RAW = Basis der Repo-Dateien (mit Commit) · ZIEL = Ordner im Datensatz · DRY=1 = lokal mit Testbildern
# Ergebnis: <ZIEL>/Promo-Satt-durch-den-Januar.mp4 (1080x1920, 24 B/s) und <ZIEL>/promo_gross_<n>.jpg (Prüfbögen). Kostet keine Credits.
import os, re, subprocess, io, wave, struct, requests, numpy as np, imageio_ffmpeg
from PIL import Image
FF = imageio_ffmpeg.get_ffmpeg_exe(); DRY = bool(os.environ.get("DRY")); REPO = "kevrsztorm/fitmitkev-bilder"
HF = f"https://huggingface.co/datasets/{REPO}/resolve/main/"; ZIEL = os.environ.get("ZIEL", "promo_januar")
W, H, F = 1080, 1920, 24; f = lambda t: round(t * F)
REEL = os.environ.get("REEL", "1")   # 1 = „Das ist kein Ausrutscher“ (Fassung 3, Anfang nach dem Muster der viralen Reels) · 2 = „Was koche ich heute nur?“ (Frau, 28 s)
Q = {"burger": "reels3012/roh/BurgerNeu1.mp4", "burger2": "reels3012/roh/BurgerNeu2.mp4", "haelften": "promo_januar/roh/BurgerHaelften.mp4", "frau": "promo_januar/roh/FrauPlan.mp4", "tablet": "repo:buchkarten/promo/tablet.mp4",
     "nudel1": "reel_nudel/roh/NudelNeu1.mp4", "nudel2": "reel_nudel/roh/NudelNeu2.mp4", "promo": "promo_januar/roh/PromoEssen.mp4",
     **{k: f"promo_januar/roh4/{v}.mp4" for k, v in {"cann": "Cannelloni_1", "curry": "Currywurst_1", "pizza": "PizzaNudel_1", "nacho": "Nachos_2", "schoko": "Schokokuchen_1", "ende": "Ende_2"}.items()},   # neu gedreht So 27.12., 16:32
     "bauern": "testreels3012/roh/Bauernfruehstueck.mp4", "schinken": "testreels3112/roh/Schinkennudeln.mp4"}
VOLL = (0, 0, 1, 1)
# Szene: Quelle, Start in der Quelle, Anfang im Reel, Ausschnitt (x0, y0, x1, y1), Tempo · Einblendung: Bild, Start, Ende, Mitte x, Mitte y, Größe, Drehung, Art
# Stimme: (von, bis) in der geputzten Aufnahme, Anfang im Reel · Geräusche: (Quelle, von, bis, Anfang im Reel, Pegel)
if REEL == "1":
    NAME = "Promo-Satt-durch-den-Januar"; ENDE = 19.0
    # Fassung 4 (Kev 16:29/16:30: starre Stellen neu, Burger raus, „so lecker wie vom Buch + wie unsere viralen reels“): jede Szene hat eine Handlung
    ENDE = 19.4
    SZ = [("cann", .72, 0, VOLL, 1), ("cann", 3.95, 2.60, VOLL, 2.2), ("curry", 3.68, 3.35, VOLL, 1), ("curry", .06, 4.00, VOLL, 1), ("curry", 13.0, 5.35, VOLL, 1),
          ("pizza", 6.35, 6.30, VOLL, 1), ("pizza", 8.95, 7.00, VOLL, 1), ("pizza", 3.45, 7.55, VOLL, 3), ("pizza", 1.12, 8.20, VOLL, 1),
          ("schoko", .75, 9.60, VOLL, 1), ("schoko", 7.38, 10.85, VOLL, 1), ("nacho", .55, 12.0, VOLL, 1), ("bauern", .10, 13.25, (.10, .17, .93, 1.0), 1),
          ("schinken", 5.62, 13.90, VOLL, 1), ("cann", 13.42, 14.70, VOLL, 1), ("ende", 2.35, 15.45, VOLL, 1)]
    E = [("hook_r", 0, 1.70, 540, 960, 1, 0, "reel"),
         ("b4", 1.72, 3.35, 895, 300, .72, 5, "knall"), ("n4", 2.05, 3.35, 500, 1455, .88, 0, "hoch"),
         ("b5", 3.45, 6.30, 215, 330, .8, 5, "knall"), ("n5", 4.15, 6.30, 500, 1455, .88, 0, "hoch"),
         ("b17", 6.40, 9.60, 895, 300, .72, -4, "knall"), ("n17", 7.05, 9.60, 500, 1455, .88, 0, "hoch"),
         ("n14", 9.75, 12.0, 500, 1455, .88, 0, "hoch"), ("b14", 10.95, 12.0, 215, 300, .72, -4, "knall"),
         ("b16", 12.08, 13.25, 215, 300, .72, 5, "knall"), ("b12", 13.25, 13.90, 870, 330, .8, -4, "knall"), ("b24", 13.90, 14.70, 870, 330, .8, 4, "knall"),
         ("u1", 12.10, 13.90, 500, 1455, .88, 0, "hoch"), ("u2", 13.95, 15.45, 500, 1455, .88, 0, "hoch"),
         ("karte2", 15.51, 99, 540, 545, .9, 0, "karte"), ("knopf", 17.55, 99, 540, 1490, .82, 0, "pop")]
    ST = [(0, 1.46, .10), (1.60, 2.70, 1.74), (2.97, 5.42, 3.45), (5.60, 8.15, 6.38), (8.31, 10.62, 9.68), (10.85, 12.60, 12.05), (12.68, 14.25, 13.92), (14.50, 17.76, 15.58)]   # Ende neu (Kev 16:52): „Den 30-Tage-Plan findest du jetzt als Link im Profil.“
    GE = []   # Essensgeräusche ganz weg (Kev So 27.12., 16:50: „zu fake also zu laut“)
    MUS = "0.10"
else:
    # Fassung 4 (Kev So 27.12., 17:06: „ja auch umbauen und alles starre raus“): neue Essens-Szenen, kein Burger, Ende ohne Datum, keine Geräusche, Text in der normalen Reel-Schrift, Kühlschrank und Salat mit Bildwechsel
    NAME = "Promo-Was-koche-ich-heute"; ENDE = 24.6
    SZ = [("frau", .17, 0, VOLL, 1), ("frau", 1.92, 1.75, (.10, .06, .90, .86), 1), ("frau", 4.55, 3.45, VOLL, 1), ("frau", 5.90, 4.80, (.10, 0, .90, .80), 1),
          ("frau", 7.95, 6.10, (.24, .0, .98, .74), 1), ("tablet", 0, 8.65, VOLL, 1),
          ("cann", .72, 10.80, VOLL, 1), ("curry", .06, 12.55, VOLL, 1), ("curry", 13.0, 13.65, VOLL, 1), ("schoko", .75, 14.50, VOLL, 1), ("schoko", 7.38, 15.35, VOLL, 1),
          ("frau", 10.95, 16.45, VOLL, 1), ("frau", 14.85, 18.35, VOLL, 1), ("frau", 16.62, 19.40, VOLL, 1), ("ende", 2.35, 20.70, VOLL, 1)]
    E = [("f1_r", 0, 3.45, 540, 1938, 1, 0, "reel"), ("f2_r", 3.50, 4.80, 540, 870, 1, 0, "steht"), ("f3_r", 4.80, 6.10, 540, 870, 1, 0, "reel"),
         ("f4", 6.30, 8.65, 500, 1455, .88, 0, "hoch"),
         ("b4", 10.95, 12.55, 895, 300, .72, 5, "knall"), ("n4", 11.40, 12.55, 500, 1455, .88, 0, "hoch"),
         ("b5", 12.65, 14.50, 215, 330, .8, 5, "knall"), ("n5", 13.05, 14.50, 500, 1455, .88, 0, "hoch"),
         ("n14", 14.65, 16.45, 500, 1455, .88, 0, "hoch"), ("b14", 15.40, 16.45, 215, 300, .72, -4, "knall"),
         ("f5", 16.65, 18.35, 400, 1165, .85, 0, "hoch"), ("f6", 18.50, 20.70, 500, 1455, .82, 0, "hoch"),
         ("karte2", 20.76, 99, 540, 545, .9, 0, "karte"), ("knopf", 22.75, 99, 540, 1490, .82, 0, "pop")]
    ST = [(0, 3.30, .10), (3.52, 4.72, 3.52), (4.76, 5.92, 4.78), (6.20, 7.34, 6.18), (7.58, 8.68, 7.42), (8.86, 11.08, 8.70), (11.32, 12.82, 10.98), (13.02, 14.55, 12.62),
          (14.80, 16.42, 14.50), (16.68, 18.38, 16.50), (18.55, 20.85, 18.40), (21.14, 24.31, 20.80)]
    GE = []
    MUS = "0.10"
FB = os.environ.get("FB") == "1"   # Facebook: Schlusskarte ohne „Start: 4. Januar“ (karte_fb.png), Knopf „Link im 1. Kommentar“ (knopf_fb.png), Schlusssatz aus env STIMME2
if FB:   # env ALT = Sekunde in der alten Aufnahme, an der „Am 4. Januar …“ beginnt (Reel 1) · NEU = "von,bis" des neuen Schlusssatzes in STIMME2 · EIN = Anfang im Reel · ENDE = neue Länge · LANG = Tempo der letzten Szene
    ENDE = float(os.environ["ENDE"]); q, s, t, c, v = SZ[-1]; SZ[-1] = (q, s, t, c, float(os.environ.get("LANG", "1")))
    E = [({"karte": "karte_fb", "karte2": "karte_fb", "knopf": "knopf_plan"}.get(k, k), *r) for k, *r in E]; NAME += "-Facebook"
    ST = [(0, float(os.environ["ALT"]), .10)] if REEL == "1" else ST[:-1]
    ST2 = (*map(float, os.environ["NEU"].split(",")), float(os.environ["EIN"]))
N = f(ENDE)
PUTZEN = "aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,highpass=f=100:poles=2,adeclick,acompressor=threshold=-18dB:ratio=3:attack=2:release=60,afade=t=in:st=0:d=0.08"
_UUID = bytes.fromhex("BE7ACFCB97A942E89C71999491E3AFAC")   # KI-Kennzeichnung wie in tools/video/ki_markieren.py
def ff(*a):
    r = subprocess.run([FF, "-y", "-loglevel", "error", *a], capture_output=True, text=True)
    if r.returncode: print(r.stderr); raise SystemExit(1)
def lade(u, p):
    r = requests.get(u, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
SP = {}
def sp(k):
    if k not in SP:
        if DRY: SP[k] = Image.open(f"{os.environ['PNG']}/{k}.png").convert("RGBA")
        else: r = requests.get(f"{os.environ['RAW']}/buchkarten/promo/{k}.png", timeout=120); r.raise_for_status(); SP[k] = Image.open(io.BytesIO(r.content)).convert("RGBA")
    return SP[k]
CACHE = {}
def teil(k, s, r, a):
    key = (k, round(s, 3), r, round(a, 2))
    if key not in CACHE:
        im = sp(k)
        if s != 1: im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        if r: im = im.rotate(r, Image.BICUBIC, expand=True)
        if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
        CACHE[key] = im
    return CACHE[key]
def drauf(c, i):
    for k, a, e, x, y, s, r, art in E:
        n = i - f(a)
        if n < 0 or i >= f(e): continue
        al = 1
        if art == "knall": s *= [1.55, 1.28, 1.08, .95, .98, 1.0][min(n, 5)]; al = [.45, .85, 1, 1, 1, 1][min(n, 5)]
        elif art == "hoch": p = 1 - (1 - min(1, (n + 1) / 6)) ** 3; y += 60 * (1 - p); al = p
        elif art == "reel": al = min(1, (f(e) - i) / 6)   # Text in der normalen Reel-Schrift (Bild über die volle Fläche, blendet am Ende weich aus)
        elif art == "karte": p = 1 - (1 - min(1, (n + 1) / 9)) ** 3; y -= 260 * (1 - p); al = min(1, (n + 1) / 4)
        elif art == "pop":
            s *= [.6, .85, 1.06, 1.03, 1.0][min(n, 4)]; al = min(1, (n + 1) / 3)
            if n > 14: s *= 1 + .028 * max(0, np.sin((n - 14) / F * 2 * np.pi * 1.1))
        im = teil(k, s, r, al); c.paste(im, (round(x - im.width / 2), round(y - im.height / 2)), im)
def klopf():
    sr = 44100; o = np.zeros(int(N / F * sr) + sr); g = np.random.default_rng(3); t = np.arange(int(.22 * sr)) / sr
    ton = np.sin(2 * np.pi * (70 * t + 1.5 * (1 - np.exp(-t * 40)))) * np.exp(-t * 26) * .75 + np.convolve(g.standard_normal(len(t)), np.ones(6) / 6, "same") * np.exp(-t * 85) * .5
    for k, a, *_ in E:
        if k[0] == "b" or k[:5] == "karte": j = int((a + .05) * sr); o[j:j + len(t)] += ton * (.6 if k[:5] == "karte" else 1)
    w = wave.open("klopf.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(o * .5, -1, 1) * 32767).astype("<i2").tobytes()); w.close()
for k, p in Q.items():
    if k not in {z[0] for z in SZ}: continue
    if DRY: ff("-f", "lavfi", "-i", "testsrc2=s=720x1280:r=24:d=18", "-f", "lavfi", "-i", "sine=200:d=18", "-shortest", f"{k}.mp4")
    elif p.startswith("repo:"): lade(os.environ["RAW"] + "/" + p[5:], f"{k}.mp4")
    else: lade(HF + p, f"{k}.mp4")
    e = subprocess.run([FF, "-i", f"{k}.mp4", "-vf", "select='gt(scene,0.25)',showinfo", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    cuts = [float(x) for x in re.findall(r"pts_time:([\d.]+)", e)]; print(k, "Schnitte", cuts, flush=True)
    for n, (q, s, t, c, v) in enumerate(SZ):
        if q == k:
            d = ((SZ[n + 1][2] if n + 1 < len(SZ) else ENDE) - t) * v; drin = [x for x in cuts if s < x < s + d]
            print("  Szene", n, f"{s:.2f}-{s + d:.2f}", "!! SCHNITT IN DER SZENE" if drin else "ok", drin or "", flush=True)
for n, (q, s, t, c, v) in enumerate(SZ):
    nf = (f(SZ[n + 1][2]) if n + 1 < len(SZ) else N) - f(t); x0, y0, x1, y1 = c
    ff("-ss", f"{s:.3f}", "-i", f"{q}.mp4", "-an", "-vf", f"setpts=(PTS-STARTPTS)/{v},fps={F},crop=iw*{x1 - x0:.4f}:ih*{y1 - y0:.4f}:iw*{x0}:ih*{y0},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.4:5:5:0,setsar=1,format=yuv420p",
       "-frames:v", str(nf), "-c:v", "libx264", "-preset", "veryfast", "-crf", "10", f"t{n:02d}.mp4")
    e = subprocess.run([FF, "-i", f"t{n:02d}.mp4", "-f", "null", "-"], capture_output=True, text=True).stderr; ist = int(re.findall(r"frame= *(\d+)", e)[-1]); assert ist == nf, (n, q, ist, nf)
open("l.txt", "w").write("".join(f"file t{n:02d}.mp4\n" for n in range(len(SZ)))); ff("-f", "concat", "-i", "l.txt", "-c", "copy", "basis.mp4")
klopf()
if DRY: ff("-f", "lavfi", "-i", "sine=300:d=18", "s0.wav"); ff("-f", "lavfi", "-i", "sine=500:d=15", "m.wav")
else: lade(os.environ["STIMME"], "s0.wav"); lade(HF + "fmkreels/Mutzen_musik.mp4", "m.wav")
AF = "aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo"
ff("-i", "s0.wav", "-af", PUTZEN, "s.wav")
if FB: lade(os.environ["STIMME2"], "s1.wav"); ff("-i", "s1.wav", "-af", PUTZEN, "n.wav")
ff("-stream_loop", "2", "-i", "m.wav", "-vn", "-af", AF, "-t", "40", "m2.wav")
D = f"{N / F:.3f}"; ein, fc, mix = ["-i", "s.wav", "-i", "m2.wav", "-i", "klopf.wav"], [], []
for i, (a, b, t) in enumerate(ST):
    aus = f"afade=t=out:st={b - a - .06:.3f}:d=0.06," if b < 29 else ""
    fc.append(f"[0:a]{AF},atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,{aus}adelay={round(t * 1000)}:all=1,volume=1.6,apad=whole_dur={D}[s{i}]"); mix.append(f"[s{i}]")
if FB:   # neuer Schlusssatz als eigener Eingang (Nummer 3), gleiche Lautstärke wie der Rest
    ein += ["-i", "n.wav"]; a, b, t = ST2
    fc.append(f"[3:a]{AF},atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b - a - .06:.3f}:d=0.06,adelay={round(t * 1000)}:all=1,volume=1.6,apad=whole_dur={D}[sn]"); mix.append("[sn]")
fc.append(f"[1:a]{AF},atrim=0:{D},volume='{MUS}':eval=frame,afade=t=in:d=0.3,afade=t=out:st={N / F - 1:.2f}:d=1[m]"); fc.append(f"[2:a]{AF},volume=0.55,atrim=0:{D}[k]"); mix += ["[m]", "[k]"]
for i, (q, a, b, t, p) in enumerate(GE):
    ein += ["-i", f"{q}.mp4"]; fc.append(f"[{3 + FB + i}:a]{AF},atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st={b - a - .15:.3f}:d=0.15,volume={p},adelay={round(t * 1000)}:all=1,apad=whole_dur={D}[g{i}]"); mix.append(f"[g{i}]")
fc.append("".join(mix) + f"amix=inputs={len(mix)}:duration=longest:normalize=0,alimiter=limit=0.95:level=false,apad=whole_dur={D}[o]")
ff(*ein, "-filter_complex", ";".join(fc), "-map", "[o]", "-t", D, "mix.wav")
r = subprocess.Popen([FF, "-loglevel", "error", "-i", "basis.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
w = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(F), "-i", "-", "-i", "mix.wav", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "14M", "-bufsize", "20M", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", "out.mp4"], stdin=subprocess.PIPE)
TH = []
for i in range(N):
    b = r.stdout.read(W * H * 3); assert len(b) == W * H * 3, i
    c = Image.frombuffer("RGB", (W, H), b, "raw", "RGB", 0, 1).copy(); drauf(c, i); w.stdin.write(c.tobytes())
    if i % 6 == 0: TH.append(c.resize((324, 576), Image.LANCZOS))
w.stdin.close(); assert w.wait() == 0
e = subprocess.run([FF, "-i", "out.mp4", "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
print("\n".join(x for x in e.splitlines() if re.search("Duration|Stream|mean_volume|max_volume", x))[:900])
X = ('<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?><x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"><rdf:Description rdf:about="" xmlns:Iptc4xmpExt="http://iptc.org/std/Iptc4xmpExt/2008-02-29/">'
     '<Iptc4xmpExt:DigitalSourceType>http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia</Iptc4xmpExt:DigitalSourceType></rdf:Description></rdf:RDF></x:xmpmeta><?xpacket end="w"?>').encode()
open("out.mp4", "ab").write(struct.pack(">I", 24 + len(X)) + b"uuid" + _UUID + X)
B = []
for n in range(0, len(TH), 27):
    t = TH[n:n + 27]; s = Image.new("RGB", (9 * 328, 3 * 580), "white")
    for j, im in enumerate(t): s.paste(im, (j % 9 * 328, j // 9 * 580))
    s.save(f"g{n // 27}.jpg", quality=88); B.append(f"g{n // 27}.jpg")
if DRY: print("DRY fertig", B); raise SystemExit
from huggingface_hub import HfApi
api = HfApi(token=os.environ["HF_TOKEN"])
for a, b in [("out.mp4", f"{NAME}.mp4")] + [(x, f"{NAME}_gross_{n}.jpg") for n, x in enumerate(B)]: api.upload_file(path_or_fileobj=a, path_in_repo=f"{ZIEL}/{b}", repo_id=REPO, repo_type="dataset"); print("OK", b, flush=True)
