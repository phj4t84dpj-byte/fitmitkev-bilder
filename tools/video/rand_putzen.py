# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg"]
# ///
# Kleine Stelle am Bildrand in einem fertigen Reel überdecken, ohne neu zu schneiden (Sa 26.12.2026).
# Anlass: Käsefondue im Brot, Rühr-Szene: Für wenige Bilder ragt rechts eine verwischte Fingerkuppe ins Bild (Regel „Keine KI-Fehler“: keine Fingerkuppen).
# Die Stelle wird nur in den genannten Zeitfenstern mit dem gespiegelten Streifen direkt daneben überdeckt (rechter Rand: der Streifen links davon,
# linker Rand: der Streifen rechts davon). Länge, Ton, Untertitel und alle anderen Bilder bleiben gleich.
# env JOBS = JSON [{"video": url, "ziel": "ordner/Name.mp4", "stellen": [[von, bis, x0, y0, x1, y1], …]}]   (x/y in Anteilen; x1 = 1 heißt bis zum rechten Rand)
# Prüfen mit tools/testreels/grossbogen.py (Rand-Lupe "r" über dieselben Zeiten).
# Erfahrung vom ersten Einsatz: Läuft durch die Stelle eine klare Linie (Schüsselrand), sieht man in der Lupe einen Knick. Dann lieber die Szene
# mit fassungen.py neu schneiden und beschneiden (so geschehen: tools/testreels/plan2512_fondue.py). Für glatte Flächen ist dieses Skript gut.
import os, json, re, subprocess, requests
from huggingface_hub import HfApi
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); REPO = "kevrsztorm/fitmitkev-bilder"; DRY = bool(os.environ.get("DRY")); api = HfApi(token=os.environ.get("HF_TOKEN"))
for n, j in enumerate(json.loads(os.environ["JOBS"])):
    src = f"in{n}.mp4"
    if DRY: open(src, "wb").write(open(j["video"], "rb").read())
    else: open(src, "wb").write(requests.get(j["video"], timeout=300).content)
    info = subprocess.run([FF, "-i", src], capture_output=True, text=True).stderr
    W, H = map(int, re.search(r"Video:.*?(\d{3,4})x(\d{3,4})", info).groups()); fps = float(re.search(r"([\d.]+) fps", info).group(1))
    kette = []; ein = "0:v"
    for i, (von, bis, x0, y0, x1, y1) in enumerate(j["stellen"]):
        X0, X1, Y0, Y1 = round(x0 * W), round(x1 * W), round(y0 * H), round(y1 * H); bw, bh = X1 - X0, Y1 - Y0
        qx = X0 - bw if X1 >= W - 1 else X1          # Quelle: der Streifen neben der Stelle, zur Bildmitte hin
        assert bw > 0 and bh > 0 and 0 <= qx and qx + bw <= W, (X0, X1, qx)
        kette.append(f"[{ein}]split=2[a{i}][b{i}];[b{i}]crop={bw}:{bh}:{qx}:{Y0},hflip[p{i}];[a{i}][p{i}]overlay={X0}:{Y0}:enable='between(t,{von},{bis})'[v{i}]"); ein = f"v{i}"
        print(f"Stelle {i}: {von}–{bis} s, Kasten x {X0}–{X1}, y {Y0}–{Y1}, Quelle ab x {qx}")
    out = f"out{n}.mp4"
    r = subprocess.run([FF, "-y", "-i", src, "-filter_complex", ";".join(kette), "-map", f"[{ein}]", "-map", "0:a?", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p",
                        "-r", str(fps), "-c:a", "copy", "-movflags", "+faststart", out], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-1500:]
    dauer = lambda p: re.search(r"Duration: ([\d:.]+)", subprocess.run([FF, "-i", p], capture_output=True, text=True).stderr).group(1)
    print("OK", j["ziel"], W, "x", H, fps, "fps · Dauer vorher", dauer(src), "nachher", dauer(out), "·", os.path.getsize(out), "Bytes")
    if not DRY: api.upload_file(path_or_fileobj=out, path_in_repo=j["ziel"], repo_id=REPO, repo_type="dataset")
