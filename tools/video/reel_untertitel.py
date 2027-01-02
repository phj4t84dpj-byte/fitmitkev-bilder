# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "pillow", "numpy", "num2words",
#                 "torch==2.5.1", "torchaudio==2.5.1"]
# [[tool.uv.index]]
# name = "pytorch-cpu"
# url = "https://download.pytorch.org/whl/cpu"
# explicit = true
# [tool.uv.sources]
# torch = { index = "pytorch-cpu" }
# torchaudio = { index = "pytorch-cpu" }
# ///
# Untertitel fest ins Reel schreiben (groß, mittig, 2–3 Wörter auf einmal).
# Wortlaut kommt aus dem Sprechertext, die Zeiten aus einer erzwungenen Ausrichtung (torchaudio MMS_FA)
# auf der reinen Sprachaufnahme ("voice", ohne Musik) – Whisper-Zeiten waren zu ungenau.
# Mit "voice" wird umgerechnet wie in reel_ton.py: Video-Zeit = 0,3 s + Stimm-Zeit / Tempo.
# env JOBS = JSON [{"name":..., "video":url, "voice":url|null, "text":"Sprechertext mit Ziffern", "ziel":"ordner"}]
# env FONT = URL einer TTF-Schrift. Ergebnis: <ziel>/<name>_untertitel.mp4 und <ziel>/<name>_untertitel_check.jpg (4 Standbilder).
# Stil (env, je Job mit "groesse"/"hoehe"/"gelb" überschreibbar):
#   GROESSE = Schriftgröße als Anteil der Videobreite (Standard 0.088 = groß wie beim Döner-Reel)
#   HOEHE   = Mitte der Untertitel als Anteil der Videohöhe (Standard 0.60)
#   GELB    = "zahlen" (Standard: jede Zahl gelb) oder "kalorien" (nur die Zahl direkt vor „Kalorien“/„kcal“)
# Untertitel-Test ab Mo 7.12.2026 (claude/reel-learnings.md): GROESSE 0.068, HOEHE 0.75, GELB kalorien.
# Unterkante unter 80 % der Höhe halten: darunter liegen bei Facebook und Instagram Name und Beitragstext.
import os, re, json, subprocess, difflib, requests
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
GELB, WEISS = (255, 212, 0), (255, 255, 255)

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


def lade(u, p):
    open(p, "wb").write(requests.get(u, timeout=300).content)


def ff(*a):
    r = subprocess.run([FF, "-y", "-loglevel", "error", *a], capture_output=True, text=True)
    if r.returncode:
        print(r.stderr); raise SystemExit(1)


def norm(w):
    return re.sub(r"[^0-9a-zäöüß]", "", w.lower())


def stuecke(text):
    """Text in Anzeige-Stücke teilen: höchstens 3 Wörter / ca. 18 Zeichen, Schnitt nach Satzzeichen."""
    roh = text.split(); toks, strich = [], set()
    for t in roh:
        if norm(t):
            toks.append(t)
        elif toks:
            strich.add(len(toks) - 1)  # Gedankenstrich: nach dem Wort davor schneiden
    out, cur = [], []
    for i, t in enumerate(toks):
        cur.append(i)
        laenge = len(" ".join(toks[j] for j in cur))
        ende = re.search(r"[.,!?:]$", t) or i in strich
        nxt = len(toks[i + 1]) if i + 1 < len(toks) else 0
        # kurzes Satzende noch mitnehmen („ab in den Ofen.“ statt „ab in den | Ofen.“)
        satzende_naechstes = i + 1 < len(toks) and (re.search(r"[.,!?:]$", toks[i + 1]) or (i + 1) in strich)
        if not ende and satzende_naechstes and len(cur) < 4 and laenge + 1 + nxt <= 21:
            continue
        if ende or len(cur) >= 3 or laenge + 1 + nxt > 18:
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return toks, out


def zeiten(toks, words, dauer):
    """Jedem Sprechertext-Wort eine Startzeit geben (Abgleich mit Whisper, Lücken interpolieren)."""
    a = [norm(t) for t in toks]; b = [norm(w["w"]) for w in words]
    st = [None] * len(toks)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            st[blk.a + k] = words[blk.b + k]["s"]
    if not words:
        words = [{"s": 0.3, "e": dauer - 0.8}]
    known = [(i, s) for i, s in enumerate(st) if s is not None]
    if not known:
        t0, t1 = words[0]["s"], words[-1]["e"]
        return [t0 + (t1 - t0) * i / len(toks) for i in range(len(toks))], t1
    for i in range(len(toks)):
        if st[i] is None:
            prev = max([k for k in known if k[0] < i], default=None)
            nxt = min([k for k in known if k[0] > i], default=None)
            if prev and nxt:
                st[i] = prev[1] + (nxt[1] - prev[1]) * (i - prev[0]) / (nxt[0] - prev[0])
            elif prev:
                st[i] = prev[1] + 0.35 * (i - prev[0])
            else:
                st[i] = max(0.0, nxt[1] - 0.35 * (nxt[0] - i))
    return st, words[-1]["e"]


