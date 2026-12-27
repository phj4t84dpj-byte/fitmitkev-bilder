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
HF = f"https://huggingface.co/datasets/{REPO}/resolve/main/"; ZIEL = os.environ.get("ZIEL", "promo_januar"); NAME = "Promo-Satt-durch-den-Januar"
W, H, F = 1080, 1920, 24; f = lambda t: round(t * F)
Q = {"burger": "reels3012/roh/BurgerNeu1.mp4", "nudel1": "reel_nudel/roh/NudelNeu1.mp4", "nudel2": "reel_nudel/roh/NudelNeu2.mp4", "promo": "promo_januar/roh/PromoEssen.mp4",
     "bauern": "testreels3012/roh/Bauernfruehstueck.mp4", "schinken": "testreels3112/roh/Schinkennudeln.mp4"}
VOLL = (0, 0, 1, 1)
# Quelle, Start in der Quelle, Anfang im Reel, Ausschnitt (x0, y0, x1, y1)
SZ = [("burger", .05, 0, VOLL), ("burger", 2.25, 1.62, (.10, .12, .90, .92)), ("nudel1", .75, 3.24, (.13, .0, 1.0, .87)), ("nudel2", 4.35, 5.15, VOLL),
      ("promo", .30, 5.97, VOLL), ("promo", 3.95, 8.52, VOLL), ("promo", 5.80, 9.84, (.06, .14, .86, .94)), ("promo", 7.80, 11.04, VOLL),
      ("bauern", .10, 12.10, (.10, .17, .93, 1.0)), ("schinken", 9.90, 12.97, VOLL), ("promo", 10.66, 14.74, VOLL)]
ENDE = 19.0; N = f(ENDE)
# Bild, Start, Ende, Mitte x, Mitte y, Größe, Drehung, Art
E = [("hook", 0, 1.62, 540, 365, 1.0, 0, "steht"),
     ("b13", 1.80, 3.24, 250, 430, 1.0, 5, "knall"), ("n13", 2.30, 3.24, 500, 1455, .88, 0, "hoch"),
     ("b17", 3.32, 5.97, 880, 345, .85, -4, "knall"), ("n17", 4.10, 5.97, 500, 1455, .88, 0, "hoch"),
     ("b5", 6.05, 8.52, 250, 430, 1.0, 5, "knall"), ("n5", 6.85, 8.52, 500, 1455, .88, 0, "hoch"),
     ("n14", 8.72, 11.04, 500, 1455, .88, 0, "hoch"), ("b14", 9.84, 11.04, 822, 430, 1.0, -4, "knall"),
     ("b16", 11.04, 12.10, 250, 430, 1.0, 5, "knall"), ("b12", 12.10, 12.97, 822, 430, 1.0, -4, "knall"), ("b24", 12.97, 14.74, 822, 430, 1.0, 4, "knall"),
     ("u1", 11.10, 12.97, 500, 1455, .88, 0, "hoch"), ("u2", 13.0, 14.74, 500, 1455, .88, 0, "hoch"),
     ("karte", 14.80, 99, 540, 545, .9, 0, "karte"), ("knopf", 16.45, 99, 540, 1490, .82, 0, "pop")]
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
        elif art == "karte": p = 1 - (1 - min(1, (n + 1) / 9)) ** 3; y -= 260 * (1 - p); al = min(1, (n + 1) / 4)
        elif art == "pop":
            s *= [.6, .85, 1.06, 1.03, 1.0][min(n, 4)]; al = min(1, (n + 1) / 3)
            if n > 14: s *= 1 + .028 * max(0, np.sin((n - 14) / F * 2 * np.pi * 1.1))
        im = teil(k, s, r, al); c.paste(im, (round(x - im.width / 2), round(y - im.height / 2)), im)
