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
#   Seit 12.12.2026: "S1", "S2", … = der n-te erkannte Schnitt. Ein Teil darf ein viertes Feld haben:
#   [start, ende, dauer_neu, [x0, y0, x1, y1]] = Ausschnitt in Anteilen von Breite/Höhe (gleiches Seitenverhältnis!),
#   der auf volle Größe vergrößert wird. Damit lassen sich Finger am Bildrand wegschneiden, ohne die Einstellung zu verlieren
#   (Beispiel Kartoffel-Ei-Auflauf: Hand am Glas oben → ["S1","S2",null,[0.12,0.24,0.88,1.0]]).
#   env DRY=1: nichts hochladen, "video" darf eine lokale Datei sein (zum Testen).
#   Seit 12.12.2026 (4. Reel am Tag, günstige 480p-Videos): Job-Feld "groesse": [720, 1280] rechnet jedes Teilstück direkt auf
#   diese Größe hoch (Lanczos, nur einmal skaliert, auch mit Ausschnitt; füllt das Format, ein Überstand von wenigen Pixeln wird
#   mittig abgeschnitten), damit Folgen-Karte und Untertitel danach so scharf sind wie bei 720p-Videos.
#   "schaerfen": 0.4 schärft das Ergebnis leicht nach (0 = aus, Standard 0.4; ohne "groesse" wird nie geschärft).
#   Einfach nur hochrechnen ohne Umschnitt: "teile": [[0, "E", null]].
# Ergebnis: ZIEL (stumm, H.264) + <Name>_bogen15.jpg (1 Standbild pro Sekunde) + <Name>_hook.jpg (6 Bilder aus den ersten 3 s).
import os, json, re, subprocess, requests, glob
from PIL import Image
from huggingface_hub import HfApi
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe(); DRY = bool(os.environ.get("DRY")); api = HfApi(token=os.environ.get("HF_TOKEN")); REPO = "kevrsztorm/fitmitkev-bilder"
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


def groesse(p):
    e = subprocess.run([FF, "-i", p], capture_output=True, text=True).stderr
    w, h = re.search(r"Video:.*?, (\d{2,5})x(\d{2,5})[ ,\[]", e).groups()
    return int(w), int(h)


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
    if DRY and not j["video"].startswith("http"):
        open("v.mp4", "wb").write(open(j["video"], "rb").read())
    else:
        r = requests.get(j["video"], timeout=300); r.raise_for_status(); open("v.mp4", "wb").write(r.content)
    dauer, fps = info("v.mp4"); cuts = schnitte("v.mp4")
    print("Dauer", dauer, "fps", fps, "Schnitte", [round(c, 2) for c in cuts], flush=True)
    if not cuts and any(isinstance(x, str) and x != "E" for t in j["teile"] for x in t[:3]):
        print("Keine Schnitte gefunden – SCHWELLE senken."); raise SystemExit(1)
    cuts = cuts or [dauer]
    wert = {"F": cuts[0], "L": cuts[-1], "E": dauer}
    wert.update({f"S{n + 1}": c for n, c in enumerate(cuts)}); W, H = groesse("v.mp4")
    z = lambda x: wert[x] if isinstance(x, str) else float(x)
    filt, namen, gesamt = [], [], 0.0; gr = j.get("groesse"); scharf = float(j.get("schaerfen", 0.4)) if gr else 0.0
    if gr:
        gw, gh = int(gr[0]) // 2 * 2, int(gr[1]) // 2 * 2
    for i, teil in enumerate(j["teile"]):
        a, b, neu = teil[:3]; box = teil[3] if len(teil) > 3 else None
        a, b = z(a), z(b); lang = b - a; ziel_lang = lang if neu is None else z(neu); f = ziel_lang / lang
        kette = f"[0:v]trim=start={a:.3f}:end={b:.3f},setpts=(PTS-STARTPTS)*{f:.4f}"
        if box:
            x0, y0, x1, y1 = box
            if abs((x1 - x0) - (y1 - y0)) > 0.01:
                print("Ausschnitt muss das Seitenverhältnis behalten:", box); raise SystemExit(1)
            cw, ch = int(W * (x1 - x0)) // 2 * 2, int(H * (y1 - y0)) // 2 * 2
            kette += f",crop={cw}:{ch}:{int(W * x0)}:{int(H * y0)}"
        if abs(f - 1) > 0.01 and GLATT:
            kette += f",minterpolate=fps={fps:g}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
        if gr:      # gleich auf die Zielgröße rechnen (nur einmal skalieren, auch bei einem Ausschnitt)
            kette += f",scale={gw}:{gh}:force_original_aspect_ratio=increase:flags=lanczos,crop={gw}:{gh}"
        elif box:
            kette += f",scale={W}:{H}:flags=lanczos"
        kette += f",fps={fps:g},setsar=1[v{i}]"
        filt.append(kette); namen.append(f"[v{i}]"); gesamt += ziel_lang
        print(f"  Teil {i}: {a:.2f}–{b:.2f} s → {ziel_lang:.2f} s (Faktor {f:.2f})" + (f", Ausschnitt {box}" if box else ""), flush=True)
    filt.append("".join(namen) + f"concat=n={len(namen)}:v=1:a=0" + ("[vc]" if scharf > 0 else "[v]"))
    if scharf > 0:
        filt.append(f"[vc]unsharp=5:5:{scharf:.2f}:5:5:0.0,setsar=1[v]")
    if gr:
        print(f"  Größe {W}x{H} → {gw}x{gh}" + (f", nachgeschärft {scharf:.2f}" if scharf > 0 else ""), flush=True)
    ff("-i", "v.mp4", "-filter_complex", ";".join(filt), "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "17",
       "-pix_fmt", "yuv420p", "-movflags", "+faststart", "out.mp4")
    d2, _ = info("out.mp4"); print("Neu", d2, "s (erwartet", round(gesamt, 2), ")", flush=True)
    ziel = j["ziel"]
    if not DRY:
        api.upload_file(path_or_fileobj="out.mp4", path_in_repo=ziel, repo_id=REPO, repo_type="dataset")
    bogen("out.mp4", "bogen.jpg", [min(d2 - 0.05, t + 0.5) for t in range(int(d2))], 400, 5)
    if not DRY:
        api.upload_file(path_or_fileobj="bogen.jpg", path_in_repo=ziel.replace(".mp4", "_bogen15.jpg"), repo_id=REPO, repo_type="dataset")
    bogen("out.mp4", "hook.jpg", [0.1, 0.6, 1.1, 1.6, 2.1, 2.6], 480, 6)
    if not DRY:
        api.upload_file(path_or_fileobj="hook.jpg", path_in_repo=ziel.replace(".mp4", "_hook.jpg"), repo_id=REPO, repo_type="dataset")
    for f in glob.glob("b*.jpg"):
        os.remove(f)
    print("OK", ziel, flush=True)
