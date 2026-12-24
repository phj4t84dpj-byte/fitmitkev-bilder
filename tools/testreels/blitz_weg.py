# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "numpy", "imageio-ffmpeg", "pillow"]
# ///
# Entfernt „Blitzer“ aus einem fertigen Reel (24.12.2026): einzelne Misch- oder Fremdbilder am Schnitt, die blitz_pruefen.py meldet.
# Jedes Blitzbild wird durch das letzte saubere Bild davor ersetzt. Länge, Ton, Untertitel und alle anderen Bilder bleiben gleich.
# Anlass: Käsespätzle-Short, bei 1,25 s ein Mischbild mit halb durchsichtigem Löffel (Regel „Keine KI-Fehler“).
# env JOBS = JSON [{"video": url, "ziel": "ordner/<Name>.mp4"}] · Ergebnis: ZIEL + <Name>_blitzweg.jpg (je Stelle 7 Bilder vorher/nachher)
# env DRY=1: nichts hochladen, "video" darf eine lokale Datei sein (zum Testen).
# Die Erkennung ist dieselbe wie in blitz_pruefen.py (nur die Bildmitte zählt, Text oben und Untertitel sind ausgeblendet).
import os, json, re, subprocess, requests, time, numpy as np, imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont
from huggingface_hub import HfApi
FF = imageio_ffmpeg.get_ffmpeg_exe(); MAX = int(os.environ.get("BILDER", "4")); REPO = "kevrsztorm/fitmitkev-bilder"; DRY = bool(os.environ.get("DRY")); api = HfApi(token=os.environ.get("HF_TOKEN"))


