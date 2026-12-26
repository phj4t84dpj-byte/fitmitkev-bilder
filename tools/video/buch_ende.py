# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "pillow"]
# ///
# Buch-Ende in ein fertiges Reel einbauen (Reels zum 30-Tage-Plan „Satt durch den Januar“, zuerst K2 „Burger mit Käsefüllung“, Mi 30.12.2026;
# Kev 23./24.12.2026: Buch nur in den letzten 5 Sekunden). In den letzten Sekunden liegt eine Karte (PNG mit Alpha im Format des Videos,
# gebaut wie die Buch-Bilder: Buchseite als Seite, Kevs Foto, Hinweis auf den 1. Kommentar) über dem ruhigen Schlussbild; sie blendet weich ein.
# env JOBS = JSON [{"name": ..., "video": url, "karte": url (PNG, RGBA), "ziel": "ordner", "endung": "_buchFB",
#                   "ab": 16.3 (Startsekunde der Karte) ODER "dauer": 5.0 (so viele Sekunden vor dem Ende), "halten": 0.0}]
#   halten = Schlussbild vorher um so viele Sekunden verlängern (leichter Zoom, Ton blendet aus); 0 = aus
# Ergebnis: <ziel>/<name><endung>.mp4 und <ziel>/<name><endung>_check.jpg (5 Standbilder: kurz vor der Karte bis zum Ende). Kostet keine Credits.
import os, json, re, subprocess, requests
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); DRY = bool(os.environ.get("DRY")); REPO = "kevrsztorm/fitmitkev-bilder"; BLENDE = 0.4
api = None                                                      # DRY=1: nichts hochladen, "video" und "karte" dürfen lokale Dateien sein (Probe am eigenen Rechner)
if not DRY:
    from huggingface_hub import HfApi
    api = HfApi(token=os.environ["HF_TOKEN"])

# KI-Kennzeichnung (Kev 21.12.2026, „A klingt gut“): gleicher Code wie tools/video/ki_markieren.py (Skripte laufen einzeln als HF-Job, daher hier kopiert).
import struct as _struct
_XMP_UUID = bytes.fromhex("BE7ACFCB97A942E89C71999491E3AFAC")
_XMP = ('<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?><x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">'
        '<rdf:Description rdf:about="" xmlns:Iptc4xmpExt="http://iptc.org/std/Iptc4xmpExt/2008-02-29/" xmlns:dc="http://purl.org/dc/elements/1.1/">'
        '<Iptc4xmpExt:DigitalSourceType>http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia</Iptc4xmpExt:DigitalSourceType>'
        '<dc:creator><rdf:Seq><rdf:li>Fitmitkev</rdf:li></rdf:Seq></dc:creator>'
        '<dc:description><rdf:Alt><rdf:li xml:lang="x-default">Video mit KI erstellt</rdf:li></rdf:Alt></dc:description>'
        '</rdf:Description></rdf:RDF></x:xmpmeta><?xpacket end="w"?>').encode("utf-8")
def ki_markieren(p):
    b = open(p, "rb").read()
    if _XMP_UUID in b and b"trainedAlgorithmicMedia" in b: return False
    open(p, "ab").write(_struct.pack(">I", 8 + 16 + len(_XMP)) + b"uuid" + _XMP_UUID + _XMP); return True
