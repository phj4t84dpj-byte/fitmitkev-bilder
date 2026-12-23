# -*- coding: utf-8 -*-
# Schnittplan der zusätzlichen Probe-Reels für Fr 25.12. und Sa 26.12.2026 (Kev 23.12., 14:21: „Go“ zu 0 Credits) für tools/testreels/fassungen.py und tools/testreels/sammel.py.
#   H = ältere eigene Reels neu geschnitten: Handlung oder Hitze zuerst, kurze Frage oben, alte Tonspur ("ton_aus"), gekürzt und 5–6 % schneller
#   G = dritter Schnitt der neuen Gerichte: dritte Anfangs-Szene (Handlung), oben die Zahl statt der Frage, gleiche Stimme wie Fassung D
#   S = Sammel-Reel aus mehreren Gerichten (Sätze aus vorhandenen Aufnahmen; Stimm-Links stehen in einer privaten Datei, nicht im Repo)
# So wenig Hände wie möglich: wo im alten Rohvideo Hände sind, wird der Ausschnitt so gelegt, dass sie nicht zu sehen sind.
#   python3 plan_zusatz.py > plan_zusatz.json      (H und G)        python3 plan_zusatz.py sammel  → plan_sammel.json (S)
#   python3 plan_zusatz.py sammelton → plan_sammelton.json: fertige Sammel-Reels neu schneiden, Ton bleibt (dann fassungen.py statt sammel.py, NACH=1.2)
#   python3 plan_zusatz.py probe                   rechnet Dauer und Tempo je Szene mit den gemessenen Zeiten nach (ZEIT)
import json, sys, os
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
HIER = os.path.dirname(os.path.abspath(__file__))
def s(a, b, bis=None, halt="ganz", crop=None, d=None, zeit=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("d", d), ("zeit", zeit), ("halt", halt), ("crop", crop)):
        if v is not None: p[k] = v
    return p
