# -*- coding: utf-8 -*-
# Textshow für die Airfryer-Reihe (Kev Mo 28.12.2026, 11:25 und 11:31: normale Instagram-Schrift, Titel mittig, Zahl darunter, Untertitel im unteren Viertel;
#   „Es muss nicht rot sein … selber perfekte Kombinationen … damit das Video am Ende Spaß macht“, „Texte sind für alle, die ohne Ton schauen“).
# Alles steht im Bild, auch ohne Ton: Titel + Schicht-Zahl → Gericht (Untertitel, gesprochenes Wort in der Farbe des Gerichts) → Mengen, sobald die Zutat zu sehen ist → Grad und Minuten als laufender Zähler → Schluss.
# Farbe: jedes Rezept hat eine eigene Farbe (Pesto grün, Lachs orange …); Kalorien immer im Gelb des Aufklebers.
# Wird von tools/testreels/fassungen.py benutzt (Fassung mit "show": {...}). Einzelne Bilder testen: python3 textshow.py probe <ordner>
#   show = {"farbe": [r,g,b], "titel": [["Mein","Airfryer"],["hat","heute","Dienst"]], "betont": ["Dienst"], "zahl": "Schicht 1/100", "titel_bis": Wort,
#           "karten": [{"von": Wort, "bis": Wort, "text": "2 EL Pesto", "farbe": [..]}], "kcal": {"von": Wort, "bis": Wort, "zahl": 370, "statt": 640},
#           "zaehler": {"von": Wort, "bis": Wort, "grad": 180, "min": 16}, "schluss": {"von": Wort, "dauer": 1.5, "text": "Feierabend!"}, "ut_ab": Wort}
import subprocess, re, math, os
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); W, H = 1080, 1920
WEISS, SCHWARZ, GELB = (255, 255, 255), (0, 0, 0), (255, 214, 48)
HIER = os.path.dirname(os.path.abspath(__file__))
def _font(n):
    for p in (n, os.path.join(HIER, n), os.path.join(HIER, "..", "fonts", n)):
        if os.path.exists(p): return p
    raise SystemExit("Schrift fehlt: " + n)
TEXT, RUND = "SofiaSans-ExtraBold.ttf", "DynaPuff-Bold.ttf"; _C = {}
def F(n, g):
    if (n, g) not in _C: _C[(n, g)] = ImageFont.truetype(_font(n), g)
    return _C[(n, g)]
def zeile(worte, gr, schrift=TEXT, rand=SCHWARZ, dick=0.06, maxb=0.90, platz=1.0):
    """worte = [(Text, Farbe)] → RGBA-Bild einer Zeile, eng beschnitten; der Rand liegt hinter allen Buchstaben."""
    while True:
        f = F(schrift, gr); lz = f.getlength(" ") * platz; b = sum(f.getlength(t) for t, _ in worte) + lz * (len(worte) - 1)
        if b <= W * maxb: break
        gr -= 2
    d = max(4, round(gr * dick)); r = d + 8; im = Image.new("RGBA", (int(b) + 2 * r, int(gr * 1.36) + 2 * r), (0, 0, 0, 0)); z = ImageDraw.Draw(im)
    for s in (0, 1):
        x = r
        for t, c in worte:
            z.text((x, r + gr * 0.98), t, font=f, fill=(c if s else rand) + (255,), stroke_width=0 if s else d, stroke_fill=rand + (255,), anchor="ls"); x += f.getlength(t) + lz
    return im
