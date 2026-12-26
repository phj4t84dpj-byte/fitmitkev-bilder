# -*- coding: utf-8 -*-
# Zeitplan und Metricool-Daten der Probe-Reels T171–T180 (Sa 2.1.2027), eingeplant wird erst nach Kevs Go.
# Aufruf: python3 einplan0201.py   → testreels_0201.json
# Wie die Tage davor: 10 am Tag, 10 verschiedene neue Gerichte, jedes nur EINMAL. 5× D (Handlung/Hitze zuerst), 5× F (fertiges Gericht zuerst), alle mit zwei Zeilen oben, Stimme und Untertiteln.
#   Vormittags die fünf D: zwei Reste-Fragen (Hähnchen → Knusper-Wrap, Berliner → Auflauf), zwei „ohne Fritteuse“ (Churros, Frühlingsrollen) und ein Neustart-Gericht (Lauch-Schinken-Rollen).
#   Abends die fünf F: Würstchen im Schlafrock, die Reihe „Klassiker in leicht“ 9 und 10 von 10 (Jagdwurst-Nudeln, Spinat mit Ei; Kev Sa 26.12., 20:16: Reihe bis 10 zählen), Schoko-Crossies, Wackelpudding.
# Zeiten: die gewohnten Plätze. Öffentliche Reels am Sa: 07:00 (Facebook), 16:50 und 19:00 (Germknödel als Kuchen).
# Auswertung nach 48 Stunden (Mo 4.1.): Aufrufe UND „geteilt“ und „gespeichert“ je 1.000 Erreichte (Gewinner: mindestens 10.000 Aufrufe und geteilt ≥ 3 oder gespeichert ≥ 20 je 1.000).
# Jeder Platz liegt mindestens 12 Minuten neben den öffentlichen Reels; höchstens 20 Probe-Reels in 24 Stunden (mit denen vom Freitag, in beiden Zeit-Fassungen).
import json, os, sys, datetime as D
HIER = os.path.dirname(os.path.abspath(__file__)); TAG = "2027-01-02"
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/testreels0201/"
import plan0201
T = json.load(open(HIER + "/tr0201_texte.json", encoding="utf-8"))
REIHE = ["HaehnchenWrap", "BerlinerAuflauf", "Churros", "Fruehlingsrollen", "LauchSchinkenRollen", "WuerstchenSchlafrock", "JagdwurstNudeln", "SpinatEi", "SchokoCrossies", "Wackelpudding"]
ZEITEN = {"ueblich": ["08:45", "09:37", "10:30", "11:23", "12:16", "18:35", "19:45", "20:51", "21:40", "22:40"]}
ART = "ueblich"
PLAN = [(z, n, list(plan0201.P[n])[0]) for z, n in zip(ZEITEN[ART], REIHE)]
OEFFENTLICH = ((7, 0), (16, 50), (19, 0))
ALT = {"HaehnchenWrap": "Teller mit zwei Hälften eines goldbraun gebratenen Wraps, gefüllt mit Hähnchen, Paprika und Käse", "BerlinerAuflauf": "Teller mit einem Stück Berliner-Auflauf mit Himbeeren, leicht bestäubt",
       "Churros": "Teller mit Churros in Zimt-Mischung, daneben ein Schälchen Schokosoße", "Fruehlingsrollen": "Teller mit goldbraunen Frühlingsrollen aus dem Ofen, daneben ein Schälchen Chilisoße",
       "LauchSchinkenRollen": "Teller mit drei Lauch-Schinken-Rollen unter goldbraunem Käse in heller Soße", "WuerstchenSchlafrock": "Teller mit Würstchen im goldbraunen Teigmantel mit Sesam, daneben ein Schälchen Senf",
       "JagdwurstNudeln": "Tiefer Teller mit Spiralnudeln in Tomatensoße und gebratenen Wurstwürfeln, bestreut mit Petersilie", "SpinatEi": "Teller mit Rahmspinat, Salzkartoffeln und zwei Spiegeleiern",
       "SchokoCrossies": "Teller mit einem Haufen Schoko-Crossies aus Cornflakes und Mandeln", "Wackelpudding": "Dessertteller mit grünem Wackelpudding in Vanillesoße"}
def eintrag(zeit, n, f):
    t = D.datetime.fromisoformat(f"{TAG}T{zeit}")
    for h, m in OEFFENTLICH: assert abs((t - t.replace(hour=h, minute=m)).total_seconds()) >= 720, t
    return dict(id=T[n]["nr"], rezept=n, test="Jedes Gericht nur einmal. Anfang D (Handlung/Hitze zuerst, 5×) oder F (fertiges Gericht zuerst, 5×). Zwei Reste-Fragen, zwei „ohne Fritteuse“, ein Neustart-Gericht, Würstchen im Schlafrock, „Klassiker in leicht“ 9 und 10 von 10, zwei süße",
        variante=f"{f} {plan0201.ERST[n][f]} zuerst, zwei Zeilen oben + Stimme „{' / '.join(T[n]['oben'])}“", tageszeit="morgens" if t.hour < 14 else ("nachmittags" if t.hour < 17 else "abends"),
        video=f"testreels0201/{n}_{f}.mp4", zeit=t.isoformat(),
        info=dict(autoPublish=True, draft=False, hasNotReadNotes=False, firstCommentText="", media=[HF + f"{n}_{f}.mp4"], mediaAltText=[ALT[n]], providers=[{"network": "instagram"}],
            publicationDate=dict(dateTime=t.isoformat(), timezone="Europe/Berlin"), shortener=False, smartLinkData=dict(ids=[]), text=T[n]["ig"], instagramData=dict(type="TRIAL_REEL", isAiGenerated=True)),
        metricool_id=None, status="wartet auf Go")
def bau(): return [eintrag(z, n, f) for z, n, f in PLAN]
def pruefen(L):
    import einplan0101
    fr = [D.datetime.fromisoformat(x["zeit"]) for x in L]; mx = 0
    for art in ("neujahr", "ueblich"):   # Freitag: beide möglichen Zeit-Fassungen
        do = [D.datetime.fromisoformat(f"2027-01-01T{z}") for z in einplan0101.ZEITEN[art]]
        for t in fr: mx = max(mx, sum(1 for y in do + fr if t - D.timedelta(hours=24) < y <= t))
    for x in L: print(x["id"], x["zeit"][11:16], x["tageszeit"].ljust(11), x["rezept"][:20].ljust(20), x["variante"], f"| Text {len(x['info']['text'])}")
    assert len({x["rezept"] for x in L}) == len(L) == 10 and len({x["zeit"] for x in L}) == 10 and mx <= 20 and all(len(x["info"]["text"]) <= 2200 for x in L)
    assert sorted(x["variante"][0] for x in L) == list("DDDDDFFFFF") and all(set(plan0201.P[x["rezept"]]) == {x["variante"][0]} for x in L)
    assert [x["id"] for x in L] == [f"T{i}" for i in range(171, 181)]
    assert fr == sorted(fr) and min((b - a).total_seconds() for a, b in zip(fr, fr[1:])) >= 20 * 60
    print("Zeiten:", ART, "| höchstens in 24 h:", mx, "| Anzahl", len(L)); return L
if __name__ == "__main__":
    json.dump(pruefen(bau()), open(HIER + "/testreels_0201.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
