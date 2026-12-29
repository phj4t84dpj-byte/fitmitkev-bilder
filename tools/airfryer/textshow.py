# -*- coding: utf-8 -*-
# Textshow für die Airfryer-Reihe (Kev Mo 28.12.2026, 11:25 und 11:31: normale Instagram-Schrift, Titel mittig, Zahl darunter, Untertitel im unteren Viertel;
#   „Es muss nicht rot sein … selber perfekte Kombinationen … damit das Video am Ende Spaß macht“, „Texte sind für alle, die ohne Ton schauen“).
# Alles steht im Bild, auch ohne Ton: Titel + Zahl → Gericht (Untertitel, gesprochenes Wort in der Farbe des Gerichts) → Mengen, sobald die Zutat zu sehen ist → Grad und Minuten als laufender Zähler → Schluss.
# SCHLICHT (Kev 28.12., 11:49, gilt seitdem): "einfach": true → oben Reihe + Nummer bis "titel_ende" (3,9 s), danach nur noch weiße Untertitel (Kalorienzahl gelb wie immer), keine weiteren Einblendungen.
# Farbe: jedes Rezept hat eine eigene Farbe (Pesto grün, Lachs orange …); Kalorien immer im Gelb des Aufklebers.
# Wird von tools/testreels/fassungen.py benutzt (Fassung mit "show": {...}). Einzelne Bilder testen: python3 textshow.py probe <ordner>
#   show = {"farbe": [r,g,b], "titel": [["100","Sattmacher"],["Airfryer","Rezepte"],["ohne","viel","Schnickschnack"]], "zahl": "Rezept 1 von 100", "titel_bis": Wort, "kopf_bis": Wort oder leer,
#           "karten": [{"von": Wort, "bis": Wort, "text": "2 EL Pesto", "farbe": [..]}], "kcal": {"von": Wort, "bis": Wort, "zahl": 370, "statt": 640},
#           "zaehler": {"von": Wort, "bis": Wort, "grad": 180, "min": 16}, "schluss": {"von": Wort, "dauer": 1.5, "text": "Fertig!"}, "ut_ab": Wort}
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
def titel7(zahl):
    """Schrift Nr. 7 (Kev 28.12., 12:02 und 12:05): DynaPuff wie der Aufkleber am Gerät; zwei gelbe Zeilen mit schwarzem und weißem Rand, „ohne viel Schnickschnack“ nur mit schwarzem Rand, darunter weiß „1 von 100“.
    Alles liegt in der freien Fläche (oben 14 %, unten 35 %, seitlich 6 % frei). Maße wie tools/airfryer/schrift_proben.py (e7b)."""
    from PIL import ImageFilter
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); Z = (("100 Sattmacher", 345, 94), ("Airfryer Rezepte", 455, 90))
    for t, y, g in Z: d.text((W / 2, y), t, font=F(RUND, g), fill=WEISS + (255,), stroke_width=22, stroke_fill=WEISS + (255,), anchor="mm")
    s = Image.new("L", (W, H), 0); s.paste(im.getchannel("A"), (0, 5)); s = s.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.6)); o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); o.putalpha(s); o.alpha_composite(im); d = ImageDraw.Draw(o)
    for t, y, g, c in ((*Z[0], GELB), (*Z[1], GELB), ("ohne viel Schnickschnack", 555, 60, GELB), (zahl, 640, 63, WEISS)):
        d.text((W / 2, y), t, font=F(RUND, g), fill=SCHWARZ + (255,), stroke_width=8, stroke_fill=SCHWARZ + (255,), anchor="mm"); d.text((W / 2, y), t, font=F(RUND, g), fill=c + (255,), anchor="mm")
    return o