E, ENDE, SCHLUSS = "ende", "ende", "schluss"
NAH = [0.10, 0.16, 0.90, 0.96]   # zweite Verwendung einer Szene, näher heran
def voll(r): return r if r.startswith("http") else HF + r
# Pingui-Bowl: In BEIDEN Schluss-Szenen des alten Videos (0,0–3,0 und 13,3–14,6 s) fehlt vorne ein Stück der Porzellanschale. Kev 23.12., 15:35: „sieht sowas von ai slop fake aus“ → nie wieder benutzen.
# Stattdessen das echte Rezeptfoto mit langsamer Fahrt (tools/testreels/foto_szene.py): 0–2 s weiter, 2–6 s näher.
PINGUI_FOTO = "https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/tools/testreels/szenen/pingui_foto.mp4"
# ---------------- H: ältere Reels ----------------
# Name: Rohvideo, Tonspur, Abschnitte der Tonspur (Sekunden), Tempo, Ordner, Frage oben, erste Szene, Teile
H = {
 # 0 Cheeseburger 1 als 2 Kuchen. 3 Schau 4 dir 5 dieses 6 Stück 7 an. 8 Hack 9 mit 10 Zwiebeln 11 drauf, 12 dann 13 ein 14 Guss 15 aus 16 Ei, 17 Skyr 18 und 19 Senf. 20 Gurken 21 und 22 Käse 23 obendrauf, 24 ab 25 in 26 den 27 Ofen. 28 Nur 29 265 30 Kalorien 31 pro 32 Stück.
 "CheeseburgerKuchen": ("topreels/CheeseburgerKuchen2.mp4", "topreels/CheeseburgerKuchen2_Kev_voiceover.mp4", [[0, 3.2], [5.58, 15.0]], 1.06, "testreels2512", "Lust auf Burger?|Ab in die Form!", "Käse bräunt im Ofen",
  [s(11.25, 12.42, 3), s(0.7, 3.15, 8), s(5.70, 6.52, 12), s(6.56, 8.42, 20), s(8.55, 9.2, 23, crop=[0.08, 0.40, 0.66, 0.98]), s(9.5, 10.2, 24, crop=[0.12, 0.40, 0.70, 0.98]), s(11.35, 12.42, 28, crop=NAH), s(12.58, 14.97, SCHLUSS)]),
 # 0 Omas 1 Gewürzkuchen 2 vom 3 Blech, 4 saftig 5 durch 6 Apfelmus 7 und 8 Skyr. 9 Eier 10 schaumig 11 schlagen, 12 Skyr 13 und 14 Apfelmus 15 rein, 16 dann 17 Mehl, 18 Kakao 19 und 20 Lebkuchengewürz. 21 Aufs 22 Blech 23 und 24 20 25 Minuten 26 backen. 27 Schokolade 28 drüber. 29 Ein 30 Stück 31 hat 32 nur 33 110 34 Kalorien.
 "Gewuerzkuchen": ("reels07/Gewuerzkuchen.mp4", "reels07/Gewuerzkuchen_voiceover.mp4", None, 1.06, "testreels2512", "Lebkuchengewürz übrig?|Ab in den Kuchen!", "Schokolade fließt",
  [s(10.56, 11.72, 4), s(1.4, 2.95, 9), s(3.82, 4.76, 12), s(4.84, 6.15, 16, crop=[0.10, 0.10, 0.90, 0.90]), s(6.2, 7.9, d=1.66, crop=[0.10, 0.12, 0.90, 0.92]), s(8.28, 9.1, 21, crop=[0.0, 0.34, 0.64, 0.98]), s(9.17, 10.53, 27, crop=[0.0, 0.28, 0.70, 0.98]), s(10.6, 11.72, 29, crop=NAH), s(2.0, 3.6, 32, crop=NAH), s(13.28, 14.97, SCHLUSS)]),
 # 0 Pudding-Streuselkuchen 1 vom 2 Blech. 3 Nur 4 155 5 Kalorien 6 pro 7 Stück. 8 Der 9 Pudding 10 ist 11 mit 12 Skyr 13 gestreckt.      (Tonspur ohne „Rezept im ersten Kommentar“)
 "PuddingStreusel": ("topreels/PuddingStreusel.mp4", "topreels/PuddingStreusel_voiceover.mp4", [[0, 6.62], [8.42, 9.98]], 1.04, "testreels2512", "Lust auf Streuselkuchen?|Ab aufs Blech!", "Pudding fließt aufs Blech",
  [s(2.46, 3.93, 3), s(4.55, 5.6, 5, crop=[0.0, 0.47, 0.53, 1.0]), s(6.24, 7.6, 8), s(2.6, 3.93, 12, crop=NAH), s(7.72, 9.97, SCHLUSS)]),
 # 0 Marmorkuchen 1 wie 2 bei 3 Oma, 4 nur 5 für 6 dich. 7 Haferflocken, 8 Skyr, 9 Ei 10 und 11 Vanille 12 verrühren. 13 Die 14 Hälfte 15 in 16 die 17 Form, 18 den 19 Rest 20 mit 21 Kakao 22 drauf. 23 Einmal 24 durchziehen, 25 20 26 Minuten 27 backen. 28 Der 29 ganze 30 Kuchen 31 nur 32 330 33 Kalorien.
 # Rohvideo 12,3–14,4 s nie benutzen: Der Löffel verschwindet, das Stück schwebt frei und der Kuchen bleibt trotzdem ganz. Nur 11,07–12,27 (Löffel drückt hinein) und 14,47–14,97 (ganzer Kuchen).
 "MiniMarmor": ("fmkreels/MarmorkuchenBowl.mp4", "fmkreels/MiniMarmorkuchen_Kev_voiceover.mp4", None, 1.06, "testreels2512", "Ganzer Kuchen zu viel?|Back nur einen kleinen!", "Kuchen geht im Ofen auf",
  [s(9.57, 11.02, 4), s(14.47, 14.97, zeit=3.22), s(0.02, 1.66, zeit=4.92, crop=[0.0, 0.30, 0.68, 0.98]), s(1.74, 3.26, zeit=6.42), s(3.32, 4.22, zeit=7.33), s(4.32, 5.45, 22, crop=[0.0, 0.36, 0.62, 0.98]), s(5.57, 6.72, 23), s(7.2, 8.7, 25, crop=[0.10, 0.42, 0.66, 0.98]), s(9.6, 11.02, 28, crop=NAH), s(11.07, 12.27, 32), s(14.47, 14.97, SCHLUSS, crop=[0.14, 0.26, 0.80, 0.92])]),
 # 0 Pingui 1 als 2 Bowl, 3 nur 4 für 5 dich. 6 Unten 7 Schoko-Biskuit, 8 dann 9 dicke 10 Milchcreme 11 aus 12 Skyr 13 und 14 obendrauf 15 eine 16 knackige 17 Schokoschicht. 18 Die 19 ganze 20 Bowl 21 hat 22 nur 23 400 24 Kalorien.
 "PinguiBowl": (["reels1112/PinguiBowl_ohneHand.mp4", PINGUI_FOTO], "reels1112/PinguiBowl_voiceover.mp4", [[0, 12.35]], 1.0, "testreels2512", "Lust auf Pingui?|Ab in die Bowl!", "Schokolade fließt über die Creme",
  [s(10.45, 13.15, 6), s(6.1, 7.9, 8), s(8.45, 10.35, 13), s(10.5, 13.15, 18, crop=NAH), s(15.05, 16.0, 21), s(17.05, 20.3, SCHLUSS)]),
 # 0 Döner 1 vom 2 Blech, 3 ganz 4 ohne 5 Brot. 6 Kartoffeln 7 würfeln, 8 würzen, 9 aufs 10 Blech. 11 Hähnchen 12 mit 13 Dönergewürz 14 dazu 15 und 16 ab 17 in 18 den 19 Ofen. 20 Skyr 21 mit 22 Knoblauch 23 wird 24 zur 25 Soße. 26 Salat, 27 Tomate, 28 Zwiebel 29 drauf, 30 nur 31 355 32 Kalorien.
 "DoenerBlech": ("fmkreels/DoenerKartoffeln.mp4", "fmkreels/DoenerKartoffeln_Kev_voiceover.mp4", None, 1.06, "testreels2612", "Lust auf Döner?|Ab aufs Blech!", "Soße läuft über das Blech",
  [s(11.36, 13.3, 6), s(1.70, 2.66, 8, crop=[0.44, 0.10, 0.98, 0.64]), s(3.62, 4.2, 9, crop=[0.15, 0.07, 0.68, 0.60]), s(4.24, 4.97, 11, crop=[0.07, 0.07, 0.93, 0.93]), s(6.31, 7.2, 14, crop=[0.0, 0.28, 0.70, 0.98]), s(8.05, 9.6, 20, crop=[0.12, 0.02, 0.86, 0.76]), s(9.74, 11.27, 26, crop=[0.0, 0.15, 0.66, 0.81]), s(11.34, 13.1, 30, crop=NAH), s(13.1, 14.97, SCHLUSS)]),
 # 0 Mutzen 1 wie 2 von 3 der 4 Kirmes, 5 aber 6 ohne 7 Fritteuse. 8 Quark, 9 Eier 10 und 11 Vanille 12 verrühren, 13 Mehl 14 und 15 Backpulver 16 dazu. 17 Kleine 18 Häufchen 19 aufs 20 Blech 21 und 22 ab 23 in 24 den 25 Ofen. 26 Noch 27 warm 28 in 29 Zimt 30 wälzen. 31 Nur 32 60 33 Kalorien 34 pro 35 Stück.
 "Mutzen": ("fmkreels/Mutzen.mp4", "fmkreels/Mutzen_Kev_voiceover.mp4", None, 1.06, "testreels2612", "Lust auf Mutzen?|Ab in den Ofen!", "Mutzen gehen im Ofen auf",
  [s(6.9, 9.5, 5), s(10.36, 11.86, 8), s(0.05, 2.2, 13), s(2.25, 4.03, 17, crop=[0.0, 0.18, 0.82, 1.0]), s(4.2, 6.0, 21, crop=[0.0, 0.26, 0.70, 0.96]), s(8.2, 10.2, 26, crop=NAH), s(10.38, 11.86, 31, crop=NAH), s(13.3, 14.97, SCHLUSS, crop=[0.06, 0.51, 0.55, 1.0])]),
 # 0 Lotus-Tiramisu 1 aus 2 der 3 Form, 4 cremig 5 und 6 ohne 7 Backen. 8 Kekse 9 kurz 10 in 11 Kaffee 12 tauchen, 13 Creme 14 aus 15 Quark 16 und 17 Skyr 18 darauf, 19 noch 20 eine 21 Schicht. 22 Obendrauf 23 warme 24 Lotus-Creme. 25 Ein 26 Stück 27 hat 28 nur 29 195 30 Kalorien.
 "LotusTiramisu": ("reels07/LotusTiramisu.mp4", "reels07/LotusTiramisu_voiceover.mp4", None, 1.06, "testreels2612", "Dessert für Silvester?|Einfach schichten!", "Lotus-Creme fließt",
  [s(9.76, 11.46, 4), s(2.42, 3.66, 8, crop=[0.04, 0.06, 0.88, 0.90]), s(4.0, 4.78, 11, crop=[0.18, 0.28, 0.74, 0.84]), s(5.4, 6.2, 13, crop=[0.0, 0.40, 0.60, 1.0]), s(6.2, 6.84, 17), s(7.24, 7.9, 19, crop=[0.0, 0.36, 0.64, 1.0]), s(8.0, 8.78, 22), s(10.0, 11.46, 24, crop=NAH), s(11.5, 12.45, 25), s(9.9, 11.46, 30, crop=[0.14, 0.26, 0.80, 0.92]), s(2.35, 3.72, SCHLUSS)]),
 # 0 Käsekuchen 1 ohne 2 Boden, 3 so 4 wie 5 bei 6 Oma. 7 Quark, 8 Skyr, 9 Eier 10 und 11 Vanillepudding 12 glatt 13 rühren, 14 in 15 die 16 Form 17 und 18 ab 19 in 20 den 21 Ofen. 22 Ein 23 Stück 24 hat 25 nur 26 110 27 Kalorien 28 statt 29 290.
 "KaesekuchenOhneBoden": ("reels0912/KaesekuchenOhneBoden.mp4", "reels0912/KaesekuchenOhneBoden_v4_voiceover.mp4", [[0, 13.2]], 1.0, "testreels2612", "Käsekuchen ohne Boden?|Alles in eine Schüssel!", "Kuchen bräunt im Ofen",
  [s(11.3, 13.15, 4), s(13.35, 14.45, 7), s(3.52, 5.85, 12), s(6.02, 7.6, 14), s(9.28, 11.15, 18), s(11.9, 13.15, 22, crop=NAH), s(1.5, 3.42, 28), s(13.32, 14.97, SCHLUSS, crop=[0.0, 0.16, 0.84, 1.0])]),
 # 0 Milchschnitte 1 als 2 Bowl, 3 nur 4 für 5 dich. 6 Unten 7 saftiger 8 Schoko-Biskuit, 9 oben 10 kühle 11 Milchcreme 12 aus 13 Skyr 14 mit 15 einem 16 Hauch 17 Honig. 18 Die 19 ganze 20 Bowl 21 hat 22 nur 23 335 24 Kalorien.
 "MilchschnitteBowl": ("reels1212/MilchschnitteBowl.mp4", "reels1212/MilchschnitteBowl_voiceover.mp4", [[0, 12.75]], 1.0, "testreels2612", "Lust auf Milchschnitte?|Ab in die Bowl!", "Creme fällt auf den Biskuit",
  [s(7.12, 9.3, 3), s(10.1, 11.9, 6), s(4.5, 6.95, 9), s(7.15, 8.9, 12, crop=NAH), s(8.9, 9.95, 14), s(10.4, 12.2, 18, crop=NAH), s(12.4, 13.9, 22), s(0.7, 3.86, SCHLUSS)]),
 # 0 Weißer 1 Kalter 2 Hund 3 mit 4 Beeren. 5 Butterkekse, 6 eine 7 Creme 8 aus 9 Skyr 10 und 11 weißer 12 Schokolade 13 und 14 Himbeeren 15 schichten. 16 Über 17 Nacht 18 kalt 19 stellen. 20 Nur 21 135 22 Kalorien 23 pro 24 Scheibe.
 "WeisserKalterHund": ("reels0912/WeisserKalterHund.mp4", "reels0912/WeisserKalterHund_v4_voiceover.mp4", [[0, 12.4]], 1.0, "testreels2612", "Kalter Hund in Weiß?|Mit Beeren noch besser!", "Himbeeren fallen in die Form",
  [s(7.5, 9.35, 5), s(9.47, 10.5, 6), s(4.4, 7.2, 13), s(8.3, 9.38, 16, crop=NAH), s(10.5, 11.92, 20), s(12.1, 13.9, 22, crop=[0.0, 0.22, 0.74, 0.96]), s(0.1, 3.55, SCHLUSS)])}
