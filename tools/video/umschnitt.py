# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow", "imageio-ffmpeg"]
# ///
# Ein fertiges KI-Video neu schneiden, ohne neue Credits (stumm; Ton danach wie üblich mit reel_ton.py).
# Anlass (Fr 4.12.2026): Kokosmakronen-Reel hatte als Hook eine Hand, die eine Makrone bricht – das widerspricht Kevs Regel
# vom 2.12. („Hook ohne Hände“, claude/reel-learnings.md). Lösung: das Schlussbild (fertiges Blech, Kamerafahrt, keine Hand)
# nach vorn holen und auf die Länge des alten Hooks dehnen; die Schritte bleiben auf ihrer Zeit, der Ton passt weiter.
# env JOBS = JSON [{"video": url, "ziel": "ordner/<Name>.mp4", "teile": [[start, ende, dauer_neu], ...]}]
#   start/ende: Sekunden oder "F" (erster Schnitt im Video), "L" (letzter Schnitt), "E" (Ende).
#   dauer_neu: null (unverändert), Sekunden oder "F" (so lang wie der alte Hook).
#   Hook ohne Hände: [["L","E","F"],["F","L",null],["L","E",null]]  → Gesamtlänge bleibt gleich.
# env SCHWELLE (Schnitt-Erkennung, Standard 0.30), GLATT=0 schaltet die Zwischenbild-Berechnung beim Dehnen ab.
# Ergebnis: ZIEL (stumm, H.264) + <Name>_bogen15.jpg (1 Standbild pro Sekunde) + <Name>_hook.jpg (6 Bilder aus den ersten 3 s).
import os, json, re, subprocess, requests, glob
from PIL import Image
from huggingface_hub import HfApi
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"
SCHWELLE = float(os.environ.get("SCHWELLE", "0.30")); GLATT = os.environ.get("GLATT", "1") != "0"


def ff(*a):
    r = subprocess.run([FF, "-y", "-loglevel", "error", *a], capture_output=True, text=True)
    if r.returncode:
        print(r.stderr); raise SystemExit(1)


def info(p):
    e = subprocess.run([FF, "-i", p], capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e).groups()
    fps = float(re.search(r"([\d.]+) fps", e).group(1))
    return int(h) * 3600 + int(m) * 60 + float(s), fps


def schnitte(p):
    e = subprocess.run([FF, "-i", p, "-vf", f"select='gt(scene,{SCHWELLE})',showinfo", "-an", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    return [float(x) for x in re.findall(r"pts_time:([\d.]+)", e)]


def bogen(video, datei, zeiten, breite, spalten):
    ims = []
    for n, t in enumerate(zeiten):
        ff("-ss", f"{t:.2f}", "-i", video, "-frames:v", "1", "-vf", f"scale={breite}:-2", f"b{n}.jpg")
        ims.append(Image.open(f"b{n}.jpg").convert("RGB"))
    w, h = ims[0].size; sh = Image.new("RGB", (w * spalten, h * ((len(ims) + spalten - 1) // spalten)), "white")
    for i, im in enumerate(ims):
        sh.paste(im, ((i % spalten) * w, (i // spalten) * h))
    sh.save(datei, quality=88)


for j in json.loads(os.environ["JOBS"]):
    r = requests.get(j["video"], timeout=300); r.raise_for_status(); open("v.mp4", "wb").write(r.content)
    dauer, fps = info("v.mp4"); cuts = schnitte("v.mp4")
    print("Dauer", dauer, "fps", fps, "Schnitte", [round(c, 2) for c in cuts], flush=True)
    if not cuts:
        print("Keine Schnitte gefunden – SCHWELLE senken."); raise SystemExit(1)
    wert = {"F": cuts[0], "L": cuts[-1], "E": dauer}
    z = lambda x: wert[x] if isinstance(x, str) else float(x)
    filt, namen, gesamt = [], [], 0.0
    for i, (a, b, neu) in enumerate(j["teile"]):
        a, b = z(a), z(b); lang = b - a; ziel_lang = lang if neu is None else z(neu); f = ziel_lang / lang
        kette = f"[0:v]trim=start={a:.3f}:end={b:.3f},setpts=(PTS-STARTPTS)*{f:.4f}"
        if abs(f - 1) > 0.01 and GLATT:
            kette += f",minterpolate=fps={fps:g}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
        kette += f",fps={fps:g},setsar=1[v{i}]"
        filt.append(kette); namen.append(f"[v{i}]"); gesamt += ziel_lang
        print(f"  Teil {i}: {a:.2f}–{b:.2f} s → {ziel_lang:.2f} s (Faktor {f:.2f})", flush=True)
    filt.append("".join(namen) + f"concat=n={len(namen)}:v=1:a=0[v]")
    ff("-i", "v.mp4", "-filter_complex", ";".join(filt), "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "17",
       "-pix_fmt", "yuv420p", "-movflags", "+faststart", "out.mp4")
    d2, _ = info("out.mp4"); print("Neu", d2, "s (erwartet", round(gesamt, 2), ")", flush=True)
    ziel = j["ziel"]
    api.upload_file(path_or_fileobj="out.mp4", path_in_repo=ziel, repo_id=REPO, repo_type="dataset")
    bogen("out.mp4", "bogen.jpg", [min(d2 - 0.05, t + 0.5) for t in range(int(d2))], 400, 5)
    api.upload_file(path_or_fileobj="bogen.jpg", path_in_repo=ziel.replace(".mp4", "_bogen15.jpg"), repo_id=REPO, repo_type="dataset")
    bogen("out.mp4", "hook.jpg", [0.1, 0.6, 1.1, 1.6, 2.1, 2.6], 480, 6)
    api.upload_file(path_or_fileobj="hook.jpg", path_in_repo=ziel.replace(".mp4", "_hook.jpg"), repo_id=REPO, repo_type="dataset")
    for f in glob.glob("b*.jpg"):
        os.remove(f)
    print("OK", ziel, flush=True)
