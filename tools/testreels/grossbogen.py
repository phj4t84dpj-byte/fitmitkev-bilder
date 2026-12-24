# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "pillow", "imageio-ffmpeg"]
# ///
# Große Prüfbögen (7 Bilder je Zeile, 368 px breit), um KI-Fehler zu finden: fehlende Gefäßwände, schwebende Stücke, falsche Hände, Schrift.
# (Kev 23.12.2026: Bei der Pingui-Bowl fehlte ein Stück der Schale; auf den kleinen Streifen war das nicht aufgefallen.)
# env VIDEOS = JSON [["Name", Link], …] · env ZIEL = Ordner im Datensatz · env TAKT = Abstand in Sekunden (0.7) · Ergebnis <ZIEL>/<Name>_gross.jpg
# env BREIT = 720: volle Bildbreite, wenn man eine Stelle ganz genau sehen muss
# Lupe: ["Name", Link, [[von, bis], …]] zeigt nur diese Abschnitte, dafür Bild für Bild (env LUPE = Abstand, 0.0834 = jedes zweite Bild bei 24 fps), 10 je Zeile, 250 px breit → <ZIEL>/<Name>_lupe.jpg
# Rand-Lupe: ["Name", Link, [[von, bis], …], "o"] zeigt von jedem Bild nur das obere Drittel (500 px breit, 5 je Zeile), "r" nur die rechten 42 % (250 px breit, 10 je Zeile).
#   So sieht man Fingerkuppen und gehaltene Gefäße am Bildrand groß genug; bis 40 Bilder ("o") oder 20 Bilder ("r") passen auf einen Bogen, den man noch in voller Größe ansehen kann.
#   → <ZIEL>/<Name>_lupe.jpg (den Rand in den Namen schreiben, z. B. "Frikassee_o")
import os, json, re, subprocess, requests, time
from PIL import Image, ImageDraw, ImageFont
from huggingface_hub import HfApi
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"]); T = float(os.environ.get("TAKT", "0.7")); font = ImageFont.load_default(size=26)
LUPE = float(os.environ.get("LUPE", "0.0834"))
for name, link, *rest in json.loads(os.environ["VIDEOS"]):
    for v in range(5):
        r = requests.get(link, timeout=300)
        if r.ok: break
        time.sleep(6 * (v + 1))
    r.raise_for_status(); open("v.mp4", "wb").write(r.content)
    e = subprocess.run([FF, "-i", "v.mp4"], capture_output=True, text=True).stderr; h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e).groups(); d = int(h) * 3600 + int(m) * 60 + float(s)
    B, SP, art = (250, 10, "lupe") if rest else (368, 7, "gross"); ims, zeiten = [], []
    if os.environ.get("BREIT"): B = int(os.environ["BREIT"]); SP = max(1, 2600 // B)
    rand = rest[1] if len(rest) > 1 else None; vf = "scale={B}:-2"
    if rand == "o": B, SP, vf = 500, 5, "crop=iw:ih*0.34:0:0,scale={B}:-2"
    elif rand == "r": B, SP, vf = 250, 10, "crop=iw*0.42:ih:iw*0.58:0,scale={B}:-2"
    if rest:
        for von, bis in rest[0]:
            t = von
            while t < min(bis, d - 0.03): zeiten.append(t); t += LUPE
    else:
        t = 0.15
        while t < d - 0.03: zeiten.append(t); t += T
    for t in zeiten:
        subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", "v.mp4", "-frames:v", "1", "-vf", vf.format(B=B), "f.png"], check=True)
        im = Image.open("f.png").convert("RGB"); k = ImageDraw.Draw(im); k.rectangle([0, 0, 78, 32], fill=(0, 0, 0)); k.text((5, 1), f"{t:.2f}", font=font, fill=(255, 230, 0)); ims.append(im)
    a, b = ims[0].size; S = Image.new("RGB", (a * SP, b * ((len(ims) + SP - 1) // SP)), "white")
    for i, im in enumerate(ims): S.paste(im, ((i % SP) * a, (i // SP) * b))
    S.save("g.jpg", quality=84)
    for v in range(5):
        try: api.upload_file(path_or_fileobj="g.jpg", path_in_repo=f"{os.environ['ZIEL']}/{name}_{art}.jpg", repo_id="kevrsztorm/fitmitkev-bilder", repo_type="dataset"); break
        except Exception as f:
            if v == 4: raise
            time.sleep(8 * (v + 1))
    print("OK", name, f"{d:.2f} s", len(ims), "Bilder", flush=True)
