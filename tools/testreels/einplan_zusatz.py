# -*- coding: utf-8 -*-
# Zeitplan und Metricool-Daten der zusätzlichen Probe-Reels für Fr 25.12. (T076–T080, T086–T090) und Sa 26.12.2026 (T096–T100, T106–T110), erst nach Kevs eigenem Go.
# Aufruf: python3 einplan_zusatz.py   → testreels_zusatz.json
# Je Tag: Sammel-Reel(s) S, drei dritte Schnitte G (Zahl statt Frage oben) und ältere eigene Reels H (neuer Anfang). Die Plätze 6–10 und 16–20 der beiden Tage waren dafür freigehalten.
# Gleiches Gericht mindestens 4 Stunden auseinander, höchstens 20 Probe-Reels in 24 Stunden, mindestens 12 Minuten neben 07:00, 14:00 und 19:00.
import json, os, datetime as D
HIER = os.path.dirname(os.path.abspath(__file__)); HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
import plan_zusatz as P, einplan2512 as A, einplan2612 as B
T = P.texte(); T25, T26 = P.texte("2512"), P.texte("2612")
PLAETZE = {"2512": (A, 70, [(6, "ResteFest", "S"), (7, "CheeseburgerKuchen", "H"), (8, "NudelPizza", "G"), (9, "KuchenNurFuerDich", "S"), (10, "PufferWaffeln", "G"),
                            (16, "FondueBrot", "G"), (17, "MiniMarmor", "H"), (18, "PinguiBowl", "H"), (19, "Gewuerzkuchen", "H"), (20, "PuddingStreusel", "H")]),
           "2612": (B, 90, [(6, "ResteKueche", "S"), (7, "KaesekuchenOhneBoden", "H"), (8, "BananenPancakes", "G"), (9, "DoenerBlech", "H"), (10, "MozzarellaSticks", "G"),
                            (16, "TassenKuchen", "G"), (17, "Mutzen", "H"), (18, "LotusTiramisu", "H"), (19, "MilchschnitteBowl", "H"), (20, "WeisserKalterHund", "H")])}
ALT = {"ResteFest": "Fünf Gerichte aus Resten vom Weihnachtsessen: Kloß-Waffeln, Braten-Burger, Püree-Taler, Spaghetti-Pizza und Stollen aus der Pfanne", "CheeseburgerKuchen": "Cheeseburger-Kuchen aus der Form mit Hack, Gurken und Käse, ein Stück auf dem Teller",
       "KuchenNurFuerDich": "Vier kleine Kuchen für eine Person: Spekulatius-Käsekuchen, Zimtschnecke, Milchschnitte und Pingui in der Form", "MiniMarmor": "Kleiner Marmorkuchen, angeschnitten auf einem weißen Brett",
       "PinguiBowl": "Pingui-Bowl mit Schoko-Biskuit, Milchcreme und Schokoschicht in einer weißen Form", "Gewuerzkuchen": "Zwei Stücke Gewürzkuchen mit Schokoglasur auf einem weißen Teller", "PuddingStreusel": "Ein Stück Pudding-Streuselkuchen auf einem weißen Teller",
       "ResteKueche": "Fünf Gerichte aus Resten: Kartoffelsalat-Auflauf, Gnocchi aus Kloßteig, Toast-Muffins, Bananen-Pancakes und Plätzchen-Crumble", "KaesekuchenOhneBoden": "Hoher Käsekuchen ohne Boden mit goldbrauner Oberfläche, angeschnitten",
       "DoenerBlech": "Döner-Kartoffeln vom Blech mit Hähnchen, Salat, Tomaten und Knoblauchsoße", "Mutzen": "Weiße Schüssel mit Mutzen aus dem Ofen in Zimt und Puder", "LotusTiramisu": "Lotus-Tiramisu in einer weißen Form mit Karamellguss und Keksen",
       "MilchschnitteBowl": "Milchschnitte-Bowl mit Schoko-Biskuit und Milchcreme in einer weißen Form", "WeisserKalterHund": "Weißer Kalter Hund mit Himbeeren, eine Scheibe auf einem Holzbrett"}
