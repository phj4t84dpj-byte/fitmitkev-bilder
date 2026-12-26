# -*- coding: utf-8 -*-
# Zeitplan und Metricool-Daten der Probe-Reels T161–T170 (Fr 1.1.2027, Neujahr), eingeplant wird erst nach Kevs Go.
# Aufruf: python3 einplan0101.py [ueblich]   → testreels_0101.json
# Wie die Tage davor: 10 am Tag, 10 verschiedene neue Gerichte, jedes nur EINMAL. 5× D (Handlung/Hitze zuerst), 5× F (fertiges Gericht zuerst), alle mit zwei Zeilen oben, Stimme und Untertiteln.
#   Fünf Reste-Fragen (Raclette-Käse, Fondue-Fleisch, Chips, Raclette-Gemüse, Camembert), zwei süße (Kaiserschmarrn vom Blech, Mousse) und drei „Klassiker in leicht“:
#   6 von 10 Amerikaner, 7 von 10 Reisfleisch, 8 von 10 Maultaschen (Kev Sa 26.12., 20:16: Reihe bis 10 zählen, im Format „n von 10“). Die drei laufen abends hintereinander.
# Zeiten: VORSCHLAG „neujahr“ = die fünf Vormittags-Plätze rund anderthalb Stunden später (am Neujahrsmorgen schlafen die meisten aus; die Reste-Fragen laufen so
#   in der Zeit, in der man überlegt, was mittags aus den Resten wird), die fünf Abend-Plätze wie immer. „ueblich“ = die gewohnten Plätze. Kev entscheidet.
# Auswertung nach 48 Stunden (So 3.1.): Aufrufe UND „geteilt“ und „gespeichert“ je 1.000 Erreichte (Gewinner: mindestens 10.000 Aufrufe und geteilt ≥ 3 oder gespeichert ≥ 20 je 1.000).
# Jeder Platz liegt mindestens 12 Minuten neben den öffentlichen Reels (07:00, 16:50, 19:00); höchstens 20 Probe-Reels in 24 Stunden (mit denen vom Donnerstag, in beiden Zeit-Fassungen).
import json, os, sys, datetime as D
HIER = os.path.dirname(os.path.abspath(__file__)); TAG = "2027-01-01"
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/testreels0101/"
import plan0101
T = json.load(open(HIER + "/tr0101_texte.json", encoding="utf-8"))
REIHE = ["RacletteKaesenudeln", "Geschnetzeltes", "ChipsHaehnchen", "Shakshuka", "KaiserschmarrnBlech", "SchokoMousse", "Amerikaner", "Reisfleisch", "MaultaschenPfanne", "Obatzda"]
ZEITEN = {"neujahr": ["10:15", "11:05", "11:55", "12:45", "13:35", "18:35", "19:45", "20:51", "21:40", "22:40"],
          "ueblich": ["08:45", "09:37", "10:30", "11:23", "12:16", "18:35", "19:45", "20:51", "21:40", "22:40"]}
ART = "ueblich" if "ueblich" in sys.argv[1:] else "neujahr"
PLAN = [(z, n, list(plan0101.P[n])[0]) for z, n in zip(ZEITEN[ART], REIHE)]
OEFFENTLICH = ((7, 0), (16, 50), (19, 0))
ALT = {"RacletteKaesenudeln": "Teller mit Käsenudeln aus Makkaroni, obenauf Röstzwiebeln und Schnittlauch", "Geschnetzeltes": "Teller mit Rahmgeschnetzeltem und Champignons auf Reis, bestreut mit Petersilie",
       "ChipsHaehnchen": "Teller mit knusprig panierten Hähnchenstreifen und einem Schälchen Kräuter-Dip", "Shakshuka": "Pfanne mit Eiern in Tomaten-Paprika-Soße, daneben Brotscheiben",
       "KaiserschmarrnBlech": "Teller mit bestäubten Kaiserschmarrn-Stücken, daneben ein Schälchen Apfelmus", "Amerikaner": "Teller mit gestapelten Amerikanern, oben einer mit hellem und dunklem Guss",
       "SchokoMousse": "Zwei Schälchen Mousse au Chocolat, davor ein Löffel", "Reisfleisch": "Tiefer Teller mit Reisfleisch aus Reis, Fleischwürfeln und Paprika, bestreut mit Petersilie",
       "MaultaschenPfanne": "Teller mit gerösteten Maultaschen-Streifen, Ei, Zwiebeln und Schnittlauch", "Obatzda": "Schälchen Obatzda mit roten Zwiebelringen und Schnittlauch, daneben Brezeln und Radieschen"}
def eintrag(zeit, n, f):
    t = D.datetime.fromisoformat(f"{TAG}T{zeit}")
    for h, m in OEFFENTLICH: assert abs((t - t.replace(hour=h, minute=m)).total_seconds()) >= 720, t
    return dict(id=T[n]["nr"], rezept=n, test="Jedes Gericht nur einmal. Anfang D (Handlung/Hitze zuerst, 5×) oder F (fertiges Gericht zuerst, 5×). Fünf Reste-Fragen, zwei süße, drei „Klassiker in leicht“ (6–8 von 10)",
        variante=f"{f} {plan0101.ERST[n][f]} zuerst, zwei Zeilen oben + Stimme „{' / '.join(T[n]['oben'])}“", tageszeit="morgens" if t.hour < 14 else ("nachmittags" if t.hour < 17 else "abends"),
        video=f"testreels0101/{n}_{f}.mp4", zeit=t.isoformat(),
        info=dict(autoPublish=True, draft=False, hasNotReadNotes=False, firstCommentText="", media=[HF + f"{n}_{f}.mp4"], mediaAltText=[ALT[n]], providers=[{"network": "instagram"}],
            publicationDate=dict(dateTime=t.isoformat(), timezone="Europe/Berlin"), shortener=False, smartLinkData=dict(ids=[]), text=T[n]["ig"], instagramData=dict(type="TRIAL_REEL", isAiGenerated=True)),
        metricool_id=None, status="wartet auf Go")
def bau(): return [eintrag(z, n, f) for z, n, f in PLAN]
def pruefen(L):
    import einplan3112
    fr = [D.datetime.fromisoformat(x["zeit"]) for x in L]; mx = 0
    for art in ("tag", "abend"):   # Donnerstag: beide möglichen Zeit-Fassungen
        do = [D.datetime.fromisoformat(f"2026-12-31T{z}") for z in einplan3112.ZEITEN[art]]
        for t in fr: mx = max(mx, sum(1 for y in do + fr if t - D.timedelta(hours=24) < y <= t))
    for x in L: print(x["id"], x["zeit"][11:16], x["tageszeit"].ljust(11), x["rezept"][:20].ljust(20), x["variante"], f"| Text {len(x['info']['text'])}")
    assert len({x["rezept"] for x in L}) == len(L) == 10 and len({x["zeit"] for x in L}) == 10 and mx <= 20 and all(len(x["info"]["text"]) <= 2200 for x in L)
    assert sorted(x["variante"][0] for x in L) == list("DDDDDFFFFF") and all(set(plan0101.P[x["rezept"]]) == {x["variante"][0]} for x in L)
    assert [x["id"] for x in L] == [f"T{i}" for i in range(161, 171)]
    assert fr == sorted(fr) and min((b - a).total_seconds() for a, b in zip(fr, fr[1:])) >= 20 * 60
    print("Zeiten:", ART, "| höchstens in 24 h:", mx, "| Anzahl", len(L)); return L
if __name__ == "__main__":
    json.dump(pruefen(bau()), open(HIER + "/testreels_0101.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