# ---------------- G: dritter Schnitt, Zahl statt Frage (Ton wie Fassung D) ----------------
G = {
 # 0 Nudeln übrig? 2 Mach Pizza draus. 5 Spaghetti mit Ei und Käse mischen, 11 ab in die Pfanne und knusprig braten. 18 Tomatensoße, 19 Schinken, Käse drauf. 22 Ein Stück hat 25 nur 325 Kalorien.
 "NudelPizza": ("2512", "325 statt 560|Kalorien pro Stück", "325", "Pizza wird geschnitten",
  [s(10.4, 11.9, 2), s(0.4, 2.45, 5), s(2.55, 4.95, 11), s(5.02, 7.42, 18), s(7.55, 8.9, 19), s(8.97, 10.18, 22), s(10.9, 11.92, 25, "ganz", NAH), s(12.2, 14.95, ENDE)]),
 # 0 Kartoffelpuffer ohne Fettspritzer. 3 Kartoffeln reiben, 5 Ei und Haferflocken dazu, 9 ab ins Waffeleisen. 12 Außen knusprig, 14 innen weich, 16 dazu Apfelmus. 18 Eine Waffel hat 21 nur 140 Kalorien.
 "PufferWaffeln": ("2512", "140 statt 240|Kalorien pro Waffel", "140", "Teig fällt ins Waffeleisen",
  [s(5.26, 7.45, 3), s(2.53, 5.17, 9), s(7.53, 10.3, 12), s(0.05, 2.45, 16), s(10.5, 12.42, 21), s(12.55, 13.72, d=1.2), s(14.0, 14.97, ENDE)]),
 # 0 Käsefondue ohne Topf. 3 Brot aushöhlen, 5 Frischkäse, Käse und Milch verrühren, 10 hinein damit und 13 ab in den Ofen. 17 Brotwürfel eintunken, fertig. 20 Eine Portion hat 23 nur 305 Kalorien.
 # Rohvideo: bei 6,3 s werden zweimal Rühren ineinander geblendet (doppelter Schüsselrand) → aussparen
 "FondueBrot": ("2512", "305 statt 900|Kalorien pro Portion", "305", "Käse fließt ins Brot",
  [s(7.83, 10.05, 3), s(3.3, 5.1, 5), s(5.24, 6.12, d=0.92), s(6.5, 7.7, 10), s(8.2, 9.6, 13, "ganz", NAH), s(0.05, 2.45, 17), s(10.27, 12.38, 20), s(12.5, 14.97, ENDE)]),
 # 0 Bananen zu braun? 3 Ab in die Pfanne. 7 Zerdrücken, 8 Eier und Haferflocken dazu, 12 klein und 14 dick ausbacken. 16 Himbeeren und Honig drauf. 20 Ein Pancake hat 23 nur 105 Kalorien.
 # Rohvideo: 8,95–9,2 s Überblendung (doppelte Kelle), 1,35–1,9 s durchsichtiger Pfannenwender, 13,6–13,9 s springt das Stück heraus → aussparen
 "BananenPancakes": ("2612", "105 statt 180|Kalorien pro Pancake", "105", "Teig fließt in die Pfanne",
  [s(7.7, 8.93, d=1.30), s(9.24, 10.1, 3), s(0.05, 1.32, 7), s(3.6, 4.9, 8), s(5.0, 7.4, 12), s(7.9, 8.93, 14, "ganz", NAH), s(0.7, 1.32, d=0.5, crop=NAH), s(1.95, 2.47, 16, "ganz", NAH), s(10.3, 12.45, 23), s(12.5, 13.62, d=1.3), s(13.95, 14.97, ENDE)]),
 # 0 Mozzarella-Sticks ohne Fritteuse. 3 Käse in Streifen schneiden, 7 erst in Ei, 10 dann in Cornflakes wälzen. 14 Einfrieren und 16 knusprig backen. 18 Ein Stick hat 21 nur 100 Kalorien.
 "MozzarellaSticks": ("2612", "100 statt 160|Kalorien pro Stick", "100", "Rollen in Cornflakes",
  [s(7.55, 9.85, 3), s(2.6, 4.9, 7), s(5.9, 7.4, 10), s(8.2, 9.85, 14, "ganz", NAH), s(0.05, 2.45, 18), s(10.1, 12.0, 21), s(12.35, 14.97, ENDE)]),
 # 0 Lust auf Kuchen? 3 Ab in die Mikrowelle. 7 Mehl, Kakao, 9 Ei und 11 Skyr verrühren, 13 Schokolade in die Mitte, 17 90 Sekunden warten. 20 Die ganze Tasse hat 24 nur 335 Kalorien.
 "TassenKuchen": ("2612", "335 statt 560|Kalorien pro Tasse", "335", "Schokolade fällt in den Teig",
  [s(7.5, 9.32, 3), s(0.05, 2.45, 7), s(2.65, 4.05, 9), s(4.25, 4.9, 11), s(5.4, 7.2, 13), s(7.9, 9.32, 17, "ganz", NAH), s(1.0, 2.45, 20, "ganz", NAH), s(10.4, 11.9, 24), s(12.35, 14.97, ENDE)])}