UT_Y = 1344 / 1920     # Kev Mo 28.12., 12:29: „B finde ich tatsächlich viel besser“ = 70 % der Höhe; Name, Text und Musik liegen bei normalen Reels erst darunter
def bloecke(worte, ab):
    """Untertitel in Stücken zu höchstens 4 Wörtern und 19 Zeichen; Schnitt nach Satzzeichen."""
    out, cur = [], []
    for i in range(ab, len(worte)):
        t = worte[i]["w"]
        if cur and (len(cur) == 4 or len(" ".join(worte[k]["w"] for k in cur) + " " + t) > 19): out.append(cur); cur = []
        cur.append(i)
        if t[-1] in ".,:!?": out.append(cur); cur = []
    if cur: out.append(cur)
    return out
def zeichner(S, worte, dauer):
    farbe = tuple(S["farbe"]); start = lambda i: worte[i]["s"] - 0.05; tb = start(S["titel_bis"]); fo = F(RUND, 100)
    # Titel der Reihe: immer derselbe Wortlaut (Kev 28.12., 11:33). Groß, solange er gesprochen wird (gesprochenes Wort in der Farbe des Gerichts), danach klein als Kopfzeile, die stehen bleibt.
    GR = [118, 118, 92]; YT = [0.128, 0.180, 0.228]; nr = []; n0 = 0
    for z in S["titel"]: nr.append(list(range(n0, n0 + len(z)))); n0 += len(z)
    TI = {}
    def titel(z, akt):
        k = (z, akt if akt in nr[z] else None)
        if k not in TI: TI[k] = schein(zeile([(w, farbe if i == k[1] else WEISS) for w, i in zip(S["titel"][z], nr[z])], GR[z]))
        return TI[k]
    kopf = [schein(zeile([(" ".join(S["titel"][0] + S["titel"][1]), WEISS)], 58)), schein(zeile([(" ".join(S["titel"][2]), WEISS)], 50))]
    badge = Image.new("RGBA", (int(fo.getlength(S["zahl"])) + 60, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(badge)
    for br, c in ((17, SCHWARZ), (10, WEISS)): d.text((30, 128), S["zahl"], font=fo, fill=c + (255,), stroke_width=br, stroke_fill=c + (255,), anchor="ls")
    d.text((30, 128), S["zahl"], font=fo, fill=farbe + (255,), anchor="ls")
    kb = start(S["kopf_bis"]) if S.get("kopf_bis") is not None else 9e9
    K = [(start(k["von"]), start(k["bis"]) if k.get("bis") is not None else dauer, schein(zeile([(t, tuple(k.get("farbe", farbe)) if i == 0 else WEISS) for i, t in enumerate(k["text"].split("|"))], 104))) for k in S.get("karten", [])]
    einfach = S.get("einfach"); t7 = titel7(S["zahl"]) if einfach else None; te = float(S.get("titel_ende", 3.9)); B = bloecke(worte, S.get("ut_ab", S["titel_bis"])); UT = {}
    def ut(n, akt):
        if (n, akt) not in UT:
            def c(i):
                nach = [x["w"].lower() for x in worte[i + 1:i + 4]]
                if re.search(r"\d", worte[i]["w"]) and nach and (nach[0].startswith("kalorien") and (i < 2 or worte[i - 1]["w"].lower() != "statt") or len(nach) == 3 and nach[0] == "statt" and nach[2].startswith("kalorien")): return GELB      # „nur 370 statt 640 Kalorien“: nur die 370 gelb
                return farbe if i == akt and not einfach else WEISS
            UT[(n, akt)] = zeile([(worte[i]["w"], c(i)) for i in B[n]], 76, RUND, dick=0.12, maxb=0.74) if einfach else schein(zeile([(worte[i]["w"], c(i)) for i in B[n]], 94))
        return UT[(n, akt)]
    kc, zae, sl = S.get("kcal"), S.get("zaehler"), S.get("schluss"); KB = {}
    def zahlbild(t):
        if t not in KB: KB[t] = schein(zeile(t, 150 if len(t) < 3 else 128))
        return KB[t]
    slb = schein(zeile([(sl["text"], farbe)], 124)) if sl else None
    def bild(t):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if einfach:          # Kev 28.12., 11:49: oben nur Reihe + Nummer, nach 3 bis 4 Sekunden weg, dann nur noch der Untertitel
            if t < te:
                a = min(1.0, (te - t) / 0.15)
                setz(im, t7, W / 2, H / 2, a=a)
            for n, b in enumerate(B):
                A = start(b[0]) if n else max(start(b[0]), te); E = start(B[n + 1][0]) if n + 1 < len(B) else worte[b[-1]]["e"] + 0.25
                if worte[b[-1]]["e"] + 0.55 < E: E = worte[b[-1]]["e"] + 0.45
                if A <= t < E: setz(im, ut(n, -1), W / 2, H * UT_Y); break
            return im
        x = (t - tb) / 0.35; x = 0.0 if x < 0 else 1.0 if x > 1 else 1 - (1 - x) ** 3          # 0 = großer Titel, 1 = Kopfzeile
        if x < 1:
            akt = max([i for i in range(n0) if worte[i]["s"] - 0.04 <= t] or [0]) if t < worte[n0 - 1]["e"] + 0.1 else -1
            for z in range(3): setz(im, titel(z, akt), W / 2, H * (YT[z] + (0.095 - YT[z]) * x), 1 - 0.5 * x, a=1 - x)
        if x > 0 and t < kb: setz(im, kopf[0], W / 2, H * 0.082, a=x); setz(im, kopf[1], W / 2, H * 0.110, a=x)
        if t < kb:
            ab = worte[n0]["s"]; q = max(0.0, t - ab) if t >= ab else 9.0          # die Zahl wippt, wenn sie gesprochen wird
            wipp = math.exp(-4 * q) * math.sin(15 * q); g0 = min(0.86, W * 0.62 / badge.width); setz(im, badge, W * (0.5 + 0.16 * (1 - x)), H * (0.284 + (0.146 - 0.284) * x), g0 * (1 - 0.32 * x) * (1 + 0.10 * wipp), 3 * (1 - x) + 4 * wipp)
        for von, bis, k in K:
            if von <= t < bis: setz(im, k, W / 2, H * 0.232, auf(t - von) * (1.0 + 0.012 * min(1.5, t - von)))
        if kc and start(kc["von"]) <= t < start(kc["bis"]):
            x = t - start(kc["von"]); z = kc["zahl"] + round((kc["statt"] - kc["zahl"]) * max(0.0, 1 - x / 0.55) ** 2)      # zählt vom üblichen Wert herunter
            setz(im, zahlbild(((f"{z} kcal", GELB),)), W / 2, H * 0.232, 1.0 + (0.10 * math.exp(-9 * (x - 0.55)) if x > 0.55 else 0))
            if x > 0.35: setz(im, zahlbild((("statt", WEISS), (str(kc["statt"]), WEISS), (" ", WEISS))), W / 2, H * 0.298, 0.50 * auf(x - 0.35))
        if zae and start(zae["von"]) <= t < start(zae["bis"]):
            A, E = start(zae["von"]), start(zae["bis"]); x = min(1.0, (t - A) / max(0.3, (E - A) * 0.80)); s = round(zae["min"] * 60 * (1 - x) ** 1.15 / 5) * 5
            setz(im, zahlbild(((f"{zae['grad']} °C", WEISS), (f"{zae['min']} Min.", farbe))), W / 2, H * 0.216, 0.84 * auf(t - A))
            setz(im, zahlbild(((f"{s // 60:02d}:{s % 60:02d}", GELB),)), W / 2, H * 0.290, auf(t - A) * (1.0 + (0.18 * math.exp(-7 * (t - A - (E - A) * 0.8)) if x >= 1 else 0)))
        if sl and start(sl["von"]) <= t < start(sl["von"]) + sl.get("dauer", 1.5):
            x = t - start(sl["von"]); setz(im, slb, W / 2, H * 0.232, auf(x), -3 + 3 * math.exp(-3 * x) * math.sin(13 * x), min(1.0, (sl.get("dauer", 1.5) - x) / 0.12))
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