def gesprochen(t):
    """Wort so schreiben, wie es gesprochen wird, nur a–z (für das Ausrichtungs-Wörterbuch)."""
    from num2words import num2words
    t = re.sub(r"\d+", lambda m: num2words(int(m.group()), lang="de"), t.lower())
    for a, b in (("ä", "a"), ("ö", "o"), ("ü", "u"), ("ß", "ss")):
        t = t.replace(a, b)
    return re.sub(r"[^a-z]", "", t)


def ausrichten(text, pfad, dauer_video=None):
    """Startzeit jedes Sprechertext-Worts per MMS_FA. Bei reiner Sprachaufnahme auf Video-Zeit umrechnen."""
    import numpy as np, torch, torchaudio
    roh = subprocess.run([FF, "-loglevel", "error", "-i", pfad, "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True).stdout
    wav = torch.from_numpy(np.frombuffer(roh, dtype=np.float32).copy())[None]
    toks = [t for t in text.split() if norm(t)]
    gw = [gesprochen(t) for t in toks]
    b = torchaudio.pipelines.MMS_FA
    model = b.get_model(with_star=False)
    with torch.inference_mode():
        em, _ = model(wav)
    spans = b.get_aligner()(em[0], b.get_tokenizer()(gw))
    r = wav.size(1) / em.size(1) / 16000
    words = [{"w": t, "s": sp[0].start * r, "e": sp[-1].end * r} for t, sp in zip(toks, spans)]
    if dauer_video:
        ds = wav.size(1) / 16000; tempo = max(1.0, ds / (dauer_video - 0.8))
        print("Stimme", round(ds, 2), "s, Tempo", round(tempo, 3), flush=True)
        words = [{"w": w["w"], "s": 0.3 + w["s"] / tempo, "e": 0.3 + w["e"] / tempo} for w in words]
    return words


def bild(woerter, pfad, W, font, gelb=None):
    """Ein Stück als transparentes PNG (weiß mit schwarzem Rand, gelbe Wörter laut gelb), bei Bedarf zweizeilig."""
    if gelb is None:
        gelb = [bool(re.search(r"\d", w)) for w in woerter]
    zeilen, cur = [], []
    for w in zip(woerter, gelb):
        test = " ".join([c[0] for c in cur] + [w[0]])
        if cur and font.getlength(test) * 1.04 > W * 0.9:
            zeilen.append(cur); cur = [w]
        else:
            cur.append(w)
    zeilen.append(cur)
    breit = max(sum(font.getlength(w) for w, _ in z) + font.getlength(" ") * 1.6 * (len(z) - 1) for z in zeilen)
    if breit > W * 0.92:      # ein einzelnes sehr langes Wort (z. B. „Aprikosen-Streusel-Schnitten"): Schrift nur für dieses Stück kleiner, nichts abgeschnitten
        font = font.font_variant(size=int(font.size * W * 0.92 / breit))
    lh = int(font.size * 1.18)
    img = Image.new("RGBA", (W, lh * len(zeilen) + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    for zi, z in enumerate(zeilen):
        breite = sum(font.getlength(w) for w, _ in z) + font.getlength(" ") * 1.6 * (len(z) - 1); x = (W - breite) / 2; y = 20 + zi * lh
        for w, g in z:
            farbe = GELB if g else WEISS
            d.text((x, y), w, font=font, fill=farbe, stroke_width=max(4, font.size // 9), stroke_fill=(0, 0, 0))
            x += font.getlength(w) + font.getlength(" ") * 1.6
    img.save(pfad)
    return img.size[1]


def gelbe(toks, modus):
    """Welche Wörter gelb werden: alle Zahlen oder nur die Zahl direkt vor „Kalorien“/„kcal“."""
    out = []
    for i, t in enumerate(toks):
        zahl = bool(re.search(r"\d", t))
        if modus == "kalorien":
            zahl = zahl and i + 1 < len(toks) and norm(toks[i + 1]).startswith(("kalorien", "kcal"))
        out.append(zahl)
    return out


def untertitel(video, text, aus, words=None, fontpfad="font.ttf", stimme=None, groesse=0.088, hoehe_anteil=0.60, gelb="zahlen", check=None, ab=0):
    info = subprocess.run([FF, "-i", video], capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", info).groups(); dauer = int(h) * 3600 + int(m) * 60 + float(s)
    W, H = map(int, re.search(r", (\d{3,4})x(\d{3,4})", info).groups())
    if words is None:
        words = ausrichten(text, stimme or video, dauer if stimme else None)
    print("Wörter:", " ".join(f"{w['w']}@{w['s']:.2f}" for w in words), flush=True)
    toks, teile = stuecke(text); teile = [x for x in teile if x[0] >= ab]      # ab = erst ab diesem Wort zeigen (Airfryer-Reihe: davor steht der Titel)
    st, letzt = zeiten(toks, words, dauer)
    font = ImageFont.truetype(fontpfad, int(W * groesse)); farben = gelbe(toks, gelb)
    print(f"Stil: Schrift {font.size} px, Mitte bei {hoehe_anteil:.0%}, gelb = {gelb}", flush=True)
    eingaben, filt, vor, proben = [], [], "[0:v]", []
    for k, idx in enumerate(teile):
        a = st[idx[0]]
        b = st[teile[k + 1][0]] if k + 1 < len(teile) else min(dauer - 0.05, letzt + 0.6)
        b = max(b, a + 0.35)
        hoehe = bild([toks[i] for i in idx], f"u{k}.png", W, font, [farben[i] for i in idx])
        y = int(H * hoehe_anteil - hoehe / 2)
        proben.append(((a + b) / 2, any(farben[i] for i in idx)))
        print(f"  {a:5.2f}–{b:5.2f}  {' '.join(toks[i] for i in idx)}", flush=True)
        eingaben += ["-i", f"u{k}.png"]
        nach = f"[v{k}]"
        filt.append(f"{vor}[{k + 1}:v]overlay=0:{y}:enable='between(t,{a:.2f},{b - 0.01:.2f})'{nach}")
        vor = nach
    ff("-i", video, *eingaben, "-filter_complex", ";".join(filt), "-map", vor, "-map", "0:a",
       "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "copy",
       "-movflags", "+faststart", aus)
    if check and proben:
        # Prüfbogen: erstes Stück, eines aus der Mitte, das mit der gelben Zahl (sonst vorletztes), letztes
        gelbes = [t for t, g in proben if g]
        zeitpunkte = [proben[0][0], proben[len(proben) // 3][0], proben[2 * len(proben) // 3][0], (gelbes[-1] if gelbes else proben[-1][0])]
        zeitpunkte = sorted(set(zeitpunkte))
        ims = []
        for n, t in enumerate(zeitpunkte):
            ff("-ss", f"{t:.2f}", "-i", aus, "-frames:v", "1", "-vf", "scale=540:-2", f"c{n}.jpg")
            ims.append(Image.open(f"c{n}.jpg").convert("RGB"))
        w, h = ims[0].size; bogen = Image.new("RGB", (w * len(ims) + 10 * (len(ims) - 1), h), "white")
        for n, im in enumerate(ims):
            bogen.paste(im, (n * (w + 10), 0))
        ImageDraw.Draw(bogen).line([(0, int(h * 0.80)), (bogen.size[0], int(h * 0.80))], fill=(255, 0, 0), width=2)  # 80-%-Linie
        bogen.save(check, quality=90)


if __name__ == "__main__":
    from huggingface_hub import HfApi
    api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"
    lade(os.environ["FONT"], "font.ttf")
    for j in json.loads(os.environ["JOBS"]):
        n = j["name"]; lade(j["video"], "v.mp4"); print("==", n, flush=True)
        stimme = None
        if j.get("voice"):
            lade(j["voice"], "s.audio"); stimme = "s.audio"
        untertitel("v.mp4", j["text"], "out.mp4", stimme=stimme, check="check.jpg",
                   groesse=float(j.get("groesse") or os.environ.get("GROESSE") or 0.088),
                   hoehe_anteil=float(j.get("hoehe") or os.environ.get("HOEHE") or 0.60),
                   gelb=j.get("gelb") or os.environ.get("GELB") or "zahlen")
        if os.environ.get("DRY"):
            continue
        ki_markieren("out.mp4")
        api.upload_file(path_or_fileobj="out.mp4", path_in_repo=f"{j['ziel']}/{n}_untertitel.mp4", repo_id=REPO, repo_type="dataset")
        if os.path.exists("check.jpg"):
            api.upload_file(path_or_fileobj="check.jpg", path_in_repo=f"{j['ziel']}/{n}_untertitel_check.jpg", repo_id=REPO, repo_type="dataset")
        print("OK", n, flush=True)
