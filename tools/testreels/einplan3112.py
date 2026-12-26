# -*- coding: utf-8 -*-
# Zeitplan und Metricool-Daten der Probe-Reels T151–T160 (Do 31.12.2026, Silvester), eingeplant wird erst nach Kevs Go.
# Aufruf: python3 einplan3112.py [abend]   → testreels_3112.json
# Wie So 27.12. bis Mi 30.12.: 10 am Tag, 10 verschiedene neue Gerichte, jedes nur EINMAL. 4× D (Handlung/Hitze zuerst), 6× F (fertiges Gericht zuerst), alle mit zwei Zeilen oben, Stimme und Untertiteln.
#   Drei Silvester-Snacks (Kevs Wunsch vom 24.12.: „wird als Idee schnell gespeichert und an Freunde geteilt“), fünf „Klassiker in leicht, Teil 1–5“, zwei Reste-Fragen.
# Zeiten: VORSCHLAG „tag“ = alle zehn bis 15:10 (am Silvesterabend schaut kaum jemand aufs Handy; die Snacks zuerst, weil man morgens entscheidet, was abends aufs Buffet kommt).
#   „abend“ = die üblichen Plätze (5 morgens, 5 abends). Kev entscheidet; bis dahin gilt „tag“ nur als Vorschlag.
# Auswertung nach 48 Stunden (Sa 2.1.): Aufrufe UND „geteilt“ und „gespeichert“ je 1.000 Erreichte (Gewinner: mindestens 10.000 Aufrufe und geteilt ≥ 3 oder gespeichert ≥ 20 je 1.000).
# Jeder Platz liegt mindestens 12 Minuten neben den öffentlichen Reels (07:00, 16:50, 19:00); höchstens 20 Probe-Reels in 24 Stunden (mit denen vom Mittwoch).
import json, os, sys, datetime as D
HIER = os.path.dirname(os.path.abspath(__file__)); TAG = "2026-12-31"
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/testreels3112/"
import plan3112
T = json.load(open(HIER + "/tr3112_texte.json", encoding="utf-8"))
REIHE = ["SpinatFetaPuffs", "Glueckspilze", "WrapRoellchen", "Gefluegelsalat", "Milchnudeln", "Bauerntopf", "Schinkennudeln", "FalscherHase", "Wuerstchengulasch", "LebkuchenKugeln"]
ZEITEN = {"tag": ["07:40", "08:30", "09:20", "10:10", "11:00", "11:50", "12:40", "13:30", "14:20", "15:10"],
          "abend": ["08:45", "09:37", "10:30", "11:23", "12:16", "18:35", "19:45", "20:51", "21:40", "22:40"]}
ART = "abend" if "abend" in sys.argv[1:] else "tag"
PLAN = [(z, n, list(plan3112.P[n])[0]) for z, n in zip(ZEITEN[ART], REIHE)]
OEFFENTLICH = ((7, 0), (16, 50), (19, 0))
ALT = {"SpinatFetaPuffs": "Teller mit goldbraunen Spinat-Feta-Puffs aus dem Muffinblech", "Glueckspilze": "Platte mit Glückspilzen aus Eiern und Tomatenhälften mit weißen Tupfen auf Kresse",
       "WrapRoellchen": "Teller mit Wrap-Röllchen, gefüllt mit Frischkäse, Schinken und Paprika", "Gefluegelsalat": "Schüssel mit Geflügelsalat aus Hähnchen, Mandarinen und Ananas, bestreut mit Mandelblättchen",
       "Milchnudeln": "Teller mit Milchnudeln und Zimt, daneben ein Schälchen Apfelmark", "Bauerntopf": "Teller mit Bauerntopf aus Hackfleisch, Kartoffeln und Paprika mit einem Klecks Saurer Sahne",
       "Schinkennudeln": "Teller mit Schinkennudeln aus Spirelli, Schinkenwürfeln und Ei, bestreut mit Schnittlauch", "FalscherHase": "Teller mit zwei Scheiben Hackbraten mit Ei in der Mitte und brauner Soße",
       "Wuerstchengulasch": "Teller mit Würstchengulasch in Tomatensoße auf Hörnchennudeln mit Gewürzgurke", "LebkuchenKugeln": "Teller mit einer Pyramide aus Lebkuchen-Kugeln in Kakao, eine Kugel ist halbiert"}
def eintrag(zeit, n, f):
    t = D.datetime.fromisoformat(f"{TAG}T{zeit}")
    for h, m in OEFFENTLICH: assert abs((t - t.replace(hour=h, minute=m)).total_seconds()) >= 720, t
    return dict(id=T[n]["nr"], rezept=n, test="Jedes Gericht nur einmal. Anfang D (Handlung/Hitze zuerst, 4×) oder F (fertiges Gericht zuerst, 6×). Drei Silvester-Snacks, fünf „Klassiker in leicht, Teil 1–5“, zwei Reste-Fragen",
        variante=f"{f} {plan3112.ERST[n][f]} zuerst, zwei Zeilen oben + Stimme „{' / '.join(T[n]['oben'])}“", tageszeit="morgens" if t.hour < 14 else ("nachmittags" if t.hour < 17 else "abends"),
        video=f"testreels3112/{n}_{f}.mp4", zeit=t.isoformat(),
        info=dict(autoPublish=True, draft=False, hasNotReadNotes=False, firstCommentText="", media=[HF + f"{n}_{f}.mp4"], mediaAltText=[ALT[n]], providers=[{"network": "instagram"}],
            publicationDate=dict(dateTime=t.isoformat(), timezone="Europe/Berlin"), shortener=False, smartLinkData=dict(ids=[]), text=T[n]["ig"], instagramData=dict(type="TRIAL_REEL", isAiGenerated=True)),
        metricool_id=None, status="wartet auf Go")
def bau(): return [eintrag(z, n, f) for z, n, f in PLAN]
def pruefen(L):
    import einplan3012
    mi = [D.datetime.fromisoformat(f"2026-12-30T{z}") for z, _, _ in einplan3012.PLAN]      # Mittwoch: 10 Plätze
    do = [D.datetime.fromisoformat(x["zeit"]) for x in L]; mx = 0
    for t in do: mx = max(mx, sum(1 for y in mi + do if t - D.timedelta(hours=24) < y <= t))
    for x in L: print(x["id"], x["zeit"][11:16], x["tageszeit"].ljust(11), x["rezept"][:20].ljust(20), x["variante"], f"| Text {len(x['info']['text'])}")
    assert len({x["rezept"] for x in L}) == len(L) == 10 and len({x["zeit"] for x in L}) == 10 and mx <= 20 and all(len(x["info"]["text"]) <= 2200 for x in L)
    assert sorted(x["variante"][0] for x in L) == list("DDDDFFFFFF") and all(set(plan3112.P[x["rezept"]]) == {x["variante"][0]} for x in L)
    assert [x["id"] for x in L] == [f"T{i}" for i in range(151, 161)]
    assert do == sorted(do) and min((b - a).total_seconds() for a, b in zip(do, do[1:])) >= 20 * 60
    print("Zeiten:", ART, "| höchstens in 24 h:", mx, "| Anzahl", len(L)); return L
if __name__ == "__main__":
    json.dump(pruefen(bau()), open(HIER + "/testreels_3112.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
