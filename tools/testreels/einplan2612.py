# -*- coding: utf-8 -*-
# Zeitplan und Metricool-Daten der Probe-Reels ab T091 (Sa 26.12.2026), erst nach Kevs Go.
# Aufruf: python3 einplan2612.py   → testreels_2612.json
# Gleicher Aufbau wie am 25.12.: Plätze 1–5 und 11–15 gehören den fünf fertigen Gerichten (erst eine Fassung, rund 9 Stunden später die andere), 6–10 und 16–20 bleiben für die zweite Hälfte frei.
# Getestet wird nur der Anfang: D Handlung/Hitze zuerst, F fertiges Gericht zuerst. Am 25.12. begann dreimal F und zweimal D, heute umgekehrt; zusammen ergeben beide Tage 10 Vergleiche.
# Jeder Platz liegt nicht früher als derselbe am Freitag (höchstens 20 in 24 Stunden) und mindestens 12 Minuten neben 07:00, 14:00 und 19:00.
import json, os, datetime as D
HIER = os.path.dirname(os.path.abspath(__file__)); TAG = "2026-12-26"
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/testreels2612/"
import plan2612
T = json.load(open(HIER + "/tr2612_texte.json", encoding="utf-8"))
ZEITEN = "08:45 09:37 10:30 11:23 12:16 13:08 13:48 14:54 15:47 16:40 17:25 18:35 19:45 20:51 21:12 21:40 22:10 22:40 23:10 23:40".split()
ERSTE = [("TassenKuchen", "D"), ("ToastMuffins", "F"), ("BananenPancakes", "D"), ("KlossteigGnocchi", "F"), ("MozzarellaSticks", "D")]   # Plätze 1–5, Plätze 11–15 mit der anderen Fassung
ALT = {"KlossteigGnocchi": "Goldbraun gebratene Gnocchi aus Kloßteig mit Kirschtomaten und Parmesan", "ToastMuffins": "Toast-Muffins mit Ei, Schinken und Schnittlauch auf einem weißen Teller",
       "MozzarellaSticks": "Knusprige Mozzarella-Sticks aus dem Ofen mit Tomatendip", "BananenPancakes": "Turm aus Bananen-Pancakes mit Himbeeren und Honig", "TassenKuchen": "Schoko-Tassenkuchen mit flüssigem Kern in einer weißen Tasse"}
def eintrag(platz, n, f, texte=T, plan=plan2612, alt=ALT):
    t = D.datetime.fromisoformat(f"{TAG}T{ZEITEN[platz - 1]}")
    for h in (7, 14, 19): assert abs((t - t.replace(hour=h, minute=0)).total_seconds()) >= 720, t
    return dict(id=f"T{90 + platz:03d}", rezept=n, test="Anfang: D Handlung/Hitze zuerst gegen F fertiges Gericht zuerst, sonst alles gleich (Frage oben, Stimme, Untertitel)",
        variante=f"{f} {plan.ERST[n][f]} zuerst, Frage oben + Stimme „{plan.HOOK[n].replace('|', ' / ')}“", video=f"testreels2612/{n}_{f}.mp4", zeit=t.isoformat(),
        info=dict(autoPublish=True, draft=False, hasNotReadNotes=False, firstCommentText="", media=[HF + f"{n}_{f}.mp4"], mediaAltText=[alt[n]], providers=[{"network": "instagram"}],
            publicationDate=dict(dateTime=t.isoformat(), timezone="Europe/Berlin"), shortener=False, smartLinkData=dict(ids=[]), text=texte[n]["ig"], instagramData=dict(type="TRIAL_REEL", isAiGenerated=True)),
        metricool_id=None, status="wartet auf Go")
def bau():
    return [eintrag(i, n, f) for i, (n, f) in enumerate(ERSTE, 1)] + [eintrag(10 + i, n, "DF"["FD".index(f)]) for i, (n, f) in enumerate(ERSTE, 1)]
def pruefen(L):
    import einplan2512
    alt = [D.datetime.fromisoformat(f"2026-12-25T{z}") for z in einplan2512.ZEITEN]; L = sorted(L, key=lambda x: x["zeit"])      # Freitag voll belegt angenommen (20 Plätze)
    zeiten = [D.datetime.fromisoformat(x["zeit"]) for x in L]; mx = 0
    alle = [D.datetime.fromisoformat(f"{TAG}T{z}") for z in ZEITEN]                                                             # und der Samstag ebenso
    for t in alle: mx = max(mx, sum(1 for y in alt + alle if t - D.timedelta(hours=24) < y <= t))
    for i, x in enumerate(L):
        t = zeiten[i]; vor = [zeiten[k] for k in range(i) if L[k]["rezept"] == x["rezept"]]; ab = (t - vor[-1]).total_seconds() / 3600 if vor else None
        assert ab is None or ab >= 4, x["id"]
        print(x["id"], x["zeit"][11:16], x["rezept"][:20].ljust(20), x["variante"], f"| Abstand {ab:.1f} h" if vor else "", f"| Text {len(x['info']['text'])}")
    assert len({x["video"] for x in L}) == len(L) and mx <= 20 and all(len(x["info"]["text"]) <= 2200 for x in L); print("höchstens in 24 h (beide Tage voll):", mx, "| Anzahl", len(L)); return L
if __name__ == "__main__":
    json.dump(pruefen(bau()), open(HIER + "/testreels_2612.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