TEST = {"S": "Sammel-Reel: mehrere Gerichte in einem Video, Titel oben, je Gericht Name und kcal", "G": "dritter Schnitt: Zahl oben statt Frage, dritte Anfangs-Szene (Vergleich mit D und F über Überspring-Quote und Sehdauer)",
        "H": "älteres eigenes Reel, noch nie als Probe-Reel gelaufen: neuer Anfang (Handlung oder Hitze), Frage oben, gekürzte alte Stimme"}
def eintrag(tag, platz, n, f):
    M, null, _ = PLAETZE[tag]; t = D.datetime.fromisoformat(f"{M.TAG}T{M.ZEITEN[platz - 1]}")
    for h in (7, 14, 19): assert abs((t - t.replace(hour=h, minute=0)).total_seconds()) >= 720, t
    if f == "G": text = {"2512": T25, "2612": T26}[tag][n]["ig"]; alt = M.ALT[n]; oben = P.G[n][1]; erst = P.G[n][3]
    elif f == "H": text = T[n]["ig"]; alt = ALT[n]; oben = P.H[n][5]; erst = P.H[n][6]
    else: text = T[n]["ig"]; alt = ALT[n]; oben = P.S[n]["hook"]; erst = P.S[n]["erst"]
    v = f"testreels{tag}/{n}_{f}.mp4"
    return dict(id=f"T{null + platz:03d}", rezept=n, test=TEST[f], variante=f"{f} {erst} zuerst, oben „{oben.replace('|', ' / ')}“", video=v, zeit=t.isoformat(),
        info=dict(autoPublish=True, draft=False, hasNotReadNotes=False, firstCommentText="", media=[HF + v], mediaAltText=[alt], providers=[{"network": "instagram"}],
            publicationDate=dict(dateTime=t.isoformat(), timezone="Europe/Berlin"), shortener=False, smartLinkData=dict(ids=[]), text=text, instagramData=dict(type="TRIAL_REEL", isAiGenerated=True)), metricool_id=None, status="wartet auf Go")
def bau(): return [eintrag(tag, *x) for tag, (_, _, L) in PLAETZE.items() for x in L]
def pruefen(L):
    fest = [x for d in ("2312", "2412", "2512", "2612") for x in json.load(open(HIER + f"/testreels_{d}.json", encoding="utf-8"))]; alle = sorted(fest + L, key=lambda x: x["zeit"]); mx = 0; ids = [x["id"] for x in alle]; assert len(ids) == len(set(ids))
    zeiten = [D.datetime.fromisoformat(x["zeit"]) for x in alle]
    for i, x in enumerate(alle):
        t = zeiten[i]; n24 = sum(1 for y in zeiten if t - D.timedelta(hours=24) < y <= t); mx = max(mx, n24)
        vor = [k for k in range(i) if alle[k]["rezept"] == x["rezept"]]; ab = (t - zeiten[vor[-1]]).total_seconds() / 3600 if vor else None
        assert ab is None or ab >= 4 or (x not in L and alle[vor[-1]] not in L), (x["id"], ab)          # ältere Tage bleiben, wie sie sind
        if x in L: print(x["id"], x["zeit"][5:16], x["rezept"][:22].ljust(22), x["variante"], f"| Abstand {ab:.1f} h" if vor else "", f"| {n24} in 24 h | Text {len(x['info']['text'])}")
    assert len({x["video"] for x in L}) == len(L) and mx <= 20 and all(len(x["info"]["text"]) <= 2200 for x in L); print("höchstens in 24 h:", mx, "| Anzahl neu:", len(L)); return sorted(L, key=lambda x: x["zeit"])
if __name__ == "__main__":
    json.dump(pruefen(bau()), open(HIER + "/testreels_zusatz.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
