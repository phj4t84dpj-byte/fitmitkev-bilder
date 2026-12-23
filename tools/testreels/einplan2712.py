# -*- coding: utf-8 -*-
# Zeitplan und Metricool-Daten der Probe-Reels T111–T120 (So 27.12.2026), erst nach Kevs Go.
# Aufruf: python3 einplan2712.py   → testreels_2712.json
# Neu (Kev 23.12., 17:45, nach dem Trial-Reels-Playbook): nur noch 10 am Tag, 10 verschiedene neue Gerichte, jedes nur EINMAL (keine zweite Fassung, kein altes Video).
#   5 morgens (08:45–12:16) und 5 abends (18:35–22:40), damit sich Tageszeit und Wiederholung nicht mehr vermischen. Hälfte D (Handlung/Hitze zuerst), Hälfte F (fertiges Gericht zuerst):
#   morgens D F D F D, abends D F D F F. Alle mit Frage oben, Stimme und Untertiteln.
# Auswertung nach 48 Stunden: Aufrufe UND „geteilt“ und „gespeichert“ je 1.000 Erreichte (Gewinner: mindestens 10.000 Aufrufe und geteilt ≥ 3 oder gespeichert ≥ 20 je 1.000).
# Jeder Platz liegt nicht früher als derselbe am Samstag (höchstens 20 in 24 Stunden) und mindestens 12 Minuten neben den öffentlichen Reels (ab So 27.12.: 07:00, 16:50, 19:00).
import json, os, datetime as D
HIER = os.path.dirname(os.path.abspath(__file__)); TAG = "2026-12-27"
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/testreels2712/"
import plan2712
T = json.load(open(HIER + "/tr2712_texte.json", encoding="utf-8"))
PLAN = [("08:45", "BrotChips", "D"), ("09:37", "Apfelringe", "F"), ("10:30", "QuetschKartoffeln", "D"), ("11:23", "BlumenkohlWings", "F"), ("12:16", "RotkohlFlammkuchen", "D"),
        ("18:35", "RaclettePizza", "D"), ("19:45", "GefuellteEier", "F"), ("20:51", "BlechFrikadellen", "D"), ("21:40", "MandarinenQuark", "F"), ("22:40", "Zwiebelringe", "F")]
OEFFENTLICH = ((7, 0), (16, 50), (19, 0))
ALT = {"BrotChips": "Schüssel mit knusprigen Brot-Chips aus Baguette, daneben ein Kräuter-Dip", "Apfelringe": "Turm aus goldbraunen Apfelringen im Pfannkuchenteig mit Zimt",
       "QuetschKartoffeln": "Knusprige Quetschkartoffeln mit Käse und einem Klecks Kräuterquark", "BlumenkohlWings": "Teller mit glasierten Blumenkohl-Wings aus dem Ofen und Schnittlauch-Dip",
       "RotkohlFlammkuchen": "Flammkuchen auf einem Wrap mit Rotkohl, roten Zwiebeln und Feta", "RaclettePizza": "Kleine Pizza mit Schinken und Käse aus dem Raclette-Pfännchen",
       "GefuellteEier": "Platte mit gefüllten Eiern, darauf Paprikapulver und Schnittlauch", "BlechFrikadellen": "Turm aus Frikadellen vom Blech mit Petersilie, daneben Senf",
       "MandarinenQuark": "Schüssel mit luftiger Quarkspeise und Mandarinen", "Zwiebelringe": "Knusprige Zwiebelringe aus dem Ofen mit Kräuter-Dip"}
def eintrag(platz, zeit, n, f):
    t = D.datetime.fromisoformat(f"{TAG}T{zeit}")
    for h, m in OEFFENTLICH: assert abs((t - t.replace(hour=h, minute=m)).total_seconds()) >= 720, t
    return dict(id=f"T{110 + platz:03d}", rezept=n, test="Neu ab 27.12.: jedes Gericht nur einmal. Anfang D (Handlung/Hitze zuerst) oder F (fertiges Gericht zuerst), je fünf; fünf morgens, fünf abends",
        variante=f"{f} {plan2712.ERST[n][f]} zuerst, Frage oben + Stimme „{plan2712.HOOK[n].replace('|', ' / ')}“", tageszeit="morgens" if t.hour < 14 else "abends",
        video=f"testreels2712/{n}_{f}.mp4", zeit=t.isoformat(),
        info=dict(autoPublish=True, draft=False, hasNotReadNotes=False, firstCommentText="", media=[HF + f"{n}_{f}.mp4"], mediaAltText=[ALT[n]], providers=[{"network": "instagram"}],
            publicationDate=dict(dateTime=t.isoformat(), timezone="Europe/Berlin"), shortener=False, smartLinkData=dict(ids=[]), text=T[n]["ig"], instagramData=dict(type="TRIAL_REEL", isAiGenerated=True)),
        metricool_id=None, status="wartet auf Go")
def bau(): return [eintrag(i, z, n, f) for i, (z, n, f) in enumerate(PLAN, 1)]
def pruefen(L):
    import einplan2612
    sa = [D.datetime.fromisoformat(f"2026-12-26T{z}") for z in einplan2612.ZEITEN]      # Samstag: 20 Plätze, alle belegt
    so = [D.datetime.fromisoformat(x["zeit"]) for x in L]; mx = 0
    for t in so: mx = max(mx, sum(1 for y in sa + so if t - D.timedelta(hours=24) < y <= t))
    for x in L: print(x["id"], x["zeit"][11:16], x["tageszeit"].ljust(7), x["rezept"][:20].ljust(20), x["variante"], f"| Text {len(x['info']['text'])}")
    assert len({x["rezept"] for x in L}) == len(L) == 10 and len({x["zeit"] for x in L}) == 10 and mx <= 20 and all(len(x["info"]["text"]) <= 2200 for x in L)
    assert sorted(x["variante"][0] for x in L) == list("DDDDDFFFFF") and all(set(plan2712.P[x["rezept"]]) == {x["variante"][0]} for x in L)
    assert so == sorted(so) and min((b - a).total_seconds() for a, b in zip(so, so[1:])) >= 20 * 60
    print("höchstens in 24 h (Samstag voll):", mx, "| Anzahl", len(L), "| morgens", sum(x["tageszeit"] == "morgens" for x in L), "· abends", sum(x["tageszeit"] == "abends" for x in L)); return L
if __name__ == "__main__":
    json.dump(pruefen(bau()), open(HIER + "/testreels_2712.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