# ---------------- S: Sammel-Reels ----------------
# Schnipsel: (Gericht, erstes Wort, letztes Wort, Anzeige, Pause danach). Rohvideos stehen in dieser Reihenfolge hintereinander (jedes "laenge" Sekunden).
S = {
 "ResteFest": dict(ziel="testreels2512", tempo=1.08, hook="5 Reste vom Fest?|5 neue Gerichte!", hook_dauer=2.1, laenge=15.0, erst="Kloß im Waffeleisen",
  roh=["testreels2212/roh/KlossWaffeln_rein.mp4", "testreels2512/roh/BratenBurger.mp4", "testreels2512/roh/PuereeTaler.mp4", "testreels2512/roh/NudelPizza.mp4", "testreels2512/roh/StollenRitter.mp4"],
  schnipsel=[("KlossWaffeln", 0, 9, "Wusstest du, dass übrige Klöße im Waffeleisen richtig knusprig werden?", 0.30), ("BratenBurger", 0, 4, "Braten übrig? Ab ins Brötchen.", 0.28),
             ("PuereeTaler", 0, 1, "Püree übrig?", 0.10), ("PuereeTaler", 10, 13, "Ab in die Pfanne.", 0.28), ("NudelPizza", 0, 4, "Nudeln übrig? Mach Pizza draus.", 0.28), ("StollenRitter", 0, 5, "Stollen übrig? Ab in die Pfanne.", 0.0)],
  # 0 Wusstest 1 du, 2 dass 3 übrige 4 Klöße 5 im 6 Waffeleisen 7 richtig 8 knusprig 9 werden? 10 Braten 11 übrig? 12 Ab 13 ins 14 Brötchen. 15 Püree 16 übrig? 17 Ab 18 in 19 die 20 Pfanne. 21 Nudeln 22 übrig? 23 Mach 24 Pizza 25 draus. 26 Stollen 27 übrig? 28 Ab 29 in 30 die 31 Pfanne.
  teile=[s(6.2, 8.7, 6), s(9.32, 11.15, 10), s(15.1, 17.2, 12), s(26.55, 27.42, 15), s(33.1, 34.6, d=0.74), s(30.2, 31.5, d=0.74), s(42.9, 44.9, 21), s(47.75, 49.5, 23), s(58.05, 59.9, 26), s(62.8, 64.4, 28), s(60.2, 61.5, d=0.80), s(70.48, 72.6, ENDE)],
  tafeln=[("Kloß-Waffeln|360 kcal", "360", 6, 10), ("Braten-Burger|450 kcal", "450", 10, 15), ("Püree-Taler|120 kcal", "120", 15, 21), ("Spaghetti-Pizza|325 kcal", "325", 21, 26), ("Stollen aus der Pfanne|320 kcal", "320", 26, None)]),
 "KuchenNurFuerDich": dict(ziel="testreels2512", tempo=1.05, hook="Lust auf Kuchen?|4 Mal nur für dich!", hook_dauer=1.5, laenge=20.0, erst="Käsekuchen-Creme fließt",
  roh=["topreels/SpekKaeseBowl.mp4", "topreels/ZimtschneckenBowl.mp4", "reels1212/MilchschnitteBowl.mp4", "reels1112/PinguiBowl_ohneHand.mp4", PINGUI_FOTO],
  schnipsel=[("SpekKaeseBowl", 0, 3, "Spekulatius-Käsekuchen, nur für dich.", 0.45), ("ZimtschneckenBowl", 0, 6, "Eine Zimtschnecke als Bowl, nur für dich.", 0.30), ("MilchschnitteBowl", 0, 5, "Milchschnitte als Bowl, nur für dich.", 0.30), ("PinguiBowl", 0, 5, "Pingui als Bowl, nur für dich.", 0.0)],
  # 0 Spekulatius-Käsekuchen, 1 nur 2 für 3 dich. 4 Eine 5 Zimtschnecke 6 als 7 Bowl, 8 nur 9 für 10 dich. 11 Milchschnitte 12 als 13 Bowl, 14 nur 15 für 16 dich. 17 Pingui 18 als 19 Bowl, 20 nur 21 für 22 dich.
  teile=[s(9.12, 10.92, 1), s(1.95, 2.98, 4), s(33.0, 35.5, 7), s(35.75, 36.9, 11, crop=[0.0, 0.24, 0.72, 0.96]), s(47.12, 49.9, 14), s(41.6, 43.9, 17), s(70.45, 73.1, 20), s(82.05, 84.9, ENDE)],
  tafeln=[("Spekulatius-Käsekuchen|450 kcal", "450", 1, 4), ("Zimtschnecken-Bowl|435 kcal", "435", 4, 11), ("Milchschnitte-Bowl|335 kcal", "335", 11, 17), ("Pingui-Bowl|400 kcal", "400", 17, None)]),
 "ResteKueche": dict(ziel="testreels2612", tempo=1.08, hook="Kühlschrank voller Reste?|5 neue Gerichte!", hook_dauer=1.5, laenge=15.0, erst="Auflauf bräunt im Ofen",
  roh=["testreels2612/roh/KartoffelsalatAuflauf.mp4", "testreels2612/roh/KlossteigGnocchi.mp4", "testreels2612/roh/ToastMuffins.mp4", "testreels2612/roh/BananenPancakes.mp4", "testreels2612/roh/PlaetzchenCrumble.mp4"],
  schnipsel=[("KartoffelsalatAuflauf", 0, 5, "Kartoffelsalat übrig? Ab in den Ofen.", 0.55), ("KlossteigGnocchi", 0, 4, "Kloßteig übrig? Mach Gnocchi draus.", 0.28), ("ToastMuffins", 0, 4, "Toast übrig? Ab ins Muffinblech.", 0.28),
             ("BananenPancakes", 0, 6, "Bananen zu braun? Ab in die Pfanne.", 0.28), ("PlaetzchenCrumble", 0, 5, "Plätzchen übrig? Ab auf die Beeren.", 0.0)],
  # 0 Kartoffelsalat 1 übrig? 2 Ab 3 in 4 den 5 Ofen. 6 Kloßteig 7 übrig? 8 Mach 9 Gnocchi 10 draus. 11 Toast 12 übrig? 13 Ab 14 ins 15 Muffinblech. 16 Bananen 17 zu 18 braun? 19 Ab 20 in 21 die 22 Pfanne. 23 Plätzchen 24 übrig? 25 Ab 26 auf 27 die 28 Beeren.
  teile=[s(0.1, 2.4, 3), s(12.35, 14.6, 6), s(17.6, 19.9, 8), s(15.1, 17.35, 11), s(30.1, 32.4, 13), s(42.7, 44.9, 16), s(48.1, 49.9, 19), s(45.22, 46.36, 23), s(60.4, 62.1, 25), s(66.2, 67.95, 28), s(70.3, 72.6, ENDE)],
  tafeln=[("Kartoffelsalat-Auflauf|445 kcal", "445", 3, 6), ("Gnocchi aus Kloßteig|435 kcal", "435", 6, 11), ("Toast-Muffins|210 kcal", "210", 11, 16), ("Bananen-Pancakes|105 kcal", "105", 16, 23), ("Plätzchen-Crumble|315 kcal", "315", 23, None)])}
