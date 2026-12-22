# -*- coding: utf-8 -*-
# Zeitplan und Metricool-Daten der 20 Probe-Reels T031–T050 (Mi 23.12.2026), erst nach Kevs Go.
# Aufruf: python3 einplan2312.py   → testreels_2312.json
# Höchstens 20 Probe-Reels in 24 Stunden (berichtete, nicht offizielle Instagram-Grenze): jedes neue kommt erst, wenn ein gestriges aus dem Fenster fällt.
# Reihum Video 1–5, dann von vorn; lateinisches Quadrat: jede Fassung läuft früh, mittags, nachmittags und abends etwa gleich oft.
# Die öffentlichen Reel-Zeiten 07:00, 14:00 und 19:00 bleiben mindestens 12 Minuten frei.
import json, os, datetime as D
HIER = os.path.dirname(os.path.abspath(__file__)); TAG = "2026-12-23"
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/testreels2312/"
V = ["BerlinerOfen", "KaesePuffs", "Zupfbrot", "Gluecksschweinchen", "KaesekuchenFuerDich"]; F = "ABCD"
import plan2312
T = json.load(open(HIER + "/tr2312_texte.json", encoding="utf-8"))
ALT = {"BerlinerOfen": "Berliner aus dem Ofen mit Erdbeerfüllung und Puder-Erythrit", "KaesePuffs": "Käse-Puffs aus 4 Zutaten mit Schnittlauch",
       "Zupfbrot": "Zupfbrot mit Käse und Kräuterbutter in der runden Form", "Gluecksschweinchen": "Glücksschweinchen aus Skyr-Teig mit Rosinenaugen", "KaesekuchenFuerDich": "Kleiner Käsekuchen ohne Boden mit Blaubeeren"}
ZEITEN = "08:35 09:27 10:20 11:13 12:06 12:58 13:46 14:44 15:37 16:30 17:15 18:25 19:35 20:43 21:02 21:30 22:00 22:30 23:00 23:30".split()
def bau():
    out = []
    for i, z in enumerate(ZEITEN):
        t = D.datetime.fromisoformat(f"{TAG}T{z}"); block, pos = divmod(i, 5); n = V[pos]; f = F[(block + pos) % 4]
        for h in (7, 14, 19): assert abs((t - t.replace(hour=h, minute=0)).total_seconds()) >= 720, z
        sp = plan2312.P[n][f]
        out.append(dict(id=f"T{31 + i:03d}", rezept=n, test="gleiche erste Szene, Text oben verschieden, D Kurzfassung", variante=f"{f} {plan2312.ERST[n]}, {plan2312.TON[f]}" + (f" „{sp['hook'].replace('|', ' / ')}“" if sp.get("hook") else ""),
          video=f"testreels2312/{n}_{f}.mp4", zeit=t.isoformat(),
          info=dict(autoPublish=True, draft=False, hasNotReadNotes=False, firstCommentText="", media=[HF + f"{n}_{f}.mp4"], mediaAltText=[ALT[n]], providers=[{"network": "instagram"}],
            publicationDate=dict(dateTime=t.isoformat(), timezone="Europe/Berlin"), shortener=False, smartLinkData=dict(ids=[]), text=T[n]["ig"], instagramData=dict(type="TRIAL_REEL", isAiGenerated=True)),
          metricool_id=None, status="wartet auf Go"))
    return out
if __name__ == "__main__":
    L = bau(); alt = [D.datetime.fromisoformat(x["zeit"]) for x in json.load(open(HIER + "/testreels_2212.json", encoding="utf-8"))]
    zeiten = [D.datetime.fromisoformat(x["zeit"]) for x in L]; mx = 0
    for i, x in enumerate(L):
        t = zeiten[i]; n24 = sum(1 for y in alt + zeiten[:i + 1] if t - D.timedelta(hours=24) < y <= t); mx = max(mx, n24)
        vor = [zeiten[k] for k in range(i) if L[k]["rezept"] == x["rezept"]]
        print(x["id"], x["zeit"][11:16], x["rezept"][:14].ljust(14), x["variante"], f"| Abstand {((t - vor[-1]).total_seconds() / 3600):.1f} h" if vor else "", f"| {n24} in 24 h")
    print("höchstens in 24 h:", mx); json.dump(L, open(HIER + "/testreels_2312.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