def schein(im):
    """Weicher dunkler Schein, damit weiße Schrift auch auf hellen Tellern steht."""
    from PIL import ImageFilter
    a = im.getchannel("A").resize((im.width // 4 + 1, im.height // 4 + 1)); p = 10; g = Image.new("L", (a.width + 2 * p, a.height + 2 * p), 0); g.paste(a, (p, p)); g = g.filter(ImageFilter.GaussianBlur(5)).point(lambda v: int(v * 0.42))
    o = Image.new("RGBA", (im.width + 80, im.height + 80), (0, 0, 0, 0)); o.putalpha(g.resize(o.size, Image.BILINEAR)); o.alpha_composite(im, (40, 40)); return o
def auf(t):
    """Aufploppen: 0 → kurz über 1 → 1 (0,22 s)."""
    if t >= 0.22: return 1.0
    x = max(0.0, t) / 0.22; return 0.62 + 0.38 * (1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2)
def setz(bild, im, cx, cy, s=1.0, dreh=0.0, a=1.0):
    if s != 1.0: im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)
    if dreh: im = im.rotate(dreh, Image.BICUBIC, expand=True)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    bild.alpha_composite(im, (max(0, int(cx - im.width / 2)), max(0, int(cy - im.height / 2))))
def bloecke(worte, ab):
    """Untertitel in Stücken zu höchstens 3 Wörtern und 19 Zeichen; Schnitt nach Satzzeichen."""
    out, cur = [], []
    for i in range(ab, len(worte)):
        t = worte[i]["w"]
        if cur and (len(cur) == 3 or len(" ".join(worte[k]["w"] for k in cur) + " " + t) > 19): out.append(cur); cur = []
        cur.append(i)
        if t[-1] in ".,:!?": out.append(cur); cur = []
    if cur: out.append(cur)
    return out
def zeichner(S, worte, dauer):
    farbe = tuple(S["farbe"]); start = lambda i: worte[i]["s"] - 0.05; tb = start(S["titel_bis"])
    Z = [schein(zeile([(w, farbe if w.strip(".,:!?") in S.get("betont", []) else WEISS) for w in z], 106)) for z in S["titel"]]
    fo = F(RUND, 100)
    b2 = Image.new("RGBA", (int(fo.getlength(S["zahl"])) + 60, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(b2)
    for br, c in ((17, SCHWARZ), (10, WEISS)): d.text((30, 128), S["zahl"], font=fo, fill=c + (255,), stroke_width=br, stroke_fill=c + (255,), anchor="ls")
    d.text((30, 128), S["zahl"], font=fo, fill=farbe + (255,), anchor="ls"); badge = b2
    K = [(start(k["von"]), start(k["bis"]) if k.get("bis") is not None else dauer, schein(zeile([(t, tuple(k.get("farbe", farbe)) if i == 0 else WEISS) for i, t in enumerate(k["text"].split("|"))], 104))) for k in S.get("karten", [])]
    B = bloecke(worte, S.get("ut_ab", S["titel_bis"])); UT = {}
    def ut(n, akt):
        if (n, akt) not in UT:
            def c(i):
                if re.search(r"\d", worte[i]["w"]) and i + 1 < len(worte) and worte[i + 1]["w"].lower().startswith("kalorien"): return GELB
                return farbe if i == akt else WEISS
            UT[(n, akt)] = schein(zeile([(worte[i]["w"], c(i)) for i in B[n]], 94))
        return UT[(n, akt)]
    kc, zae, sl = S.get("kcal"), S.get("zaehler"), S.get("schluss"); KB = {}
    def zahlbild(t):
        if t not in KB: KB[t] = schein(zeile(t, 150 if len(t) < 3 else 128))
        return KB[t]
    slb = schein(zeile([(sl["text"], farbe)], 124)) if sl else None
    def bild(t):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if t < tb:
            a = min(1.0, (tb - t) / 0.10)
            for i, z in enumerate(Z): setz(im, z, W / 2, H * (0.200 + 0.054 * i), 1.0, a=a)
            dr = 4 + 3.0 * math.exp(-3.0 * t) * math.sin(14 * t); bx = min(W * 0.72, W * 0.97 - badge.width / 2)
            setz(im, badge, bx, H * 0.326, 1.0 + 0.12 * math.exp(-5 * t) * math.cos(12 * t), dr, a)
        for von, bis, k in K:
            if von <= t < bis: setz(im, k, W / 2, H * 0.225, auf(t - von) * (1.0 + 0.012 * min(1.5, t - von)))
        if kc and start(kc["von"]) <= t < start(kc["bis"]):
            x = t - start(kc["von"]); z = kc["zahl"] + round((kc["statt"] - kc["zahl"]) * max(0.0, 1 - x / 0.55) ** 2)      # zählt vom üblichen Wert herunter
            setz(im, zahlbild(((f"{z} kcal", GELB),)), W / 2, H * 0.225, 1.0 + (0.10 * math.exp(-9 * (x - 0.55)) if x > 0.55 else 0))
            if x > 0.35: setz(im, zahlbild((("statt", WEISS), (str(kc["statt"]), WEISS), (" ", WEISS))), W / 2, H * 0.292, 0.50 * auf(x - 0.35))
        if zae and start(zae["von"]) <= t < start(zae["bis"]):
            A, E = start(zae["von"]), start(zae["bis"]); x = min(1.0, (t - A) / max(0.3, (E - A) * 0.80)); s = round(zae["min"] * 60 * (1 - x) ** 1.15 / 5) * 5
            setz(im, zahlbild(((f"{zae['grad']} °C", WEISS), (f"{zae['min']} Min.", farbe))), W / 2, H * 0.205, 0.84 * auf(t - A))
            setz(im, zahlbild(((f"{s // 60:02d}:{s % 60:02d}", GELB),)), W / 2, H * 0.283, auf(t - A) * (1.0 + (0.18 * math.exp(-7 * (t - A - (E - A) * 0.8)) if x >= 1 else 0)))
        if sl and start(sl["von"]) <= t < start(sl["von"]) + sl.get("dauer", 1.5):
            x = t - start(sl["von"]); setz(im, slb, W / 2, H * 0.225, auf(x), -3 + 3 * math.exp(-3 * x) * math.sin(13 * x), min(1.0, (sl.get("dauer", 1.5) - x) / 0.12))
        for n, b in enumerate(B):
            A = start(b[0]); E = start(B[n + 1][0]) if n + 1 < len(B) else worte[b[-1]]["e"] + 0.25
            if worte[b[-1]]["e"] + 0.55 < E: E = worte[b[-1]]["e"] + 0.45
            if A <= t < E:
                akt = max([i for i in b if worte[i]["s"] - 0.04 <= t] or [b[0]]); setz(im, ut(n, akt), W / 2, H * 0.757, auf(t - A)); break
        return im
    return bild
def show(video, aus, worte, S, ki=None):
    e = subprocess.run([FF, "-i", video], capture_output=True, text=True).stderr; fps = float(re.search(r"([\d.]+) fps", e).group(1)); h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e).groups(); dauer = int(h) * 3600 + int(m) * 60 + float(s)
    b = zeichner(S, worte, dauer); p = subprocess.Popen([FF, "-y", "-loglevel", "error", "-i", video, "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", f"{fps:g}", "-i", "-",
        "-filter_complex", f"[0:v]scale={W}:{H}:flags=lanczos[v];[v][1:v]overlay=0:0:format=auto:eof_action=pass,format=yuv420p[o]", "-map", "[o]", "-map", "0:a?", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "copy", "-movflags", "+faststart", aus], stdin=subprocess.PIPE)
    for i in range(int(dauer * fps) + 1): p.stdin.write(b(i / fps).tobytes())
    p.stdin.close()
    if p.wait(): raise SystemExit("ffmpeg-Fehler in textshow")
    if ki: ki(aus)
    print("  Textshow fertig:", aus, flush=True)
if __name__ == "__main__":
    import sys, json
    o = sys.argv[2]; J = json.load(open(sys.argv[3])); S = J["show"]; b = zeichner(S, J["worte"], J["dauer"]); G = Image.open(sys.argv[4]).convert("RGBA").resize((W, H)) if len(sys.argv) > 4 else Image.new("RGBA", (W, H), (150, 140, 130, 255)); zt = J["zeiten"]
    B = Image.new("RGB", (270 * 8, 480 * ((len(zt) + 7) // 8)))
    for i, t in enumerate(zt): g = G.copy(); g.alpha_composite(b(t)); g.convert("RGB").save(f"{o}/s{i:02d}.jpg"); B.paste(g.convert("RGB").resize((270, 480)), ((i % 8) * 270, (i // 8) * 480))
    B.save(f"{o}/bogen.jpg", quality=90)
