# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "pillow"]
# ///
# Text-Hook für Probe-Reels (Kev 21.12.2026: „Du kannst auch verschiedene Text Hooks Anfangs probieren – nutz gern dafür auch die Daten von Vidiq“).
# Legt in den ersten Sekunden eine große Textzeile oben ins Reel (weiß, Poppins Bold, dunkler Schatten-Kasten),
# Untertitel unten (bei 75 % der Höhe) bleiben frei. Danach blendet der Text in 0,25 s aus. Ton bleibt unverändert.
# env FONT = URL der TTF-Schrift (tools/fonts/Poppins-Bold.ttf).
# env JOBS = JSON [{"name":..., "video":url, "text":"Zeile 1|Zeile 2 (optional)", "ziel":"ordner", "dauer":2.8, "gelb":"Wort"}]
#   "|" trennt Zeilen; "gelb" = ein Wort/eine Zahl, die gelb erscheint (z. B. "460").
# Ergebnis: <ziel>/<name>_hook.mp4 (mit KI-Kennzeichnung) und <ziel>/<name>_hook_check.jpg (Standbild bei 1 s).
import os, json, struct, subprocess, requests
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
GELB, WEISS = (255, 212, 0, 255), (255, 255, 255, 255)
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
    open(p, "ab").write(struct.pack(">I", 8 + 16 + len(_XMP)) + b"uuid" + _XMP_UUID + _XMP); return True
def lade(u, p):
    if os.path.exists(u): open(p, "wb").write(open(u, "rb").read()); return
    r = requests.get(u, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
def groesse(p):
    e = subprocess.run([FF, "-i", p], capture_output=True, text=True).stderr
    import re; m = re.search(r"Video:.*?(\d{3,4})x(\d{3,4})", e); return int(m.group(1)), int(m.group(2))
def karte(text, w, h, font, gelb=None, anteil=0.075):
    zeilen = [z.strip() for z in text.split("|") if z.strip()]
    gr = int(w * anteil)
    while True:
        f = ImageFont.truetype(font, gr)
        breiten = [f.getlength(z) for z in zeilen]
        if max(breiten) <= w * 0.86 or gr <= int(w * 0.045): break
        gr -= 2
    zh = int(gr * 1.22); y0 = int(h * 0.13)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); sch = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ds = ImageDraw.Draw(sch); d = ImageDraw.Draw(im)
    for i, z in enumerate(zeilen):
        x = (w - f.getlength(z)) / 2; y = y0 + i * zh
        ds.text((x, y), z, font=f, fill=(0, 0, 0, 230), stroke_width=max(4, gr // 9), stroke_fill=(0, 0, 0, 230))
    sch = sch.filter(ImageFilter.GaussianBlur(gr // 10))
    im = Image.alpha_composite(sch, im); d = ImageDraw.Draw(im)
    for i, z in enumerate(zeilen):
        x = (w - f.getlength(z)) / 2; y = y0 + i * zh
        for wort in z.split(" "):
            farbe = GELB if gelb and gelb.strip(".,!?") and gelb in wort else WEISS
            d.text((x, y), wort, font=f, fill=farbe, stroke_width=max(2, gr // 16), stroke_fill=(0, 0, 0, 255))
            x += f.getlength(wort + " ")
    return im
def hook(video, text, out, font, dauer=2.8, gelb=None, check=None):
    w, h = groesse(video); karte(text, w, h, font, gelb).save("hook.png")
    flt = (f"[1:v]format=rgba,fade=t=out:st={dauer - 0.25:.2f}:d=0.25:alpha=1[k];"
           f"[0:v][k]overlay=0:0:enable='between(t,0,{dauer:.2f})'[v]")
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", video, "-loop", "1", "-t", f"{dauer:.2f}", "-i", "hook.png",
                    "-filter_complex", flt, "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                    "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", out], check=True)
    ki_markieren(out)
    if check: subprocess.run([FF, "-y", "-loglevel", "error", "-ss", "1.0", "-i", out, "-frames:v", "1", "-q:v", "3", check], check=True)
def tafeln(video, liste, out, font):
    """Mehrere Texttafeln oben nacheinander (für Sammel-Reels: je Gericht Name und Kalorien). liste = [{"text": "Zeile 1|Zeile 2", "von": s, "bis": s, "gelb": "120", "anteil": 0.075}].
    Beginnt eine Tafel bei 0, steht sie ab dem ersten Bild (sonst weich eingeblendet)."""
    w, h = groesse(video); ein, flt, v = [], [], "[0:v]"
    for i, t in enumerate(liste):
        a, b = float(t["von"]), float(t["bis"]); karte(t["text"], w, h, font, t.get("gelb"), float(t.get("anteil", 0.075))).save(f"tafel{i}.png")
        ein += ["-loop", "1", "-t", f"{b:.2f}", "-i", f"tafel{i}.png"]; auf = "" if a < 0.05 else f"fade=t=in:st={a:.2f}:d=0.12:alpha=1,"
        flt.append(f"[{i + 1}:v]format=rgba,{auf}fade=t=out:st={b - 0.18:.2f}:d=0.18:alpha=1[k{i}]"); flt.append(f"{v}[k{i}]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[v{i}]"); v = f"[v{i}]"
    r = subprocess.run([FF, "-y", "-loglevel", "error", "-i", video, *ein, "-filter_complex", ";".join(flt), "-map", v, "-map", "0:a?", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                        "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", out], capture_output=True, text=True)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
    ki_markieren(out)
if __name__ == "__main__":
    from huggingface_hub import HfApi
    api = HfApi(token=os.environ.get("HF_TOKEN")); REPO = "kevrsztorm/fitmitkev-bilder"
    lade(os.environ["FONT"], "font.ttf")
    for j in json.loads(os.environ["JOBS"]):
        n = j["name"]; lade(j["video"], "v.mp4")
        hook("v.mp4", j["text"], "out.mp4", "font.ttf", float(j.get("dauer") or 2.8), j.get("gelb"), "check.jpg")
        if os.environ.get("DRY"): print("DRY", n); continue
        api.upload_file(path_or_fileobj="out.mp4", path_in_repo=f"{j['ziel']}/{n}_hook.mp4", repo_id=REPO, repo_type="dataset")
        api.upload_file(path_or_fileobj="check.jpg", path_in_repo=f"{j['ziel']}/{n}_hook_check.jpg", repo_id=REPO, repo_type="dataset")
        print("OK", n, flush=True)
