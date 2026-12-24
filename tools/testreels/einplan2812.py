# -*- coding: utf-8 -*-
# Zeitplan und Metricool-Daten der Probe-Reels T121–T130 (Mo 28.12.2026), erst nach Kevs Go.
# Aufruf: python3 einplan2812.py   → testreels_2812.json
# Wie am So 27.12. (Kev 23.12., 17:45): 10 am Tag, 10 verschiedene neue Gerichte, jedes nur EINMAL. 5 morgens (08:45–12:16) und 5 abends (18:35–22:40).
#   Hälfte D (Handlung/Hitze zuerst), Hälfte F (fertiges Gericht zuerst): morgens D F D F D, abends D F D F F. Alle mit Frage oben, Stimme und Untertiteln.
# Schwerpunkt Silvester: Ausgewertet wird nach 48 Stunden (Mi 30.12.), Gewinner können dann noch vor Silvester auf Facebook laufen (jedes Mal eigenes Go).
# Auswertung: Aufrufe UND „geteilt“ und „gespeichert“ je 1.000 Erreichte (Gewinner: mindestens 10.000 Aufrufe und geteilt ≥ 3 oder gespeichert ≥ 20 je 1.000).
# Jeder Platz liegt nicht früher als derselbe am Sonntag (höchstens 20 in 24 Stunden) und mindestens 12 Minuten neben den öffentlichen Reels (07:00, 16:50, 19:00).
import json, os, datetime as D
HIER = os.path.dirname(os.path.abspath(__file__)); TAG = "2026-12-28"
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/testreels2812/"
import plan2812
T = json.load(open(HIER + "/tr2812_texte.json", encoding="utf-8"))
PLAN = [("08:45", "MaisPuffer", "D"), ("09:37", "Senfeier", "F"), ("10:30", "Rouladentopf", "D"), ("11:23", "Mitternachtssuppe", "F"), ("12:16", "BrokkoliGratin", "D"),
        ("18:35", "NachosPfaennchen", "D"), ("19:45", "RacletteDips", "F"), ("20:51", "FlammkuchenMuffins", "D"), ("21:40", "DattelnSpeck", "F"), ("22:40", "SchokoLasagne", "F")]
OEFFENTLICH = ((7, 0), (16, 50), (19, 0))
ALT = {"MaisPuffer": "Stapel goldbrauner Mais-Puffer mit Kräuter-Dip", "Senfeier": "Teller mit halbierten Eiern in Senfsoße und Kartoffeln",
       "Rouladentopf": "Rindfleischstreifen in dunkler Soße mit Gewürzgurken und Salzkartoffeln", "Mitternachtssuppe": "Schale mit roter Suppe aus Hackfleisch, Bohnen, Mais und Paprika, darauf ein Klecks Schmand",
       "BrokkoliGratin": "Goldbraun überbackenes Kartoffelgratin mit Brokkoli", "NachosPfaennchen": "Raclette-Pfännchen mit Nachos, Salsa und geschmolzenem Käse",
       "RacletteDips": "Drei Schälchen mit Kräuter-Dip, Curry-Dip und Paprika-Dip", "FlammkuchenMuffins": "Herzhafte Muffins mit Schinkenwürfeln und roten Zwiebelringen",
       "DattelnSpeck": "Teller mit knusprigen Datteln im Speckmantel auf Zahnstochern", "SchokoLasagne": "Stück Schichtdessert mit Keksboden, Schokopudding, heller Creme und Kakao"}
def eintrag(platz, zeit, n, f):
    t = D.datetime.fromisoformat(f"{TAG}T{zeit}")
    for h, m in OEFFENTLICH: assert abs((t - t.replace(hour=h, minute=m)).total_seconds()) >= 720, t
    return dict(id=f"T{120 + platz:03d}", rezept=n, test="Jedes Gericht nur einmal. Anfang D (Handlung/Hitze zuerst) oder F (fertiges Gericht zuerst), je fünf; fünf morgens, fünf abends. Schwerpunkt Silvester und Klassiker",
        variante=f"{f} {plan2812.ERST[n][f]} zuerst, Frage oben + Stimme „{plan2812.HOOK[n].replace('|', ' / ')}“", tageszeit="morgens" if t.hour < 14 else "abends",
        video=f"testreels2812/{n}_{f}.mp4", zeit=t.isoformat(),
        info=dict(autoPublish=True, draft=False, hasNotReadNotes=False, firstCommentText="", media=[HF + f"{n}_{f}.mp4"], mediaAltText=[ALT[n]], providers=[{"network": "instagram"}],
            publicationDate=dict(dateTime=t.isoformat(), timezone="Europe/Berlin"), shortener=False, smartLinkData=dict(ids=[]), text=T[n]["ig"], instagramData=dict(type="TRIAL_REEL", isAiGenerated=True)),
        metricool_id=None, status="wartet auf Go")
def bau(): return [eintrag(i, z, n, f) for i, (z, n, f) in enumerate(PLAN, 1)]
def pruefen(L):
    import einplan2712
    so = [D.datetime.fromisoformat(f"2026-12-27T{z}") for z, _, _ in einplan2712.PLAN]      # Sonntag: 10 Plätze
    mo = [D.datetime.fromisoformat(x["zeit"]) for x in L]; mx = 0
    for t in mo: mx = max(mx, sum(1 for y in so + mo if t - D.timedelta(hours=24) < y <= t))
    for x in L: print(x["id"], x["zeit"][11:16], x["tageszeit"].ljust(7), x["rezept"][:20].ljust(20), x["variante"], f"| Text {len(x['info']['text'])}")
    assert len({x["rezept"] for x in L}) == len(L) == 10 and len({x["zeit"] for x in L}) == 10 and mx <= 20 and all(len(x["info"]["text"]) <= 2200 for x in L)
    assert sorted(x["variante"][0] for x in L) == list("DDDDDFFFFF") and all(set(plan2812.P[x["rezept"]]) == {x["variante"][0]} for x in L)
    assert mo == sorted(mo) and min((b - a).total_seconds() for a, b in zip(mo, mo[1:])) >= 20 * 60
    print("höchstens in 24 h:", mx, "| Anzahl", len(L), "| morgens", sum(x["tageszeit"] == "morgens" for x in L), "· abends", sum(x["tageszeit"] == "abends" for x in L)); return L
if __name__ == "__main__":
    json.dump(pruefen(bau()), open(HIER + "/testreels_2812.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