def texte(d=None):
    return json.load(open(HIER + ("/tr_zusatz_texte.json" if d is None else f"/tr{d}_texte.json"), encoding="utf-8"))
def jobs():
    T = texte(); L = []
    for n, (roh, ton, stuecke, tempo, ziel, hook, erst, teile) in H.items():
        j = {"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": [voll(r) for r in roh] if isinstance(roh, list) else voll(roh), "ton_aus": HF + ton, "ton_tempo": tempo, "text": T[n]["sprecher"], "ziel": ziel,
             "fassungen": {"H": {"teile": teile, "hook": hook, "art": f"{erst} zuerst · Frage oben + Stimme"}}}
        if stuecke: j["ton_teile"] = stuecke
        L.append(j)
    for n, (tag, hook, gelb, erst, teile) in G.items():
        t = texte(tag)[n]; L.append({"name": n, "bogen_name": f"{n}_G", "titel": f"{t['titel']} · {t['kcal']} kcal {t['portion']}", "roh": HF + f"testreels{tag}/roh/{n}.mp4", "ton_aus": HF + f"testreels{tag}/{n}_D.mp4", "text": t["sprecher"], "ziel": f"testreels{tag}",
             "fassungen": {"G": {"teile": teile, "hook": hook, "hook_gelb": gelb, "art": f"{erst} zuerst · Zahl oben + Stimme"}}})
    return L