def lade(u, p):
    if DRY and os.path.exists(u): open(p, "wb").write(open(u, "rb").read()); return
    r = requests.get(u, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
def info(p):
    e = subprocess.run([FF, "-i", p], capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e).groups()
    w, hh = re.search(r"Video: .*?, (\d{3,4})x(\d{3,4})", e).groups()
    return int(h) * 3600 + int(m) * 60 + float(s), int(w), int(hh), float(re.search(r"([\d.]+) fps", e).group(1)), "Audio:" in e
def ff(*a):
    r = subprocess.run([FF, "-y", "-loglevel", "error", *a], capture_output=True, text=True)
    if r.returncode: print(r.stderr); raise SystemExit(1)
def halten(p, sek):
    """Schlussbild um sek Sekunden verlängern: letztes Bild mit leichtem Zoom, Ton blendet in der letzten halben Sekunde aus (wie in folgen_einbauen.py)."""
    d, w, h, f, ton = info(p); N = max(1, round(sek * f))
    ff("-sseof", "-0.12", "-i", p, "-update", "1", "-q:v", "1", "letztes.png")
    ff("-loop", "1", "-i", "letztes.png", "-vf", f"scale={w * 4}:{h * 4}:flags=lanczos,zoompan=z='1+0.025*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s={w}x{h}:fps={f:g},format=yuv420p",
       "-frames:v", str(N), "-c:v", "libx264", "-crf", "14", "stand.mp4")
    fk = f"[0:v]fps={f:g},format=yuv420p,setsar=1[a0];[1:v]setsar=1[b0];[a0][b0]concat=n=2:v=1:a=0[v]"
    if ton:
        ff("-i", p, "-i", "stand.mp4", "-filter_complex", fk + f";[0:a]afade=t=out:st={d - 0.5:.3f}:d=0.5,apad=pad_dur={sek:.3f}[a]", "-map", "[v]", "-map", "[a]",
           "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-c:a", "aac", "-b:a", "192k", "-t", f"{d + N / f:.3f}", "v2.mp4")
    else: ff("-i", p, "-i", "stand.mp4", "-filter_complex", fk, "-map", "[v]", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "v2.mp4")
    os.replace("v2.mp4", p)
for j in json.loads(os.environ["JOBS"]):
    n = j["name"]; endung = j.get("endung", "_buch"); lade(j["video"], "v.mp4"); lade(j["karte"], "karte.png")
    from PIL import Image
    k = Image.open("karte.png"); assert k.mode == "RGBA", k.mode
    if float(j.get("halten", 0)) > 0: halten("v.mp4", float(j["halten"]))
    dv, w, h, f, ton = info("v.mp4")
    assert abs(k.size[0] / k.size[1] - w / h) < 0.01, ("Karte hat ein anderes Format als das Video", k.size, w, h)
    start = float(j["ab"]) if "ab" in j else max(0.0, dv - float(j.get("dauer", 5.0)))
    assert 0 <= start < dv - 1.0, (start, dv)
    print(n, "Dauer", dv, f"{w}x{h}", f"{f:g} fps", "Ton", ton, "| Karte ab", round(start, 2), "→", round(dv - start, 2), "s", flush=True)
    fc = (f"[1:v]scale={w}:{h}:flags=lanczos,format=rgba,fade=t=in:st={start:.3f}:d={BLENDE}:alpha=1[k];"
          f"[0:v][k]overlay=0:0:format=auto:enable='gte(t,{start:.3f})',format=yuv420p[v]")
    ff("-i", "v.mp4", "-framerate", f"{f:g}", "-loop", "1", "-t", f"{dv:.3f}", "-i", "karte.png", "-filter_complex", fc, "-map", "[v]", "-map", "0:a?",
       "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "copy", "-t", f"{dv:.3f}", "-movflags", "+faststart", "out.mp4")
    d2 = info("out.mp4")[0]
    if abs(d2 - dv) > 0.15: print("FEHLER Länge", dv, d2); raise SystemExit(1)
    ims = []
    for i, a in enumerate([start - 0.3, start + 0.2, start + BLENDE + 0.3, (start + dv) / 2, dv - 0.2]):
        ff("-ss", f"{max(0.0, a):.2f}", "-i", "out.mp4", "-frames:v", "1", "-q:v", "3", f"c{i}.jpg"); ims.append(Image.open(f"c{i}.jpg").convert("RGB"))
    sw, sh = ims[0].size; bogen = Image.new("RGB", (sw * len(ims), sh))
    for i, im in enumerate(ims): bogen.paste(im, (i * sw, 0))
    bogen.thumbnail((2500, 1440)); bogen.save("check.jpg", quality=86)
    ki_markieren("out.mp4")
    if DRY: os.replace("out.mp4", f"{n}{endung}.mp4"); os.replace("check.jpg", f"{n}{endung}_check.jpg"); print("DRY", n + endung, flush=True); continue
    api.upload_file(path_or_fileobj="out.mp4", path_in_repo=f"{j['ziel']}/{n}{endung}.mp4", repo_id=REPO, repo_type="dataset")
    api.upload_file(path_or_fileobj="check.jpg", path_in_repo=f"{j['ziel']}/{n}{endung}_check.jpg", repo_id=REPO, repo_type="dataset")
    print("OK", n + endung, flush=True)