def finde(datei):
    x = subprocess.run([FF, "-loglevel", "error", "-i", datei, "-vf", "crop=iw:ih*0.44:0:ih*0.25,scale=90:70,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    F = np.frombuffer(x, np.uint8).reshape(-1, 70, 90).astype(np.int16); d = np.array([0.0] + [float(np.abs(a - b).mean()) for a, b in zip(F, F[1:])])
    lokal = np.array([np.median(d[max(1, i - 8):i + 9]) for i in range(len(d))]); cut = [i for i in range(1, len(d)) if d[i] > 16 and d[i] > 3.5 * lokal[i]]
    return len(F), cut, [(a, b) for a, b in zip([0] + cut, cut + [len(F)]) if 0 < b - a <= MAX]


def bild(datei, n, fps):
    subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{max(0.0, (n + 0.5) / fps):.4f}", "-i", datei, "-frames:v", "1", "-vf", "scale=240:-2", "b.png"], check=True); return Image.open("b.png").convert("RGB")


for job in json.loads(os.environ["JOBS"]):
    u = job["video"]; name = job["ziel"].split("/")[-1]
    if DRY and os.path.exists(u): open("v.mp4", "wb").write(open(u, "rb").read())
    else:
        for v in range(5):
            r = requests.get(u, timeout=300)
            if r.ok: break
            time.sleep(6 * (v + 1))
        if not r.ok: print("FEHLT", name, r.status_code, flush=True); raise SystemExit(1)
        open("v.mp4", "wb").write(r.content)
    e = subprocess.run([FF, "-i", "v.mp4"], capture_output=True, text=True).stderr; print("ffmpeg:", e.split("\n")[0][:60], flush=True)
    m = re.search(r"Video:.*?\b(\d{3,4})x(\d{3,4})\b", e); w, h = int(m.group(1)), int(m.group(2)); fps_t = re.search(r"([\d.]+) fps", e).group(1); fps = float(fps_t)
    n, cut, blitz = finde("v.mp4"); print(f"{name}: {w}x{h}, {fps_t} Bilder/s, {n} Bilder, {len(cut)} Schnitte, Blitzer: " + (", ".join(f"{a / fps:.2f} s ({b - a} Bilder, Nr. {a}–{b - 1})" for a, b in blitz) or "keine"), flush=True)
    if not blitz: print("Nichts zu tun:", name); continue
    weg = {i: a - 1 for a, b in blitz for i in range(a, b)}  # Blitzbild -> letztes sauberes Bild davor
    assert all(q >= 0 for q in weg.values()), "Blitzer am Videoanfang: von Hand lösen"
    gr = w * h * 3 // 2
    # Farb-Kennzeichnung der Quelle übernehmen (z. B. „yuv420p(tv, smpte170m/bt709/bt709, progressive)“), sonst deuten Abspieler die Farben anders
    # ffmpeg 7 nimmt Farbwerte aus dem Filter und nicht mehr aus den Ausgabe-Optionen: deshalb zusätzlich über den Filter setparams setzen.
    farbe = []; sp = []; fm = re.search(r"Video:[^\n]*?yuv420p\(([^)]*)\)", e)
    for teil in (fm.group(1).split(", ") if fm else []):
        if teil in ("tv", "pc"): farbe += ["-color_range", teil]; sp.append(f"range={teil}")
        elif teil.count("/") == 2 or teil in ("bt709", "smpte170m", "bt470bg"):
            cs, pr, tr = teil.split("/") if "/" in teil else (teil, teil, teil)
            for opt, name, wert in (("-colorspace", "colorspace", cs), ("-color_primaries", "color_primaries", pr), ("-color_trc", "color_trc", tr)):
                if wert != "unknown": farbe += [opt, wert]; sp.append(f"{name}={wert}")
    vf = (("setparams=" + ":".join(sp) + ",") if sp else "") + "setsar=1"
    print("  Farb-Kennzeichnung:", " ".join(farbe) or "keine", "· Filter:", vf, flush=True)
    lesen = subprocess.Popen([FF, "-loglevel", "error", "-i", "v.mp4", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], stdout=subprocess.PIPE)
    schreiben = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{w}x{h}", "-r", fps_t, "-i", "-", "-i", "v.mp4", "-map", "0:v", "-map", "1:a?",
                                  "-vf", vf, "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", *farbe, "-c:a", "copy", "-movflags", "+faststart", "neu.mp4"], stdin=subprocess.PIPE)
    i = 0; letzt = None; ersetzt = 0
    while True:
        b = lesen.stdout.read(gr)
        if len(b) < gr: break
        if i in weg: b = letzt; ersetzt += 1
        else: letzt = b
        schreiben.stdin.write(b); i += 1
    schreiben.stdin.close(); assert schreiben.wait() == 0 and lesen.wait() == 0, "ffmpeg-Fehler"
    assert i == n, f"Bildzahl {i} != {n}"
    n2, cut2, blitz2 = finde("neu.mp4"); print(f"  ersetzt: {ersetzt} Bilder · danach {n2} Bilder, {len(cut2)} Schnitte, Blitzer: " + (", ".join(f"{a / fps:.2f} s" for a, b in blitz2) or "keine"), flush=True)
    assert n2 == n, "Bildzahl nach dem Ersetzen anders"
    d1 = subprocess.run([FF, "-i", "v.mp4"], capture_output=True, text=True).stderr; d2 = subprocess.run([FF, "-i", "neu.mp4"], capture_output=True, text=True).stderr
    print("  Dauer vorher/nachher:", re.search(r"Duration: ([\d:.]+)", d1).group(1), re.search(r"Duration: ([\d:.]+)", d2).group(1), "· Ton:", "ja" if "Audio:" in d2 else "NEIN", flush=True)
    print("  Video vorher: ", (re.search(r"Video: ([^\n]*)", d1) or [0, "?"])[1][:110]); print("  Video nachher:", (re.search(r"Video: ([^\n]*)", d2) or [0, "?"])[1][:110], flush=True)
    f = ImageFont.load_default(size=22); zeilen = []
    for a, b in blitz:
        nn = [k for k in range(max(0, a - 2), min(n - 1, max(0, a - 2) + 7))]
        zeilen.append((f"{name} {a / fps:.2f} s vorher", [bild("v.mp4", k, fps) for k in nn])); zeilen.append((f"{name} {a / fps:.2f} s nachher", [bild("neu.mp4", k, fps) for k in nn]))
    bw, bh = zeilen[0][1][0].size; S = Image.new("RGB", (7 * bw, len(zeilen) * (bh + 30)), "white"); k = ImageDraw.Draw(S)
    for z, (t, ims) in enumerate(zeilen):
        k.text((6, z * (bh + 30) + 2), t, font=f, fill=(200, 0, 0))
        for j, im in enumerate(ims): S.paste(im, (j * bw, z * (bh + 30) + 30))
    S.save("s.jpg", quality=86); bogen = job["ziel"].rsplit(".", 1)[0] + "_blitzweg.jpg"
    if DRY: print("DRY: nichts hochgeladen", flush=True); continue
    api.upload_file(path_or_fileobj="neu.mp4", path_in_repo=job["ziel"], repo_id=REPO, repo_type="dataset")
    api.upload_file(path_or_fileobj="s.jpg", path_in_repo=bogen, repo_id=REPO, repo_type="dataset")
    print("OK", job["ziel"], "· Bogen:", bogen, S.size, flush=True)
