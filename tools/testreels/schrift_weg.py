# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "numpy", "opencv-python-headless"]
# ///
# Erfundene Marken-Schrift auf Geräten aus einem KI-Rohvideo entfernen (Kevs Regel: kein Markenschriftzug), ohne neue Credits.
# Der Schriftzug wird entlang seiner eigenen Richtung verwischt (wie gebürstetes Metall), nur in einem schmalen, weichen Band.
# env SCHRIFT = JSON [{"video": "testreels2212/roh/KlossWaffeln.mp4", "ziel": "testreels2212/roh/KlossWaffeln_rein.mp4", "von": 7.13, "bis": 8.77,
#   "spur": [[t, x_links, y_links, x_rechts, y_rechts], …], "dicke": 0.0055, "laenge": 95}]   (x/y in Anteilen, dazwischen wird gerechnet)
# Anlass Di 22.12.2026: Waffeleisen mit eingeprägtem Fantasie-Schriftzug auf dem Deckel (Muse). Prüfen mit tools/testreels/lupe.py.
import os, json, re, subprocess, requests, numpy as np, cv2, imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); REPO = "kevrsztorm/fitmitkev-bilder"; DRY = bool(os.environ.get("DRY"))
def richtung(L, grad):
    k = np.zeros((L, L), np.float32); c = L // 2; d = np.array([np.cos(np.radians(grad)), np.sin(np.radians(grad))]) * c
    cv2.line(k, tuple(int(round(v)) for v in (c - d[0], c - d[1])), tuple(int(round(v)) for v in (c + d[0], c + d[1])), 1.0, 1, cv2.LINE_AA); return k / k.sum()
for j in json.loads(os.environ["SCHRIFT"]):
    if DRY: open("v.mp4", "wb").write(open(j["video"], "rb").read())
    else:
        r = requests.get(f"https://huggingface.co/datasets/{REPO}/resolve/main/{j['video']}", timeout=300); r.raise_for_status(); open("v.mp4", "wb").write(r.content)
    e = subprocess.run([FF, "-i", "v.mp4"], capture_output=True, text=True).stderr
    W, H = map(int, re.search(r"Video:.*?, (\d{2,5})x(\d{2,5})", e).groups()); fps = float(re.search(r"([\d.]+) fps", e).group(1))
    roh = subprocess.Popen([FF, "-loglevel", "error", "-i", "v.mp4", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    aus = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", f"{fps:g}", "-i", "-", "-i", "v.mp4",
                            "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-preset", "medium", "-crf", "12", "-pix_fmt", "yuv420p", "-c:a", "copy", "out.mp4"], stdin=subprocess.PIPE)
    S = np.array(j["spur"], float); n = 0; bearbeitet = 0
    while True:
        b = roh.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        im = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy(); t = n / fps
        if j["von"] <= t <= j["bis"]:
            xl, yl, xr, yr = (float(np.interp(t, S[:, 0], S[:, k])) for k in range(1, 5)); xl, xr, yl, yr = xl * W, xr * W, yl * H, yr * H
            grad = float(np.degrees(np.arctan2(yr - yl, xr - xl))); L = int(j.get("laenge", 95)) | 1; d = j.get("dicke", 0.0055) * H
            x0, x1 = max(0, int(xl - L)), min(W, int(xr + L)); y0, y1 = max(0, int(min(yl, yr) - 40)), min(H, int(max(yl, yr) + 40)); teil = im[y0:y1, x0:x1]
            glatt = cv2.filter2D(teil, -1, richtung(L, grad), borderType=cv2.BORDER_REFLECT)
            glatt = cv2.GaussianBlur(glatt, (0, 0), 1.0)
            m = np.zeros(teil.shape[:2], np.float32); p = np.array([[xl - x0, yl - d - y0], [xr - x0, yr - d - y0], [xr - x0, yr + d - y0], [xl - x0, yl + d - y0]])
            cv2.fillPoly(m, [np.round(p * 16).astype(np.int32)], 1.0, cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), 2.2)[..., None]
            korn = np.random.default_rng(n).normal(0, 1.2, teil.shape[:2])[..., None]          # etwas Bildrauschen, sonst wirkt das Band zu glatt
            im[y0:y1, x0:x1] = np.clip(teil * (1 - m) + (glatt + korn) * m, 0, 255).astype(np.uint8); bearbeitet += 1
        aus.stdin.write(im.tobytes()); n += 1
    aus.stdin.close(); aus.wait(); roh.wait(); print(f"{j['ziel']}: {n} Bilder, {bearbeitet} bearbeitet, {W}x{H}, {fps:g} fps", flush=True)
    if not DRY:
        from huggingface_hub import HfApi
        HfApi(token=os.environ["HF_TOKEN"]).upload_file(path_or_fileobj="out.mp4", path_in_repo=j["ziel"], repo_id=REPO, repo_type="dataset"); print("OK", flush=True)
