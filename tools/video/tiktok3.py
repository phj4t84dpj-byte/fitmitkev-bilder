# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "pillow"]
# ///
# TikTok „3 Rezepte in einem Video“ (Kev So 27.12.2026, 11:45: virale Reels auch für TikTok, 3 Rezepte je Video, Sa 9 und 18 Uhr, So 10 und 17 Uhr).
# Setzt drei fertige Rezept-Reels hintereinander. Oben liegt in den ersten Sekunden jedes Rezepts ein kleines Band (Thema, „Rezept 2 von 3“, „Rezept 3 von 3“); nach jedem Rezept bleibt das
# Schlussbild stehen (leichter Zoom) und darüber liegt die Zutaten-Karte, darunter läuft leise Musik. Die Karten stehen so lange, dass das Video sicher über eine Minute lang ist (env ZIEL_LAENGE, 62 s).
# env JOBS = JSON [{"name": "Reste1", "ziel": "tiktok", "teile": [{"video": url, "band": url (PNG RGBA), "karte": url (PNG RGBA)}, …3]}]
#   oder kürzer: env SETS = JSON {"silvester1": "TikTok-Silvester-Snacks"} und env RAW = https://raw.githubusercontent.com/…/<Commit>: Videos, Bänder und Karten kommen dann aus tools/tiktok/sets.json und tiktokkarten/
# env MUSIK = Musik-Datei (Standard wie fassungen.py) · env KARTE_MIN (5.0) · env ZIEL_LAENGE (62.0) · env BAND_SEK (3.0) · DRY=1: nichts hochladen, lokale Dateien erlaubt
# Ergebnis: <ziel>/<name>.mp4 (1080×1920, 24 Bilder/s, KI-Kennzeichnung) und <ziel>/<name>_bogen.jpg (18 Standbilder). Kostet keine Credits.
import os, json, re, subprocess, requests, struct as _struct
import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont
FF = imageio_ffmpeg.get_ffmpeg_exe(); DRY = bool(os.environ.get("DRY")); REPO = "kevrsztorm/fitmitkev-bilder"; W, H, FPS = 1080, 1920, 24
MUSIK = os.environ.get("MUSIK", "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/fmkreels/Mutzen_musik.mp4")
KMIN = float(os.environ.get("KARTE_MIN", "5.0")); LANG = float(os.environ.get("ZIEL_LAENGE", "62.0")); BAND = float(os.environ.get("BAND_SEK", "3.0")); PEGEL = float(os.environ.get("KARTEN_PEGEL", "0.32"))
api = None
if not DRY:
    from huggingface_hub import HfApi
    api = HfApi(token=os.environ["HF_TOKEN"])
# KI-Kennzeichnung: gleicher Code wie tools/video/ki_markieren.py und buch_ende.py (Skripte laufen einzeln als HF-Job)
_XMP_UUID = bytes.fromhex("BE7ACFCB97A942E89C71999491E3AFAC")
_XMP = ('<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?><x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">'
        '<rdf:Description rdf:about="" xmlns:Iptc4xmpExt="http://iptc.org/std/Iptc4xmpExt/2008-02-29/" xmlns:dc="http://purl.org/dc/elements/1.1/">'
        '<Iptc4xmpExt:DigitalSourceType>http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia</Iptc4xmpExt:DigitalSourceType>'
        '<dc:creator><rdf:Seq><rdf:li>Fitmitkev</rdf:li></rdf:Seq></dc:creator>'
        '<dc:description><rdf:Alt><rdf:li xml:lang="x-default">Video mit KI erstellt</rdf:li></rdf:Alt></dc:description>'
        '</rdf:Description></rdf:RDF></x:xmpmeta><?xpacket end="w"?>').encode("utf-8")
def ki_markieren(p):
    b = open(p, "rb").read()
    if _XMP_UUID in b and b"trainedAlgorithmicMedia" in b: return
    open(p, "ab").write(_struct.pack(">I", 8 + 16 + len(_XMP)) + b"uuid" + _XMP_UUID + _XMP)
