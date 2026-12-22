# -*- coding: utf-8 -*-
# Zeitplan und Metricool-Daten der 20 Probe-Reels T011–T030 (Di 22.12.2026), erst nach Kevs Go.
# Aufruf: python3 einplan2212.py 09:10   → testreels_2212.json (Startzeit = frühestens 10 Minuten nach dem Go)
# Reihum Video 1–5, dann von vorn: gleiche Videos liegen meist 4 Stunden auseinander (abends mindestens 2,3). Lateinisches Quadrat: jede Fassung läuft
# früh, mittags, nachmittags und abends etwa gleich oft, damit die Uhrzeit den Vergleich nicht verfälscht.
# Die öffentlichen Reel-Zeiten 07:00, 14:00 und 19:00 bleiben 12 Minuten frei.
import json, sys, os, datetime as D
HIER = os.path.dirname(os.path.abspath(__file__)); TAG = "2026-12-22"
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/testreels2212/"
V = ["KaesespaetzlePfaennchen", "SchokoKuechlein", "Bratapfel", "KlossWaffeln", "Zimtschnecken"]; F = "ABCD"
import plan2212
T = json.load(open(HIER + "/tr2212_texte.json"))
ALT = {"KaesespaetzlePfaennchen": "Käsespätzle im Raclette-Pfännchen mit Röstzwiebeln", "SchokoKuechlein": "Schokoküchlein mit flüssigem Kern und Himbeeren",
       "Bratapfel": "Bratapfel mit Rosinen, Mandeln und warmer Vanillesoße", "KlossWaffeln": "Waffeln aus Kartoffelklößen mit Kräuterquark und Rotkohl", "Zimtschnecken": "Zimtschnecken ohne Hefe mit Frischkäse-Guss"}
DATEI = {"Zimtschnecken": "ZimtschneckenNeu"}   # Kev 22.12., 08:03: neue Stimme und neuer Text mit Kalorien statt „in 40 Minuten fertig“
def zeiten_plan(start):
    """Höchstens 20 Probe-Reels in 24 Stunden (berichtete, nicht offizielle Instagram-Grenze). Gestern liefen T001–T010 um 16:30, 16:45, 17:00
    und 20:30–23:15. Deshalb heute: 10 Stück bis 16:20, 3 bis 19:30, danach 7 jeweils kurz nachdem ein gestriges aus dem 24-Stunden-Fenster fällt."""
    a = D.datetime.fromisoformat(f"{TAG}T{start}"); b = D.datetime.fromisoformat(f"{TAG}T16:20")
    z = [a + (b - a) / 9 * i for i in range(10)] + [D.datetime.fromisoformat(f"{TAG}T{x}") for x in "17:05 18:15 19:25 20:33 20:52 21:20 21:50 22:20 22:50 23:20".split()]
    return [t.replace(second=0, microsecond=0) for t in z]
def bau(start):
    out = []
    for i, t in enumerate(zeiten_plan(start)):
        block, pos = divmod(i, 5); n = V[pos]; f = F[(block + pos) % 4]
        for h in (7, 14, 19):   # öffentliche Reels: 12 Minuten Abstand
            o = t.replace(hour=h, minute=0); d = (t - o).total_seconds() / 60
            if abs(d) < 12: t = o + D.timedelta(minutes=12 if d >= 0 else -12)
        sp = plan2212.P[n][f]
        out.append(dict(id=f"T{11 + i:03d}", rezept=n, test="4 Fassungen: erste Szene, Ton, Text-Hook", variante=f"{f} {plan2212.ART[n][f]}, {plan2212.TON[f]}" + (f" „{sp['hook'].replace('|', ' / ')}“" if sp.get("hook") else ""),
          video=f"testreels2212/{DATEI.get(n, n)}_{f}.mp4", zeit=t.isoformat(),
          info=dict(autoPublish=True, draft=False, hasNotReadNotes=False, firstCommentText="", media=[HF + f"{DATEI.get(n, n)}_{f}.mp4"], mediaAltText=[ALT[n]], providers=[{"network": "instagram"}],
            publicationDate=dict(dateTime=t.isoformat(), timezone="Europe/Berlin"), shortener=False, smartLinkData=dict(ids=[]), text=T[n]["ig"], instagramData=dict(type="TRIAL_REEL", isAiGenerated=True)),
          metricool_id=None, status="wartet auf Go"))
    return out
if __name__ == "__main__":
    L = bau(sys.argv[1])
    alt = [D.datetime.fromisoformat(f"2026-12-21T{x}") for x in "16:30 16:45 17:00 20:30 20:45 21:15 21:45 22:15 22:45 23:15".split()]
    zeiten = [D.datetime.fromisoformat(x["zeit"]) for x in L]; mx = 0
    for i, x in enumerate(L):
        t = zeiten[i]; n24 = sum(1 for y in alt + zeiten[:i + 1] if t - D.timedelta(hours=24) < y <= t); mx = max(mx, n24)
        vor = [zeiten[k] for k in range(i) if L[k]["rezept"] == x["rezept"]]
        print(x["id"], x["zeit"][11:16], x["rezept"][:14].ljust(14), x["variante"], f"| Abstand {((t - vor[-1]).total_seconds() / 3600):.1f} h" if vor else "", f"| {n24} in 24 h")
    print("höchstens in 24 h:", mx); json.dump(L, open(HIER + "/testreels_2212.json", "w"), ensure_ascii=False, indent=1)
