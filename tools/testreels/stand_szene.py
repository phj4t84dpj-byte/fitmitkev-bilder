# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow", "imageio-ffmpeg"]
# ///
# Ruhige Schluss-Szene aus EINEM Bild eines Rohvideos: langsames Heranfahren (wie foto_szene.py, nur kommt das Bild aus dem Video und alles läuft als HF-Job).
# Anlass (Do 24.12.2026, Rouladentopf): Am Schluss hebt die Gabel ein Fleischstück an, das danach wie ein steifer Bogen in der Luft hängt („Keine KI-Fehler“).
#   Das Bild kurz davor ist gut → dieses Bild stehen lassen und langsam näher heranfahren. Im Schnittplan ist das Ergebnis ein zweites Rohvideo (Zeiten + 15,0).
# env JOBS = JSON [{"video": "testreels2812/roh/Rouladentopf.mp4", "zeit": 13.33, "sek": 4.5, "von": [0, 0, 1, 1], "bis": [0.09, 0.14, 0.91, 0.96],
#                   "ziel": "testreels2812/roh/Rouladentopf_stand.mp4"}]
#   zeit = Stelle im Rohvideo · sek = Länge der neuen Szene · von/bis = Ausschnitt am Anfang und am Ende in Anteilen [x0, y0, x1, y1] (Breite und Höhe gleich groß wählen, dann bleibt 9:16)
# Ergebnis: <ziel> (720 × 1280, 24 Bilder/s, ohne Ton) und <ziel ohne .mp4>_stand.jpg (erstes, mittleres und letztes Bild zur Kontrolle)
import os, json, subprocess, requests
from PIL import Image
from huggingface_hub import HfApi
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"; W, H, FPS = 720, 1280, 24
for j in json.loads(os.environ["JOBS"]):
    r = requests.get(f"https://huggingface.co/datasets/{REPO}/resolve/main/{j['video']}", timeout=300); r.raise_for_status(); open("v.mp4", "wb").write(r.content)
    subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{j['zeit']:.3f}", "-i", "v.mp4", "-frames:v", "1", "bild.png"], check=True)
    im = Image.open("bild.png").convert("RGB"); a, b = j.get("von", [0, 0, 1, 1]), j["bis"]; N = round(j["sek"] * FPS)
    for box in (a, b): assert abs((box[2] - box[0]) - (box[3] - box[1])) < 0.005 and min(box) >= 0 and max(box) <= 1, box
    p = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "aus.mp4"], stdin=subprocess.PIPE)
    probe = []
    for i in range(N):
        t = i / (N - 1); t = t * t * (3 - 2 * t)                                   # weich anfahren und abbremsen
        x0, y0, x1, y1 = [a[k] + (b[k] - a[k]) * t for k in range(4)]
        f = im.resize((W, H), Image.LANCZOS, box=(x0 * im.width, y0 * im.height, x1 * im.width, y1 * im.height))
        p.stdin.write(f.tobytes())
        if i in (0, N // 2, N - 1): probe.append(f.resize((360, 640)))
    p.stdin.close(); assert p.wait() == 0
    s = Image.new("RGB", (360 * 3, 640)); [s.paste(f, (360 * k, 0)) for k, f in enumerate(probe)]; s.save("probe.jpg", quality=88)
    api.upload_file(path_or_fileobj="aus.mp4", path_in_repo=j["ziel"], repo_id=REPO, repo_type="dataset")
    api.upload_file(path_or_fileobj="probe.jpg", path_in_repo=j["ziel"].replace(".mp4", "_stand.jpg"), repo_id=REPO, repo_type="dataset")
    print("OK", j["ziel"], N, "Bilder", round(N / FPS, 2), "s", im.size, flush=True)
