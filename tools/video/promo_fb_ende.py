# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "pillow", "numpy"]
# ///
# Facebook-Schluss für ein fertiges Promo-Reel (Kev So 27.12.2026, 16:23: heute auf Facebook, Link im 1. Kommentar, „nicht den start am 4.1. erwähnen“).
# Nimmt das fertige Reel bis zur letzten Szene unverändert und baut nur den Schluss neu: gleiche Szene, Karte „Jetzt erhältlich“ (karte_fb.png), Knopf „Plan im 1. Kommentar“ (knopf_plan.png, Kev 27.12., 21:36), neuer Schlusssatz, gleiche Musik.
# env FERTIG = fertiges Reel im Datensatz · AB = Anfang der letzten Szene · SZENE = "Rohvideo im Datensatz,Start" · KARTE, KNOPF = Einsatz der Bilder · STIMME2 = Link zum Schlusssatz (nur über env) · NEU = "von,bis" darin · EIN = Einsatz im Reel · ENDE · RAW · ZIEL
import os, re, subprocess, io, wave, struct, requests, numpy as np, imageio_ffmpeg
from PIL import Image
FF = imageio_ffmpeg.get_ffmpeg_exe(); REPO = "kevrsztorm/fitmitkev-bilder"; HF = f"https://huggingface.co/datasets/{REPO}/resolve/main/"
W, H, F = 1080, 1920, 24; f = lambda t: round(t * F); G = lambda k, d=None: float(os.environ.get(k, d))
AB, KARTE, KNOPF, EIN, ENDE = G("AB"), G("KARTE"), G("KNOPF"), G("EIN"), G("ENDE"); N, NA = f(ENDE), f(AB); ZIEL = os.environ["ZIEL"]; NAME = os.path.basename(os.environ["FERTIG"])[:-4] + "-Facebook"
def ff(*a):
    r = subprocess.run([FF, "-y", "-loglevel", "error", *a], capture_output=True, text=True)
    if r.returncode: print(r.stderr); raise SystemExit(1)
def lade(u, p): r = requests.get(u, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
def bild(k): r = requests.get(f"{os.environ['RAW']}/buchkarten/promo/{k}.png", timeout=120); r.raise_for_status(); return Image.open(io.BytesIO(r.content)).convert("RGBA")
sz, ss = os.environ["SZENE"].split(","); lade(HF + os.environ["FERTIG"], "alt.mp4"); lade(HF + sz, "roh.mp4"); lade(HF + "fmkreels/Mutzen_musik.mp4", "m.wav"); lade(os.environ["STIMME2"], "s1.wav")
ff("-i", "alt.mp4", "-an", "-vf", f"fps={F},setsar=1,format=yuv420p", "-frames:v", str(NA), "-c:v", "libx264", "-preset", "veryfast", "-crf", "8", "a.mp4")
ff("-ss", ss, "-i", "roh.mp4", "-an", "-vf", f"setpts=PTS-STARTPTS,fps={F},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.4:5:5:0,setsar=1,format=yuv420p", "-frames:v", str(N - NA), "-c:v", "libx264", "-preset", "veryfast", "-crf", "8", "b.mp4")
# Ton: alter Ton bis kurz vor der Karte, danach gleiche Musik an gleicher Stelle, Klopfer der Karte, neuer Satz
AF = "aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo"; TA = KARTE - .01; D = f"{N / F:.3f}"; a, b = map(float, os.environ["NEU"].split(","))
PUTZEN = AF + ",silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,highpass=f=100:poles=2,adeclick,acompressor=threshold=-18dB:ratio=3:attack=2:release=60,afade=t=in:st=0:d=0.08"
ff("-i", "s1.wav", "-af", PUTZEN, "n.wav"); ff("-stream_loop", "2", "-i", "m.wav", "-vn", "-af", AF, "-t", "40", "m2.wav")
sr = 44100; o = np.zeros(int(N / F * sr) + sr); g = np.random.default_rng(3); t = np.arange(int(.22 * sr)) / sr
ton = np.sin(2 * np.pi * (70 * t + 1.5 * (1 - np.exp(-t * 40)))) * np.exp(-t * 26) * .75 + np.convolve(g.standard_normal(len(t)), np.ones(6) / 6, "same") * np.exp(-t * 85) * .5; j = int((KARTE + .05) * sr); o[j:j + len(t)] += ton * .6
w = wave.open("k.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(o * .5, -1, 1) * 32767).astype("<i2").tobytes()); w.close()
fc = [f"[0:a]{AF},atrim=0:{TA:.3f},asetpts=PTS-STARTPTS,afade=t=out:st={TA - .03:.3f}:d=0.03,apad=whole_dur={D}[x]",
      f"[1:a]{AF},atrim={TA - .03:.3f}:{D},asetpts=PTS-STARTPTS,volume=0.10,afade=t=in:d=0.03,adelay={round((TA - .03) * 1000)}:all=1,afade=t=out:st={N / F - 1:.2f}:d=1,apad=whole_dur={D}[m]",
      f"[2:a]{AF},volume=0.55,atrim=0:{D}[k]", f"[3:a]{AF},atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b - a - .06:.3f}:d=0.06,adelay={round(EIN * 1000)}:all=1,volume=1.6,apad=whole_dur={D}[s]",
      f"[x][m][k][s]amix=inputs=4:duration=longest:normalize=0,alimiter=limit=0.95:level=false,apad=whole_dur={D}[o]"]
ff("-i", "alt.mp4", "-i", "m2.wav", "-i", "k.wav", "-i", "n.wav", "-filter_complex", ";".join(fc), "-map", "[o]", "-t", D, "mix.wav")
ka, kn = bild("karte_fb"), bild("knopf_plan"); ka = ka.resize((round(ka.width * .9), round(ka.height * .9)), Image.LANCZOS)
def drauf(c, i):
    n = i - f(KARTE)
    if n >= 0:
        p = 1 - (1 - min(1, (n + 1) / 9)) ** 3; al = min(1, (n + 1) / 4); im = ka
        if al < 1: im = ka.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * al)))
        c.paste(im, (round(540 - im.width / 2), round(545 - 260 * (1 - p) - im.height / 2)), im)
    n = i - f(KNOPF)
    if n >= 0:
        s = .82 * [.6, .85, 1.06, 1.03, 1.0][min(n, 4)] * (1 + .028 * max(0, np.sin((n - 14) / F * 2 * np.pi * 1.1)) if n > 14 else 1); al = min(1, (n + 1) / 3)
        im = kn.resize((round(kn.width * s), round(kn.height * s)), Image.LANCZOS)
        if al < 1: im.putalpha(im.getchannel("A").point(lambda v: int(v * al)))
        c.paste(im, (round(540 - im.width / 2), round(1490 - im.height / 2)), im)
w = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(F), "-i", "-", "-i", "mix.wav", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
    "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-maxrate", "14M", "-bufsize", "20M", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", "out.mp4"], stdin=subprocess.PIPE)
TH, i = [], 0
for q, m in (("a.mp4", NA), ("b.mp4", N - NA)):
    mat = ["-vf", "scale=in_color_matrix=bt709"] if q == "a.mp4" else []
    r = subprocess.Popen([FF, "-loglevel", "error", "-i", q, *mat, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    for _ in range(m):
        z = r.stdout.read(W * H * 3); assert len(z) == W * H * 3, (q, i); c = Image.frombuffer("RGB", (W, H), z, "raw", "RGB", 0, 1).copy()
        if q == "b.mp4": drauf(c, i)
        w.stdin.write(c.tobytes())
        if i % 6 == 0 and (i >= NA - 18 or i % 24 == 0): TH.append(c.resize((324, 576), Image.LANCZOS))
        i += 1
w.stdin.close(); assert w.wait() == 0 and i == N
e = subprocess.run([FF, "-i", "out.mp4", "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr; print("\n".join(x for x in e.splitlines() if re.search("Duration|Stream|mean_volume|max_volume", x))[:900])
X = ('<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?><x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"><rdf:Description rdf:about="" xmlns:Iptc4xmpExt="http://iptc.org/std/Iptc4xmpExt/2008-02-29/">'
     '<Iptc4xmpExt:DigitalSourceType>http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia</Iptc4xmpExt:DigitalSourceType></rdf:Description></rdf:RDF></x:xmpmeta><?xpacket end="w"?>').encode()
open("out.mp4", "ab").write(struct.pack(">I", 24 + len(X)) + b"uuid" + bytes.fromhex("BE7ACFCB97A942E89C71999491E3AFAC") + X)
s = Image.new("RGB", (10 * 328, -(-len(TH) // 10) * 580), "white")
for j, im in enumerate(TH): s.paste(im, (j % 10 * 328, j // 10 * 580))
s.save("g.jpg", quality=88)
from huggingface_hub import HfApi
api = HfApi(token=os.environ["HF_TOKEN"])
for x, y in (("out.mp4", f"{NAME}.mp4"), ("g.jpg", f"{NAME}_bogen.jpg")): api.upload_file(path_or_fileobj=x, path_in_repo=f"{ZIEL}/{y}", repo_id=REPO, repo_type="dataset"); print("OK", f"{ZIEL}/{y}", flush=True)
