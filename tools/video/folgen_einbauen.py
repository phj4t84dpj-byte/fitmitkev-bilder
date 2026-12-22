# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "pillow"]
# ///
# Folgen-Ende in fertige Reels einbauen (Kev 30.11.2026, 21:32): die letzten 3 Sekunden bekommen die Karte
# „Folge für mehr Rezepte“ mit Seitenname und blauem Folgen-Knopf (aus tools/video/folgen_ende.py, Ordner folgen/).
# env JOBS = JSON [{"name":..., "video":url, "seite":"Fitmitkev|Kuchenherz|Heissluftheld|OmasKochtopf", "ziel":"ordner"}]
# env ENDE = Basis-URL des Ordners folgen/ (raw GitHub mit Commit).
# Kev 2.12.: Klick-Ton (folgen/klick.wav) genau beim Tipp auf „Folgen“ (1,25 s nach Kartenstart). env KLICK=0 schaltet ihn ab.
# Seite „FitmitkevFB“/„FitmitkevFB_hoch“ (Kev 22.12.2026, 12:05 „Go“): am Ende steht zusätzlich „Rezept im 1. Kommentar“ (tools/video/folgen_rezeptzeile.py).
# Damit der letzte Untertitel vorher weg ist, bleibt das Schlussbild 0,8 s länger stehen (leichter Zoom, Ton blendet aus); je Job mit "halten": Sekunden änderbar, 0 = aus.
# Ergebnis: <ziel>/<name>_folgen.mp4 und <ziel>/<name>_folgen_check.jpg (3 Standbilder aus den letzten 3 s).
import os, json, re, subprocess, requests
from huggingface_hub import HfApi
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"
ENDE = os.environ["ENDE"].rstrip("/"); LANG = 3.0