def sammel():
    T = texte(); L = []
    for n, x in S.items():
        L.append({"name": n, "titel": T[n]["titel"], "roh": [voll(r) for r in x["roh"]], "roh_laenge": x["laenge"], "tempo": x.get("tempo", 1.0), "ziel": x["ziel"], "text": T[n]["sprecher"],
                  "schnipsel": [{"gericht": g, "von": a, "bis": b, "anzeige": t, "pause": p} for g, a, b, t, p in x["schnipsel"]],
                  "fassungen": {"S": {"teile": x["teile"], "hook": x["hook"], "hook_dauer": x["hook_dauer"], "art": f"{x['erst']} zuerst · Titel oben, je Gericht Name und kcal",
                                      "tafeln": [dict(text=t, gelb=g, von=a, **({} if b is None else {"bis": b})) for t, g, a, b in x["tafeln"]]}}})
        assert " ".join(k["anzeige"] for k in L[-1]["schnipsel"]) == T[n]["sprecher"], n
    return L
def sammelton():
    """Fertige Sammel-Reels nur neu schneiden: Ton (Stimme + Musik) kommt unverändert aus dem schon fertigen Video, dafür reicht fassungen.py und die privaten Stimm-Links werden nicht gebraucht."""
    return [{**{k: v for k, v in j.items() if k not in ("schnipsel", "tempo")}, "ton_aus": HF + f"{j['ziel']}/{j['name']}_S.mp4"} for j in sammel()]
