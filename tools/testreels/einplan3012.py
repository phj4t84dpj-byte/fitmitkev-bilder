# -*- coding: utf-8 -*-
# Zeitplan und Metricool-Daten der Probe-Reels T141–T150 (Mi 30.12.2026), erst nach Kevs Go.
# Aufruf: python3 einplan3012.py   → testreels_3012.json
# Wie am So 27.12. bis Di 29.12. (Kev 23.12., 17:45): 10 am Tag, 10 verschiedene neue Gerichte, jedes nur EINMAL. 5 morgens (08:45–12:16) und 5 abends (18:35–22:40).
#   Hälfte D (Handlung/Hitze zuerst), Hälfte F (fertiges Gericht zuerst): morgens F D F F D, abends D F D F D. Alle mit Frage oben, Stimme und Untertiteln.
# Kevs Wunsch vom 24.12., 12:16: ein Nudelsalat (Gyros-Nudelsalat) und Silvester-Snacks wie die Käse-Puffs („wird als Idee schnell gespeichert und an Freunde geteilt“): sechs Snacks, dazu drei Klassiker.
# Auswertung nach 48 Stunden (Fr 1.1.): Aufrufe UND „geteilt“ und „gespeichert“ je 1.000 Erreichte (Gewinner: mindestens 10.000 Aufrufe und geteilt ≥ 3 oder gespeichert ≥ 20 je 1.000).
# Jeder Platz liegt nicht früher als derselbe am Dienstag (höchstens 20 in 24 Stunden) und mindestens 12 Minuten neben den öffentlichen Reels (07:00, 16:50, 19:00).
import json, os, datetime as D
HIER = os.path.dirname(os.path.abspath(__file__)); TAG = "2026-12-30"
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/testreels3012/"
import plan3012
T = json.load(open(HIER + "/tr3012_texte.json", encoding="utf-8"))
PLAN = [("08:45", "StrammerMax", "F"), ("09:37", "Bauernfruehstueck", "D"), ("10:30", "Wurstsalat", "F"), ("11:23", "GyrosNudelsalat", "F"), ("12:16", "GefuellteChampignons", "D"),
        ("18:35", "HalloumiPommes", "D"), ("19:45", "CapreseSpiesse", "F"), ("20:51", "ChickenWings", "D"), ("21:40", "DattelDip", "F"), ("22:40", "Popcorn", "D")]
OEFFENTLICH = ((7, 0), (16, 50), (19, 0))
ALT = {"StrammerMax": "Geröstetes Brot mit Schinken und Spiegelei, bestreut mit Schnittlauch", "Bauernfruehstueck": "Teller mit einem Stück Bauernfrühstück aus Kartoffeln, Ei und Schinken",
       "Wurstsalat": "Schüssel mit Wurstsalat aus Fleischwurst, Käse, Gewürzgurken und roten Zwiebeln", "GyrosNudelsalat": "Schüssel mit Nudelsalat, Hähnchenstreifen, Paprika, Gurke und Feta",
       "GefuellteChampignons": "Auflaufform mit gefüllten, goldbraun überbackenen Champignons", "HalloumiPommes": "Teller mit goldbraunen Halloumi-Pommes und Joghurt-Dip",
       "CapreseSpiesse": "Platte mit Spießen aus Kirschtomate, Basilikum und Mini-Mozzarella", "ChickenWings": "Teller mit knusprigen Chicken Wings und Schnittlauch-Dip",
       "DattelDip": "Schale mit Dattel-Curry-Dip, dazu Baguette und Gemüsesticks", "Popcorn": "Schüssel mit Popcorn, bestäubt mit Zimt"}
def eintrag(platz, zeit, n, f):
    t = D.datetime.fromisoformat(f"{TAG}T{zeit}")
    for h, m in OEFFENTLICH: assert abs((t - t.replace(hour=h, minute=m)).total_seconds()) >= 720, t
    return dict(id=f"T{140 + platz:03d}", rezept=n, test="Jedes Gericht nur einmal. Anfang D (Handlung/Hitze zuerst) oder F (fertiges Gericht zuerst), je fünf; fünf morgens, fünf abends. Nudelsalat, Silvester-Snacks und Klassiker",
        variante=f"{f} {plan3012.ERST[n][f]} zuerst, Frage oben + Stimme „{plan3012.HOOK[n].replace('|', ' / ')}“", tageszeit="morgens" if t.hour < 14 else "abends",
        video=f"testreels3012/{n}_{f}.mp4", zeit=t.isoformat(),
        info=dict(autoPublish=True, draft=False, hasNotReadNotes=False, firstCommentText="", media=[HF + f"{n}_{f}.mp4"], mediaAltText=[ALT[n]], providers=[{"network": "instagram"}],
            publicationDate=dict(dateTime=t.isoformat(), timezone="Europe/Berlin"), shortener=False, smartLinkData=dict(ids=[]), text=T[n]["ig"], instagramData=dict(type="TRIAL_REEL", isAiGenerated=True)),
        metricool_id=None, status="wartet auf Go")
def bau(): return [eintrag(i, z, n, f) for i, (z, n, f) in enumerate(PLAN, 1)]
def pruefen(L):
    import einplan2912
    mo = [D.datetime.fromisoformat(f"2026-12-29T{z}") for z, _, _ in einplan2912.PLAN]      # Dienstag: 10 Plätze
    di = [D.datetime.fromisoformat(x["zeit"]) for x in L]; mx = 0
    for t in di: mx = max(mx, sum(1 for y in mo + di if t - D.timedelta(hours=24) < y <= t))
    for x in L: print(x["id"], x["zeit"][11:16], x["tageszeit"].ljust(7), x["rezept"][:22].ljust(22), x["variante"], f"| Text {len(x['info']['text'])}")
    assert len({x["rezept"] for x in L}) == len(L) == 10 and len({x["zeit"] for x in L}) == 10 and mx <= 20 and all(len(x["info"]["text"]) <= 2200 for x in L)
    assert sorted(x["variante"][0] for x in L) == list("DDDDDFFFFF") and all(set(plan3012.P[x["rezept"]]) == {x["variante"][0]} for x in L)
    assert di == sorted(di) and min((b - a).total_seconds() for a, b in zip(di, di[1:])) >= 20 * 60
    print("höchstens in 24 h:", mx, "| Anzahl", len(L), "| morgens", sum(x["tageszeit"] == "morgens" for x in L), "· abends", sum(x["tageszeit"] == "abends" for x in L)); return L
if __name__ == "__main__":
    json.dump(pruefen(bau()), open(HIER + "/testreels_3012.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
