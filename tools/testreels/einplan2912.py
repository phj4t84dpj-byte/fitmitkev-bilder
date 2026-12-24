# -*- coding: utf-8 -*-
# Zeitplan und Metricool-Daten der Probe-Reels T131–T140 (Di 29.12.2026), erst nach Kevs Go.
# Aufruf: python3 einplan2912.py   → testreels_2912.json
# Wie am So 27.12. und Mo 28.12. (Kev 23.12., 17:45): 10 am Tag, 10 verschiedene neue Gerichte, jedes nur EINMAL. 5 morgens (08:45–12:16) und 5 abends (18:35–22:40).
#   Hälfte D (Handlung/Hitze zuerst), Hälfte F (fertiges Gericht zuerst): morgens D F D F D, abends D F D F F. Alle mit Frage oben, Stimme und Untertiteln.
# Kevs Wunsch vom 24.12., 12:16: ein Nudelsalat und Silvester-Snacks wie die Käse-Puffs („wird als Idee schnell gespeichert und an Freunde geteilt“).
# Auswertung nach 48 Stunden (Do 31.12.): Aufrufe UND „geteilt“ und „gespeichert“ je 1.000 Erreichte (Gewinner: mindestens 10.000 Aufrufe und geteilt ≥ 3 oder gespeichert ≥ 20 je 1.000).
# Jeder Platz liegt nicht früher als derselbe am Montag (höchstens 20 in 24 Stunden) und mindestens 12 Minuten neben den öffentlichen Reels (07:00, 16:50, 19:00).
import json, os, datetime as D
HIER = os.path.dirname(os.path.abspath(__file__)); TAG = "2026-12-29"
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/testreels2912/"
import plan2912
T = json.load(open(HIER + "/tr2912_texte.json", encoding="utf-8"))
PLAN = [("08:45", "KaeseChips", "D"), ("09:37", "TortelliniSalat", "F"), ("10:30", "Huehnerfrikassee", "D"), ("11:23", "PumpernickelHaeppchen", "F"), ("12:16", "OfenRisotto", "D"),
        ("18:35", "OfenFeta", "D"), ("19:45", "MiniPaprika", "F"), ("20:51", "Quesadilla", "D"), ("21:40", "Neujahrsbrezel", "F"), ("22:40", "RoteGruetze", "F")]
OEFFENTLICH = ((7, 0), (16, 50), (19, 0))
ALT = {"KaeseChips": "Schale mit goldbraunen Käse-Chips und Kräuter-Dip", "TortelliniSalat": "Schüssel mit Tortellini-Salat, Kirschtomaten, Mozzarella und Rucola",
       "Huehnerfrikassee": "Teller mit Hühnerfrikassee, Champignons, Erbsen, Möhren und Reis", "PumpernickelHaeppchen": "Runde Pumpernickel-Häppchen mit Frischkäse, Gurke und Schinkenröllchen",
       "OfenRisotto": "Teller mit cremigem Pilz-Risotto und Erbsen", "OfenFeta": "Auflaufform mit gebackenem Feta und aufgeplatzten Kirschtomaten",
       "MiniPaprika": "Platte mit halbierten Mini-Paprika, gefüllt mit Frischkäse und Schnittlauch", "Quesadilla": "Goldbraune Quesadilla-Ecken mit Käse, Mais und Bohnen",
       "Neujahrsbrezel": "Große goldbraune Neujahrsbrezel mit Mandelblättchen", "RoteGruetze": "Schale mit Roter Grütze und Vanillesoße"}
def eintrag(platz, zeit, n, f):
    t = D.datetime.fromisoformat(f"{TAG}T{zeit}")
    for h, m in OEFFENTLICH: assert abs((t - t.replace(hour=h, minute=m)).total_seconds()) >= 720, t
    return dict(id=f"T{130 + platz:03d}", rezept=n, test="Jedes Gericht nur einmal. Anfang D (Handlung/Hitze zuerst) oder F (fertiges Gericht zuerst), je fünf; fünf morgens, fünf abends. Nudelsalat, Silvester-Fingerfood und Klassiker",
        variante=f"{f} {plan2912.ERST[n][f]} zuerst, Frage oben + Stimme „{plan2912.HOOK[n].replace('|', ' / ')}“", tageszeit="morgens" if t.hour < 14 else "abends",
        video=f"testreels2912/{n}_{f}.mp4", zeit=t.isoformat(),
        info=dict(autoPublish=True, draft=False, hasNotReadNotes=False, firstCommentText="", media=[HF + f"{n}_{f}.mp4"], mediaAltText=[ALT[n]], providers=[{"network": "instagram"}],
            publicationDate=dict(dateTime=t.isoformat(), timezone="Europe/Berlin"), shortener=False, smartLinkData=dict(ids=[]), text=T[n]["ig"], instagramData=dict(type="TRIAL_REEL", isAiGenerated=True)),
        metricool_id=None, status="wartet auf Go")
def bau(): return [eintrag(i, z, n, f) for i, (z, n, f) in enumerate(PLAN, 1)]
def pruefen(L):
    import einplan2812
    mo = [D.datetime.fromisoformat(f"2026-12-28T{z}") for z, _, _ in einplan2812.PLAN]      # Montag: 10 Plätze
    di = [D.datetime.fromisoformat(x["zeit"]) for x in L]; mx = 0
    for t in di: mx = max(mx, sum(1 for y in mo + di if t - D.timedelta(hours=24) < y <= t))
    for x in L: print(x["id"], x["zeit"][11:16], x["tageszeit"].ljust(7), x["rezept"][:22].ljust(22), x["variante"], f"| Text {len(x['info']['text'])}")
    assert len({x["rezept"] for x in L}) == len(L) == 10 and len({x["zeit"] for x in L}) == 10 and mx <= 20 and all(len(x["info"]["text"]) <= 2200 for x in L)
    assert sorted(x["variante"][0] for x in L) == list("DDDDDFFFFF") and all(set(plan2912.P[x["rezept"]]) == {x["variante"][0]} for x in L)
    assert di == sorted(di) and min((b - a).total_seconds() for a, b in zip(di, di[1:])) >= 20 * 60
    print("höchstens in 24 h:", mx, "| Anzahl", len(L), "| morgens", sum(x["tageszeit"] == "morgens" for x in L), "· abends", sum(x["tageszeit"] == "abends" for x in L)); return L
if __name__ == "__main__":
    json.dump(pruefen(bau()), open(HIER + "/testreels_2912.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