# gemessene Wortanfänge der alten Tonspuren (Whisper, 23.12.) nur für die Probe: Name → ([Anfang je Wort …], Ende)
ZEIT = {
 "CheeseburgerKuchen": ([0.0, .66, .90, 1.50, 1.82, 1.90, 2.36, 2.64, 3.32, 3.48, 3.64, 4.04, 4.54, 4.64, 4.86, 5.08, 5.28, 5.78, 6.10, 6.36, 7.06, 7.38, 7.50, 7.82, 8.44, 8.70, 8.84, 8.94, 9.54, 9.72, 10.80, 11.20, 11.36], 11.62, 12.56),
 "Gewuerzkuchen": ([0.0, .38, 1.02, 1.20, 1.72, 2.26, 2.44, 3.00, 3.28, 3.92, 4.34, 4.72, 5.20, 5.58, 5.74, 6.18, 6.72, 6.84, 7.36, 7.76, 7.94, 9.06, 9.28, 9.58, 9.78, 10.14, 10.44, 11.06, 11.58, 12.14, 12.48, 12.68, 12.90, 13.04, 13.48], 14.02, 15.0),
 "PuddingStreusel": ([0.0, 1.22, 1.42, 2.16, 2.28, 3.48, 3.92, 4.12, 4.60, 4.92, 5.22, 5.40, 5.58, 5.90], 6.45, 8.12),
 "MiniMarmor": ([0.0, .80, 1.04, 1.22, 1.86, 2.12, 2.30, 3.16, 3.88, 4.50, 4.72, 5.02, 5.38, 6.10, 6.34, 6.66, 6.78, 6.90, 7.42, 7.52, 7.82, 7.98, 8.44, 9.00, 9.28, 9.98, 10.30, 10.64, 11.30, 11.46, 11.72, 12.14, 12.52, 13.26], 14.02, 15.0),
 "PinguiBowl": ([0.0, .46, .68, 1.30, 1.60, 1.80, 2.50, 2.82, 3.96, 4.10, 4.62, 5.12, 5.34, 5.70, 6.04, 6.74, 6.98, 7.62, 8.50, 8.82, 9.04, 9.34, 9.52, 9.72, 10.24], 10.84, 12.35),
 "DoenerBlech": ([0.0, .40, .62, 1.16, 1.52, 1.80, 2.40, 3.02, 3.72, 4.24, 4.64, 5.14, 5.62, 5.80, 6.40, 6.72, 7.10, 7.36, 7.50, 7.60, 8.24, 8.56, 8.74, 9.28, 9.44, 9.62, 10.28, 10.84, 11.36, 11.68, 12.28, 12.42, 13.56], 14.04, 15.0),
 "Mutzen": ([0.0, .52, .78, .98, 1.12, 1.86, 2.14, 2.52, 3.44, 4.22, 4.54, 4.74, 5.10, 6.02, 6.24, 6.42, 6.96, 7.66, 8.04, 8.38, 8.62, 8.96, 9.20, 9.48, 9.64, 9.76, 10.44, 10.62, 10.96, 11.12, 11.52, 12.28, 12.44, 12.88, 13.38, 13.56], 13.80, 15.0),
 "LotusTiramisu": ([0.0, 1.04, 1.26, 1.42, 2.18, 2.64, 2.92, 3.30, 3.96, 4.52, 4.80, 4.96, 5.32, 6.10, 6.34, 6.54, 6.92, 7.06, 7.36, 8.00, 8.26, 8.48, 9.12, 9.76, 10.24, 11.42, 11.62, 11.82, 12.10, 12.24, 13.02], 13.72, 15.0),
 "KaesekuchenOhneBoden": ([0.0, .76, 1.16, 1.78, 2.16, 2.30, 2.46, 3.22, 3.94, 4.66, 4.94, 5.12, 5.76, 6.10, 6.64, 6.92, 7.06, 7.34, 7.72, 8.04, 8.20, 8.32, 9.12, 9.36, 9.56, 9.82, 9.96, 10.46, 11.08, 11.30], 12.12, 13.2),
 "MilchschnitteBowl": ([0.0, .62, .84, 1.66, 1.80, 2.02, 2.82, 3.18, 3.80, 4.98, 5.24, 5.74, 6.24, 6.46, 6.76, 7.00, 7.24, 7.55, 8.42, 8.70, 8.94, 9.22, 9.40, 9.58, 10.66], 11.26, 12.75),
 "WeisserKalterHund": ([0.0, .56, .86, 1.12, 1.38, 1.82, 3.24, 3.54, 3.90, 4.14, 4.52, 4.76, 5.16, 5.68, 5.86, 6.36, 6.76, 7.34, 7.60, 7.95, 8.50, 8.88, 9.66, 10.34, 10.56], 10.90, 12.4)}
def probe():
    T = texte()
    for n, (w, ende, lang) in ZEIT.items():
        x = H[n]; tempo = x[3]; assert len(w) == len([t for t in T[n]["sprecher"].split() if t.strip("–-")]), (n, len(w), len(T[n]["sprecher"].split()))
        t = 0.0; print(f"== {n}: {lang / tempo:.2f} s")
        for i, p in enumerate(x[7]):
            b = p["bis"]; e = lang / tempo if b == SCHLUSS else w[b] / tempo - 0.10; D = e - t; L = p["q"][1] - p["q"][0]; tt = min(L / D, 1.6)
            print(f"   {i}: {p['q'][0]:5.2f}–{p['q'][1]:5.2f} → {t:5.2f}–{e:5.2f} ({D:.2f} s) Tempo {tt:.2f}" + ("  << zu langsam" if tt < 0.69 else "") + ("  << sehr kurz" if D < 0.45 else "")); t = e
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else ""
    if a == "probe": probe()
    else: print(json.dumps(sammel() if a == "sammel" else sammelton() if a == "sammelton" else jobs(), ensure_ascii=False))