def klopf():
    sr = 44100; o = np.zeros(int(N / F * sr) + sr); g = np.random.default_rng(3); t = np.arange(int(.22 * sr)) / sr
    ton = np.sin(2 * np.pi * (70 * t + 1.5 * (1 - np.exp(-t * 40)))) * np.exp(-t * 26) * .75 + np.convolve(g.standard_normal(len(t)), np.ones(6) / 6, "same") * np.exp(-t * 85) * .5
    for k, a, *_ in E:
        if k[0] == "b" or k == "karte": j = int((a + .05) * sr); o[j:j + len(t)] += ton * (.6 if k == "karte" else 1)
    w = wave.open("klopf.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(o * .5, -1, 1) * 32767).astype("<i2").tobytes()); w.close()
for k, p in Q.items():
    if DRY: ff("-f", "lavfi", "-i", f"testsrc2=s=720x1280:r=24:d=15", f"{k}.mp4")
    else: lade(HF + p, f"{k}.mp4")
    e = subprocess.run([FF, "-i", f"{k}.mp4", "-vf", "select='gt(scene,0.25)',showinfo", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    cuts = [float(x) for x in re.findall(r"pts_time:([\d.]+)", e)]; print(k, "Schnitte", cuts, flush=True)
    for n, (q, s, t, c) in enumerate(SZ):
        if q == k:
            d = (SZ[n + 1][2] if n + 1 < len(SZ) else ENDE) - t; drin = [x for x in cuts if s < x < s + d]
            print("  Szene", n, f"{s:.2f}-{s + d:.2f}", "!! SCHNITT IN DER SZENE" if drin else "ok", drin or "", flush=True)
for n, (q, s, t, c) in enumerate(SZ):
    nf = (f(SZ[n + 1][2]) if n + 1 < len(SZ) else N) - f(t); x0, y0, x1, y1 = c
    ff("-ss", f"{s:.3f}", "-i", f"{q}.mp4", "-an", "-vf", f"fps={F},crop=iw*{x1 - x0:.4f}:ih*{y1 - y0:.4f}:iw*{x0}:ih*{y0},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.4:5:5:0,setsar=1,format=yuv420p",
       "-frames:v", str(nf), "-c:v", "libx264", "-preset", "veryfast", "-crf", "10", f"t{n:02d}.mp4")
open("l.txt", "w").write("".join(f"file t{n:02d}.mp4\n" for n in range(len(SZ)))); ff("-f", "concat", "-i", "l.txt", "-c", "copy", "basis.mp4")
klopf()
if DRY: ff("-f", "lavfi", "-i", "sine=300:d=18", "s0.wav"); ff("-f", "lavfi", "-i", "sine=500:d=15", "m.wav")
else: lade(os.environ["STIMME"], "s0.wav"); lade(HF + "fmkreels/Mutzen_musik.mp4", "m.wav")
AF = "aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo"
ff("-i", "s0.wav", "-af", PUTZEN, "s.wav")
ff("-stream_loop", "2", "-i", "m.wav", "-vn", "-af", AF, "-t", "40", "m2.wav")
ff("-i", "s.wav", "-i", "m2.wav", "-i", "klopf.wav", "-filter_complex",
   f"[0:a]{AF},adelay=100:all=1,volume=1.6,apad,atrim=0:{N / F:.3f}[a];[1:a]{AF},atrim=0:{N / F:.3f},volume=0.10,afade=t=in:d=0.3,afade=t=out:st={N / F - 1:.2f}:d=1[b];[2:a]{AF},volume=0.55,atrim=0:{N / F:.3f}[c];"
   "[a][b][c]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95:level=false[m]", "-map", "[m]", "mix.wav")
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
for a, b in [("out.mp4", f"{NAME}.mp4")] + [(x, f"promo_gross_{n}.jpg") for n, x in enumerate(B)]: api.upload_file(path_or_fileobj=a, path_in_repo=f"{ZIEL}/{b}", repo_id=REPO, repo_type="dataset"); print("OK", b, flush=True)