# KI-Kennzeichnung (Kev 21.12.2026, „A klingt gut“): IPTC DigitalSourceType als XMP-Box ans fertige Video hängen, wie in den Rezeptbildern.
# Gleicher Code wie tools/video/ki_markieren.py (Skripte laufen einzeln als HF-Job, daher hier kopiert).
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
def lade(u, p): r = requests.get(u, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
def info(p):
    e = subprocess.run([FF, "-i", p], capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e).groups()
    w, hh = re.search(r"Video: .*?, (\d{3,4})x(\d{3,4})", e).groups()
    return int(h) * 3600 + int(m) * 60 + float(s), int(w), int(hh)
def ff(*a):
    r = subprocess.run([FF, "-y", "-loglevel", "error", *a], capture_output=True, text=True)
    if r.returncode: print(r.stderr); raise SystemExit(1)
geladen = {}
KLICK = os.environ.get("KLICK", "1") != "0"; TAP = 1.25
if KLICK: lade(f"{ENDE}/klick.wav", "klick.wav")
def hat_ton(p): return "Audio:" in subprocess.run([FF, "-i", p], capture_output=True, text=True).stderr
def bilder_je_s(p):
    e = subprocess.run([FF, "-i", p], capture_output=True, text=True).stderr; return float(re.search(r"([\d.]+) fps", e).group(1))
def halten(p, sek):
    """Schlussbild um sek Sekunden verlängern: letztes Bild mit leichtem Zoom, Ton blendet in der letzten halben Sekunde aus."""
    d, w, h = info(p); f = bilder_je_s(p); N = max(1, round(sek * f))
    ff("-sseof", "-0.12", "-i", p, "-update", "1", "-q:v", "1", "letztes.png")
    ff("-loop", "1", "-i", "letztes.png", "-vf", f"scale={w * 4}:{h * 4}:flags=lanczos,zoompan=z='1+0.025*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s={w}x{h}:fps={f:g},format=yuv420p",
       "-frames:v", str(N), "-c:v", "libx264", "-crf", "14", "stand.mp4")
    fk = f"[0:v]fps={f:g},format=yuv420p,setsar=1[a0];[1:v]setsar=1[b0];[a0][b0]concat=n=2:v=1:a=0[v]"
    if hat_ton(p):
        ff("-i", p, "-i", "stand.mp4", "-filter_complex", fk + f";[0:a]afade=t=out:st={d - 0.5:.3f}:d=0.5,apad=pad_dur={sek:.3f}[a]", "-map", "[v]", "-map", "[a]",
           "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-c:a", "aac", "-b:a", "192k", "-t", f"{d + N / f:.3f}", "v2.mp4")
    else: ff("-i", p, "-i", "stand.mp4", "-filter_complex", fk, "-map", "[v]", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "v2.mp4")
    os.replace("v2.mp4", p)
for j in json.loads(os.environ["JOBS"]):
    n = j["name"]; lade(j["video"], "v.mp4")
    s = j["seite"]; fb = s.startswith("FitmitkevFB"); hs = float(j.get("halten", 0.8 if fb else 0))
    if hs > 0: halten("v.mp4", hs)
    if s not in geladen: lade(f"{ENDE}/{s}_folgen.mov", f"{s}.mov"); geladen[s] = 1
    dv, w, h = info("v.mp4"); start = max(0.0, dv - LANG); print(n, dv, w, h, "Start", round(start, 2), flush=True)
    fc = (f"[1:v]scale={w}:{h}:flags=lanczos,format=rgba,setpts=PTS-STARTPTS+{start:.3f}/TB[o];"
          f"[0:v][o]overlay=0:0:eof_action=pass:format=auto,format=yuv420p[v]")
    if KLICK:
        ms = int((start + TAP) * 1000)
        if hat_ton("v.mp4"):
            fc += f";[2:a]volume=0.9,adelay={ms}|{ms}[k];[0:a][k]amix=inputs=2:duration=first:normalize=0[a]"
        else:
            fc += f";[2:a]volume=0.9,adelay={ms}|{ms},apad[a]"
        ff("-i", "v.mp4", "-i", f"{s}.mov", "-i", "klick.wav", "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264",
           "-preset", "medium", "-crf", "18", "-c:a", "aac", "-b:a", "160k", "-t", f"{dv:.3f}", "-movflags", "+faststart", "out.mp4")
    else:
        ff("-i", "v.mp4", "-i", f"{s}.mov", "-filter_complex", fc, "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "medium",
           "-crf", "18", "-c:a", "copy", "-t", f"{dv:.3f}", "-movflags", "+faststart", "out.mp4")
    d2, _, _ = info("out.mp4")
    if abs(d2 - dv) > 0.15: print("FEHLER Länge", dv, d2); raise SystemExit(1)
    from PIL import Image
    ims = []
    zeiten = [dv - 2.6, dv - 1.75, dv - 1.6, dv - 1.2, dv - 0.2] if fb else [dv - 2.6, dv - 1.6, dv - 0.3]
    for i, a in enumerate(zeiten):
        ff("-ss", f"{a:.2f}", "-i", "out.mp4", "-frames:v", "1", "-q:v", "3", f"c{i}.jpg"); ims.append(Image.open(f"c{i}.jpg").convert("RGB"))
    sw, sh = ims[0].size; bogen = Image.new("RGB", (sw * len(ims), sh))
    for i, im in enumerate(ims): bogen.paste(im, (i * sw, 0))
    bogen.thumbnail((2000 if fb else 1440, 1440)); bogen.save("check.jpg", quality=85)
    ki_markieren("out.mp4")
    api.upload_file(path_or_fileobj="out.mp4", path_in_repo=f"{j['ziel']}/{n}_folgen.mp4", repo_id=REPO, repo_type="dataset")
    api.upload_file(path_or_fileobj="check.jpg", path_in_repo=f"{j['ziel']}/{n}_folgen_check.jpg", repo_id=REPO, repo_type="dataset")
    print("OK", n, flush=True)
