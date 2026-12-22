# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "pillow"]
# ///
# Tausch-Duell „normal gegen leicht“ (USA-Format, Kev 18.12.2026; erstes Reel Mi 23.12.2026 14:00): zwei Teller übereinander, Werte als Schilder an der Mittellinie.
# Eingang: fertiges Reel mit Stimme und Untertiteln (tools/testreels/fassungen.py), in dem oben immer die normale und unten die leichte Fassung steht.
# env JOBS = JSON [{"name": "TauschDuell", "video": url, "ziel": "reels2312",
#   "mitte": {"text": "Oben oder unten?", "von": 0.0, "bis": 3.2},
#   "schilder": [{"wo": "oben|unten", "text": "Mayo: 400 kcal", "von": 3.3, "bis": 6.2, "gross": false}, …]}]
#   oben = rotes Schild „NORMAL“, unten = grünes Schild „LEICHT“; "gross": Summe in großer Schrift.
# env FONT = Poppins-Bold.ttf · env DRY = 1 (nichts hochladen, "video" darf eine lokale Datei sein)
# Ergebnis: <ziel>/<name>_duell.mp4 (mit KI-Kennzeichnung) und <ziel>/<name>_duell_bogen.jpg
import os, json, re, subprocess, requests, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); DRY = bool(os.environ.get("DRY"))
RAW = os.environ.get("RAW", "https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main")
def lade(u, p):
    if os.path.exists(u): open(p, "wb").write(open(u, "rb").read()); return
    r = requests.get(u, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
if not os.path.exists("ki_markieren.py"): lade(f"{RAW}/tools/video/ki_markieren.py", "ki_markieren.py")
if not os.path.exists("font.ttf"): lade(os.environ.get("FONT", f"{RAW}/tools/fonts/Poppins-Bold.ttf"), "font.ttf")
sys.path.insert(0, os.getcwd())
from ki_markieren import ki_markieren
ROT, GRUEN, NAVY, WEISS, GELB = (193, 32, 43, 255), (46, 125, 50, 255), (18, 33, 63, 255), (255, 255, 255, 255), (255, 212, 0, 255)
def masse(p):
    e = subprocess.run([FF, "-i", p], capture_output=True, text=True).stderr
    m = re.search(r"Video:.*?(\d{3,4})x(\d{3,4})", e); h, mi, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e).groups()
    return int(m.group(1)), int(m.group(2)), int(h) * 3600 + int(mi) * 60 + float(s)