def lade(u, p):
    if DRY and os.path.exists(u): open(p, "wb").write(open(u, "rb").read()); return
    r = requests.get(u, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
def ff(*a):
    r = subprocess.run([FF, "-y", "-loglevel", "error", *a], capture_output=True, text=True)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
def dauer(p, spur=None):
    e = subprocess.run([FF, "-i", p], capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e).groups(); return int(h) * 3600 + int(m) * 60 + float(s)
AF = "aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo"
lade(MUSIK, "m.audio"); LM = dauer("m.audio")
JOBS = json.loads(os.environ.get("JOBS", "[]"))
if os.environ.get("SETS"):
    RAW = os.environ["RAW"].rstrip("/"); q = requests.get(f"{RAW}/tools/tiktok/sets.json", timeout=120); q.raise_for_status(); ALLE = q.json(); DS = f"https://huggingface.co/datasets/{REPO}/resolve/main/"
    for k, n in json.loads(os.environ["SETS"]).items():
        JOBS.append({"name": n, "ziel": "tiktok", "teile": [{"video": DS + r["video"], "band": f"{RAW}/tiktokkarten/{k}_band{i}.png", "karte": f"{RAW}/tiktokkarten/{k}_karte{i}.png", "stand": {"video": DS + r["stand"][0], "t": r["stand"][1]} if r.get("stand") else None} for i, r in enumerate(ALLE[k]["rezepte"], 1)]})
for j in JOBS:
    n = j["name"]; T = j["teile"]; laengen = []
    for i, t in enumerate(T): lade(t["video"], f"v{i}.mp4"); lade(t["band"], f"b{i}.png"); lade(t["karte"], f"k{i}.png"); laengen.append(dauer(f"v{i}.mp4"))
    K = max(KMIN, (LANG - sum(laengen)) / len(T)); NK = round(K * FPS); K = NK / FPS
    print(n, "Reels", [round(x, 2) for x in laengen], "| Karte je", round(K, 2), "s | zusammen", round(sum(laengen) + K * len(T), 1), "s", flush=True)
    for i, t in enumerate(T):
        NV = int(laengen[i] * FPS - 0.5); dv = NV / FPS          # volle Bilder, Bild und Ton gleich lang
        # 1. Reel mit Band oben
        ff("-i", f"v{i}.mp4", "-framerate", str(FPS), "-loop", "1", "-t", f"{BAND + 0.3:.2f}", "-i", f"b{i}.png", "-filter_complex",
           f"[0:v]fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1[v0];[1:v]scale={W}:{H}:flags=lanczos,format=rgba,fade=t=out:st={BAND - 0.3:.2f}:d=0.3:alpha=1[b];[v0][b]overlay=0:0:format=auto:eof_action=pass,format=yuv420p,trim=end_frame={NV},setpts=PTS-STARTPTS[v]",
           "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "15", f"p{i}a.mp4")
        # 2. Schlussbild halten, leichter Zoom, Zutaten-Karte blendet ein
        if t.get("stand"): lade(t["stand"]["video"], "stand.mp4"); ff("-ss", f"{t['stand']['t']:.2f}", "-i", "stand.mp4", "-frames:v", "1", "-vf", f"scale={W}:{H}:flags=lanczos", "-q:v", "1", "letztes.png")   # anderes Standbild (z. B. aus dem Rohvideo), wenn das Gericht am Ende unter der Karte verschwindet
        else: ff("-sseof", "-0.15", "-i", f"v{i}.mp4", "-update", "1", "-vf", f"scale={W}:{H}:flags=lanczos", "-q:v", "1", "letztes.png")
        ff("-loop", "1", "-framerate", str(FPS), "-i", "letztes.png", "-loop", "1", "-framerate", str(FPS), "-t", f"{K:.3f}", "-i", f"k{i}.png", "-filter_complex",
           f"[0:v]scale={W * 3}:{H * 3}:flags=lanczos,zoompan=z='1+0.03*on/{NK}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},setsar=1[g];[1:v]scale={W}:{H}:flags=lanczos,format=rgba,fade=t=in:st=0:d=0.3:alpha=1[k];[g][k]overlay=0:0:format=auto,format=yuv420p,trim=end_frame={NK},setpts=PTS-STARTPTS[v]",
           "-map", "[v]", "-frames:v", str(NK), "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "15", f"p{i}b.mp4")
        # 3. Ton: Reel unverändert, unter der Karte leise Musik (weicher Ein- und Ausstieg)
        ff("-i", f"v{i}.mp4", "-stream_loop", "-1", "-ss", f"{(1.0 + 2.5 * i) % max(0.5, LM - K):.2f}", "-i", "m.audio", "-filter_complex",
           f"[0:a]{AF},atrim=0:{dv:.4f},asetpts=N/SR/TB,apad,atrim=0:{dv:.4f}[a];[1:a]{AF},atrim=0:{K:.4f},asetpts=N/SR/TB,volume={PEGEL},afade=t=in:d=0.5,afade=t=out:st={K - 0.6:.3f}:d=0.6,apad,atrim=0:{K:.4f}[m];[a][m]concat=n=2:v=0:a=1[o]",
           "-map", "[o]", "-ar", "44100", "-ac", "2", f"t{i}.wav")
        lv = subprocess.run([FF, "-ss", f"{dv + 1:.2f}", "-t", f"{K - 2:.2f}", "-i", f"t{i}.wav", "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
        lv = float(re.search(r"mean_volume: (-?[\d.]+) dB", lv).group(1)); print(f"  Karte {i + 1}: Musik {lv} dB", flush=True); assert lv > -45, "unter der Karte ist es still"
    N = len(T); ein = []; kette = ""
    for i in range(N): ein += ["-i", f"p{i}a.mp4", "-i", f"p{i}b.mp4", "-i", f"t{i}.wav"]
    for i in range(N): kette += f"[{3 * i}:v][{3 * i + 1}:v]concat=n=2:v=1:a=0[v{i}];"
    kette += "".join(f"[v{i}][{3 * i + 2}:a]" for i in range(N)) + f"concat=n={N}:v=1:a=1[v][a]"
    ff(*ein, "-filter_complex", kette, "-map", "[v]", "-map", "[a]", "-r", str(FPS), "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "out.mp4")
    d = dauer("out.mp4"); print("  fertig:", round(d, 2), "s", os.path.getsize("out.mp4") // 1024, "KB", flush=True)
    assert abs(d - (sum(int(x * FPS - 0.5) / FPS for x in laengen) + K * N)) < 0.4, "Länge passt nicht"
    # Bogen: je Rezept 6 Bilder (Anfang, zwei mitten im Rezept, Ende, Karte zweimal)
    zeiten = []; t0 = 0.0
    for x in laengen: dv = int(x * FPS - 0.5) / FPS; zeiten += [t0 + 0.4, t0 + dv * 0.35, t0 + dv * 0.65, t0 + dv - 0.3, t0 + dv + 0.15, t0 + dv + K - 0.4]; t0 += dv + K
    ims = []; font = ImageFont.load_default(size=24)
    for i, a in enumerate(zeiten):
        ff("-ss", f"{a:.2f}", "-i", "out.mp4", "-frames:v", "1", "-vf", "scale=360:-2", "-q:v", "3", f"c{i}.jpg"); im = Image.open(f"c{i}.jpg").convert("RGB"); z = ImageDraw.Draw(im); z.rectangle((0, 0, 92, 30), fill=(0, 0, 0)); z.text((5, 2), f"{a:.1f} s", fill=(255, 230, 0), font=font); ims.append(im)
    sw, sh = ims[0].size; bogen = Image.new("RGB", (sw * 6, sh * N))
    for i, im in enumerate(ims): bogen.paste(im, ((i % 6) * sw, (i // 6) * sh))
    bogen.save("bogen.jpg", quality=86); ki_markieren("out.mp4")
    if DRY: os.replace("out.mp4", f"{n}.mp4"); os.replace("bogen.jpg", f"{n}_bogen.jpg"); print("DRY", n, flush=True); continue
    api.upload_file(path_or_fileobj="out.mp4", path_in_repo=f"{j['ziel']}/{n}.mp4", repo_id=REPO, repo_type="dataset")
    api.upload_file(path_or_fileobj="bogen.jpg", path_in_repo=f"{j['ziel']}/{n}_bogen.jpg", repo_id=REPO, repo_type="dataset"); print("OK", n, flush=True)
