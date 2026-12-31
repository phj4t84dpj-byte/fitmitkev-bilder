# -*- coding: utf-8 -*-
# Schnittpläne Airfryer-Reihe Rezept 2–20 (Mo 28.12.2026). Texte: tools/airfryer/sprechertexte.json (Kev spricht selbst ein; Stimm-Links nur über env STIMMEN).
#   Aufbau wie Rezept 1: Korb auf (1,3 s) · lecker 1 (1,9 s) · lecker 2 bis zum Gericht · Teller bis „nur“ · Korb ruhig bis zur Zubereitung · Zubereitung · „Folge“: Korb (1,5 s) · Korb ruhig bis zum Schluss.
#   Zeiten: A = 0–15 · B = 15–30 · C = 30 ff. (zweite und dritte Datei in „roh“). Alle Ausschnitte auf den 60er-Bögen geprüft, fehlerhafte Stellen ausgelassen.
#   Do 31.12.2026, Kevs Feedback: keine Gabel/kein Pfannenwender am Essen, Form und Brot im Video gleich, ruhige Kamera, Gemüse in Echtzeit → neue Szenen in 3, 4, 7, 8, 10, 12, 14, 16 (Dateien C–F).
#   Schneiden mit AUSGLEICH=0, NACH=1.2.   python3 plan_airfryer_2_20.py > plan_airfryer_2_20.json   ·   python3 plan_airfryer_2_20.py pruefen
import json, os, sys
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"; HIER = os.path.dirname(os.path.abspath(__file__))
T = {int(k): v for k, v in json.load(open(HIER + "/../airfryer/sprechertexte.json", encoding="utf-8")).items()}
NAH, OBEN = [0.10, 0.12, 0.90, 0.92], [0.06, 0.12, 0.94, 1.00]      # näher heran · oberer Rand weg (Hautstreifen am Ärmel)
b = lambda x, y: (15 + x, 15 + y); c = lambda x, y: (30 + x, 30 + y); d4 = lambda x, y: (45 + x, 45 + y); e5 = lambda x, y: (60 + x, 60 + y); f6 = lambda x, y: (75 + x, 75 + y)
# n: (Farbe, [Korb, lecker 1, lecker 2, Teller, Korb ruhig], [(Ausschnitt, Wort, bei dem die nächste Szene beginnt, Dauer oder Ausschnitt), …], weitere Dateien)
P = {
2: ((255,140,66), [(.5,2.6),(3.6,5.6),(6.3,8.6),(8.9,11.3),(11.6,14.9)], [(b(.3,2.3),"12"),(b(2.6,4.4),"Glasnudeln"),(b(5.3,7.3),"Sojasoße"),(b(7.6,9.8),"alles"),(c(.5,1.9),0.75),(c(2.7,4.6),"Folge")], "ABC"),
3: ((255,196,110), [(.5,2.8),(3.2,5.3),c(.05,2.4),(8.6,10.3),(10.7,14.9)], [(b(.4,2.0),"Hähnchen"),(b(2.8,4.7),"Spinat"),(b(5.4,7.1),"Frischkäse-Soße"),(b(7.7,9.7),"Käse"),(b(10.1,12.2),"und"),(b(12.6,14.7),"Folge")], "ABC"),
4: ((255,120,60), [(.3,2.8),(3.7,5.95),(6.4,8.6),(8.9,10.9),(11.1,14.9)], [(b(.1,2.4),"Schinken"),(b(2.8,5.0),"Käse"),(b(5.45,7.1),"zweiten"),(d4(.05,1.7),"Ränder"),(d4(5.55,8.05),"und"),(c(.5,2.9),"in"),(c(4.4,6.9),"Folge")], "ABCD"),
5: ((255,214,120), [(.85,2.8),(4.1,5.85),(6.5,8.4),(8.7,10.8),(11.1,14.9)], [(b(.1,2.0),"Erbsen"),(b(3.0,5.2),"Frischkäse-Soße"),(b(5.6,7.4),"Käse"),(b(7.9,10.3),"und"),(b(10.9,13.2),"Folge")], "AB"),
6: ((255,140,150), [(.5,2.9),(3.3,5.6),(6.0,8.1),(8.5,10.6),(11.0,14.9)], [(b(.1,2.6),"in"),(b(3.0,5.4),"Bohnen"),(b(5.8,7.5),"und"),(b(7.95,10.2),"in"),(b(10.8,13.0),"Folge")], "AB"),
7: ((255,176,92), [(.5,2.8),c(.3,2.9),(6.3,8.8),(9.2,11.7),(12.1,14.9)], [(b(.1,2.8),"Mehl"),(b(3.2,5.4),"ab"),(d4(.3,3.3),"Äpfel"),(d4(5.3,8.3),"und"),(b(10.8,13.0),"Folge")], "ABCD"),
8: ((255,92,72), [c(.55,3.2),c(3.6,5.4),(6.2,8.6),(9.1,11.3),d4(.3,4.8)], [(b(.2,2.8),"Feta"),(b(3.2,5.9),"Form,"),(b(6.4,8.3),"in"),(b(8.6,9.7),"cremig"),(c(3.6,5.4),"Nudeln",NAH),(c(7.4,9.6),"Folge")], "ABCD"),
9: ((134,222,120), [(.5,2.4),(2.7,5.2),(5.6,7.4),(7.7,9.9),(10.3,14.9)], [(b(.1,2.6),"15"),(b(3.0,5.5),"in"),(b(5.9,7.9),"aufbrechen,"),(b(8.2,10.5),"Kräuterquark"),(c(.05,3.3),"Schinkenwürfel"),(c(5.2,9.0),"Folge")], "ABC"),   # 31.12. neu gedreht: Kräuterquark und Schinken auf derselben Kartoffel
10: ((255,150,60), [(.75,2.4),(5.05,6.25),(2.6,4.9),(7.6,9.9),(10.2,14.9)], [(b(2.7,5.1),"Möhren,"),(c(.05,3.3),"Hähnchen"),(b(7.7,9.9),"den"),(b(10.3,12.4),"Folge")], "ABC"),
11: ((255,186,60), [(.5,2.8),(3.3,5.8),(6.2,8.3),(8.7,10.8),(11.2,14.9)], [(b(.1,2.8),"20"),(b(3.2,5.2),"Hack"),(b(6.2,8.8),"drauf"),(b(9.2,11.6),"Käse"),(b(12.1,14.8),"kurz"),((12.0,13.6),"Folge",NAH)], "AB"),
12: ((255,104,84), [(.5,2.4),(2.7,5.2),d4(.3,2.9),(7.7,9.9),c(.1,4.8)], [(b(.1,2.3),"Hähnchen"),(b(2.7,5.1),"einrollen,"),(b(5.5,7.4),"Tomatensoße"),(b(7.7,9.6),"Käse"),(b(9.9,12.2),"und"),(c(6.2,8.7),"Folge")], "ABCD"),
13: ((240,200,50), [(.6,2.8),(3.3,5.9),(6.3,8.9),(9.2,11.6),(12.0,14.9)], [(b(.45,2.7),"Hähnchen"),(b(3.1,5.9),"Senfsoße"),(b(9.15,10.25),"und"),(b(12.35,14.2),"Folge")], "AB"),
14: ((196,140,255), [(.6,2.8),(3.6,5.8),(6.3,8.5),(9.1,11.3),(11.6,14.9)], [(c(.1,3.3),"zu"),(c(3.6,6.8),"Zwetschgen"),(c(7.1,9.2),"Streusel"),(c(10.9,13.9),"und"),(b(11.1,13.5),"Folge")], "ABC"),
15: ((255,90,80), [(.5,2.8),(3.3,5.8),(6.1,8.8),(9.1,11.3),(11.6,14.9)], [(b(.1,2.8),"um"),(b(3.1,6.0),"12"),(b(6.4,8.3),"mit"),(b(9.6,11.7),"Joghurtsoße"),((3.3,5.3),"den",NAH),(b(12.1,14.8),"Folge")], "AB"),
16: ((255,180,40), [(.3,2.8),(3.05,5.8),(8.85,10.8),(6.05,8.5),(11.1,14.8)], [(b(.05,2.8),"Schinken"),(b(3.1,5.8),"Ei"),(b(6.3,8.8),"Käse"),(b(9.05,11.8),"und"),(b(12.05,14.5),"Folge")], "EF"),   # 31.12. nach Kevs Feedback ganz neu (Dateien E, F): keine Gabel am Ei, Toast in jeder Szene quadratisch
17: ((255,214,140), [(.3,2.8),(3.3,5.3),(5.6,7.8),(8.1,10.0),c(.3,4.9)], [(b(.1,2.2),"Schinken"),(b(2.6,4.8),"Frischkäse-Soße"),(b(5.35,7.2),"Käse"),(b(7.6,10.0),"und"),(b(10.6,12.8),"Folge")], "ABC"),   # 31.12. neu gedreht: Scheiben statt Spalten im Korb
18: ((255,190,90), [(1.3,2.9),(3.5,5.8),(6.1,8.3),(8.6,11.0),(11.4,14.9)], [(b(.1,2.8),"in"),(b(3.35,5.6),"12"),(b(5.9,7.8),"mit"),(b(8.5,10.4),"Soße"),(b(10.85,12.5),"Brötchen,"),(b(13.0,14.8),"Folge")], "AB"),
19: ((150,230,110), [(.3,2.8),(4.3,5.85),(6.3,8.8),(9.1,11.0),c(2.6,4.8)], [(b(.1,2.4),"Schinken"),(b(3.1,5.3),"Frischkäse-Soße"),(b(5.6,7.5),"Käse"),(b(7.85,10.5),"und"),(b(12.0,14.0),"Folge")], "ABC"),
20: ((120,220,140), [(1.1,2.35),(2.7,5.0),(5.4,7.4),(7.6,9.8),(13.3,14.9)], [(b(.05,1.45),"Eier,"),(b(2.85,5.5),"Taler"),(b(5.9,8.3),"Käse"),(b(8.6,10.8),"und"),(b(11.35,13.2),"Folge")], "AB"),
22: ((255,232,80), [(.5,2.8),(3.2,5.4),(5.8,7.8),(8.2,10.3),(10.8,14.9)], [(b(.1,2.0),"ab"),(b(5.6,6.9),"Hähnchen"),(b(7.55,9.6),"Zitrone",OBEN),(b(10.1,12.2),"und"),(b(12.6,14.7),"Folge")], "AB"),
23: ((255,98,80), [(.4,2.8),(3.05,4.3),(6.1,8.5),(8.8,10.8),(11.9,14.9)], [(b(.1,2.4),"Spinat"),(b(2.8,5.0),"Tomaten"),(b(5.4,7.3),"Käse"),(b(9.85,12.3),"in"),(b(13.75,14.9),"Folge")], "AB"),
}
NUR = {20: ((2.7, 4.6), NAH)}      # Rezept 20: Korb ruhig ist nur 1,6 s fehlerfrei → bei „nur 435 Kalorien“ die Käsefäden näher
BIS3 = {3: 12, 6: 12}               # langer Name: lecker 2 läuft ein Wort länger
ENDE2 = {20: ((7.7, 9.7), 1.4)}     # zusätzliche Szene vor dem Schlussbild
SCHLUSS = {19: ((9.4, 11.8), NAH)}  # Rezept 19: Teller statt Korb (im ruhigen Korb liegen teils Penne statt Spiralnudeln)
ROH = {22: "R004k", 23: "R005k", 4: "R004t", 5: "R005t"}      # Di 29.12.: Nr. 4 und 5 neu (Toasties, Tortellini), die alten sind jetzt 22 und 23
CROP2 = {19: [0.0, 0.0, 0.80, 0.80]}    # Rezept 19, lecker 1: unten rechts liegen Penne im Auflauf → wegschneiden
def job(n):
    farbe, (a1, a2, a3, a4, a5), prep, dateien = P[n]; w = T[n].split(); nur = w.index("nur"); start = next(i for i in range(nur, len(w)) if w[i][-1] == ".") + 1; r = lambda q: [round(q[0], 2), round(q[1], 2)]
    t = [dict(q=r(a1), d=1.3), dict(q=r(a2), d=round(min(1.9, (a2[1] - a2[0]) * 1.15), 2)), dict(q=r(a3), bis=BIS3.get(n, 11)), dict(q=r(a4), bis=nur)]
    if n in CROP2: t[1]["crop"] = CROP2[n]
    q, crop = NUR.get(n, ((a5[0], min(a5[1], a5[0] + 3.1)), None)); t.append(dict(q=r(q), bis=start, **({"crop": crop} if crop else {}))); pos = start
    for q, bis, *mehr in prep:
        p = dict(q=r(q))
        if isinstance(bis, float): p["d"] = bis
        else: pos = w.index(bis, pos + 1); p["bis"] = pos
        for m in mehr: p["crop"] = m
        t.append(p)
    t.append(dict(q=r(a1), d=1.5))
    if n in ENDE2: t.append(dict(q=r(ENDE2[n][0]), d=ENDE2[n][1]))
    t.append(dict(q=r(SCHLUSS[n][0]), bis="ende", crop=SCHLUSS[n][1]) if n in SCHLUSS else dict(q=r((max(a5[0], a5[1] - 2.6), a5[1])), bis="ende"))
    assert w[pos] == "Folge", (n, w[pos])
    for p in t: p.setdefault("halt", "anfang")
    show = {"einfach": True, "titel_ende": 3.9, "farbe": list(farbe), "titel": [["100", "Sattmacher"], ["Airfryer", "Rezepte"], ["ohne", "viel", "Schnickschnack"]], "zahl": f"{n} von 100", "titel_bis": 11, "ut_ab": 7}
    return {"name": f"Airfryer{n:03d}", "titel": f"{n} von 100 · {' '.join(w[11:nur]).rstrip(',')}", "roh": [HF + f"airfryer/roh/{ROH.get(n, f'R{n:03d}k')}_{x}.mp4" for x in dateien], "voice": None, "text": T[n], "ziel": "airfryer/fertig", "fassungen": {"D": {"teile": t, "show": show, "art": "Airfryer-Reihe"}}}
if __name__ == "__main__":
    J = [job(n) for n in P]
    if len(sys.argv) > 1:       # grobe Probe ohne Stimme: Wortdauer nach Länge geschätzt (rund 18 s je Rezept)
        for j in J:
            w = j["text"].split(); g = [0.13 + 0.047 * len(x) + (0.22 if x[-1] in ".:" else 0.1 if x[-1] == "," else 0) for x in w]; s = [0.35 + sum(g[:i]) for i in range(len(w))]; ende = 0.35 + sum(g); t = 0
            for k, p in enumerate(j["fassungen"]["D"]["teile"]):
                e = t + p["d"] if "d" in p else ende + 1.2 if p["bis"] == "ende" else s[p["bis"]] - 0.05; D = e - t; L = p["q"][1] - p["q"][0]
                if D < 0.5 or D / L > 1.3: print(j["name"], "Teil", k, f"{D:.2f} s aus {L:.2f} s", p)
                t = e
            print(j["name"], f"{t:.1f} s", len(j["fassungen"]["D"]["teile"]), "Szenen")
    else: print(json.dumps(J, ensure_ascii=False))