def schild(w, h, wo, text, gross):
    """Zweiteiliges Schild: links farbig NORMAL/LEICHT, rechts weiß der Wert. Sitzt direkt über bzw. unter der Mittellinie."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); farbe = ROT if wo == "oben" else GRUEN; kopf = "NORMAL" if wo == "oben" else "LEICHT"
    gr = int(w * (0.082 if gross else 0.050)); gk = int(w * (0.058 if gross else 0.044))
    while True:
        f, fk = ImageFont.truetype("font.ttf", gr), ImageFont.truetype("font.ttf", gk); pad = int(gr * 0.55)
        bk, bt = fk.getlength(kopf) + 2 * pad, f.getlength(text) + 2 * pad
        if bk + bt <= w * 0.94: break
        gr -= 1; gk = min(gk, gr)
    hh = int(gr * 1.75); x0 = int((w - bk - bt) / 2); luft = int(h * 0.008)
    y0 = int(h * 0.5) - luft - hh if wo == "oben" else int(h * 0.5) + luft
    sch = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(sch).rounded_rectangle([x0 + 3, y0 + 6, x0 + bk + bt + 3, y0 + hh + 6], hh // 3, fill=(0, 0, 0, 130))
    im = Image.alpha_composite(im, sch.filter(ImageFilter.GaussianBlur(7))); d = ImageDraw.Draw(im)
    d.rounded_rectangle([x0, y0, x0 + bk + bt, y0 + hh], hh // 3, fill=WEISS, outline=farbe, width=max(3, w // 200))
    d.rounded_rectangle([x0, y0, x0 + bk, y0 + hh], hh // 3, fill=farbe); d.rectangle([x0 + bk - hh // 3, y0, x0 + bk, y0 + hh], fill=farbe)
    my = y0 + hh / 2; d.text((x0 + bk / 2, my), kopf, font=fk, fill=WEISS, anchor="mm"); d.text((x0 + bk + bt / 2, my), text, font=f, fill=farbe if gross else NAVY, anchor="mm")
    return im
def mitte(w, h, text):
    zeilen = text.split("|"); gr = int(w * 0.095)
    while max(ImageFont.truetype("font.ttf", gr).getlength(z) for z in zeilen) > w * 0.88: gr -= 2
    f = ImageFont.truetype("font.ttf", gr); zh = int(gr * 1.2); y = h * 0.5 - zh * (len(zeilen) - 1) / 2
    sch = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ds = ImageDraw.Draw(sch)
    for i, z in enumerate(zeilen): ds.text((w / 2, y + i * zh), z, font=f, fill=(0, 0, 0, 230), stroke_width=gr // 6, stroke_fill=(0, 0, 0, 230), anchor="mm")
    im = sch.filter(ImageFilter.GaussianBlur(gr // 9)); d = ImageDraw.Draw(im)
    for i, z in enumerate(zeilen): d.text((w / 2, y + i * zh), z, font=f, fill=GELB, stroke_width=max(3, gr // 13), stroke_fill=(0, 0, 0, 255), anchor="mm")
    return im
api = None
if not DRY:
    from huggingface_hub import HfApi
    api = HfApi(token=os.environ["HF_TOKEN"])
for j in json.loads(os.environ["JOBS"]):
    n = j["name"]; lade(j["video"], "v.mp4"); w, h, dv = masse("v.mp4"); lagen = []
    if j.get("mitte"): mitte(w, h, j["mitte"]["text"]).save("l0.png"); lagen.append(("l0.png", j["mitte"]["von"], j["mitte"]["bis"]))
    for i, s in enumerate(j["schilder"], 1):
        schild(w, h, s["wo"], s["text"], s.get("gross")).save(f"l{i}.png"); lagen.append((f"l{i}.png", s["von"], dv + 1 if s.get("bis") is None else s["bis"]))
    ein, flt, vor = [], [], "[0:v]"
    for i, (p, a, b) in enumerate(lagen, 1):
        ein += ["-i", p]; flt.append(f"{vor}[{i}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[o{i}]"); vor = f"[o{i}]"
    aus = f"{n}_duell.mp4"
    r = subprocess.run([FF, "-y", "-loglevel", "error", "-i", "v.mp4", *ein, "-filter_complex", ";".join(flt), "-map", vor, "-map", "0:a", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                        "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", aus], capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); raise SystemExit(1)
    ki_markieren(aus); ims = []
    for i in range(int(dv / 0.75) + 1):
        subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{min(dv - 0.06, 0.1 + 0.75 * i):.2f}", "-i", aus, "-frames:v", "1", "-vf", "scale=300:-2", "f.jpg"], check=True); ims.append(Image.open("f.jpg").convert("RGB"))
    a, b = ims[0].size; sp = 7; S = Image.new("RGB", (a * sp, b * ((len(ims) + sp - 1) // sp)), "white")
    for i, im in enumerate(ims): S.paste(im, ((i % sp) * a, (i // sp) * b))
    S.save(f"{n}_duell_bogen.jpg", quality=87); print("FERTIG", aus, f"{dv:.2f} s", len(lagen), "Einblendungen", flush=True)
    if api:
        for p in (aus, f"{n}_duell_bogen.jpg"): api.upload_file(path_or_fileobj=p, path_in_repo=f"{j['ziel']}/{p}", repo_id="kevrsztorm/fitmitkev-bilder", repo_type="dataset")
        print("OK", n, flush=True)
