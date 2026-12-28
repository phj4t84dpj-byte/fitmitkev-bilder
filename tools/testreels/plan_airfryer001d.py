# -*- coding: utf-8 -*-
# Airfryer-Reihe, Rezept 1 von 100: Pesto-Hähnchen mit Tomate und Mozzarella (370 kcal je Portion, 2 Portionen). Auftrag und Aufbau: claude/airfryer-reihe-2027.md
#   Fassung mit Kevs Küche und seinem Gerät (Mo 28.12.2026; Aufkleber „Fitmitkev Rezepte“ steckt schon im Rohvideo): A (Schnitte rund 3,0 · 5,45 · 8,0 · 10,45), B (Zeiten + 15 s; rund 2,5 · 5,45 · 7,5 · 9,95 · 12,2)
#   Fassung d (Mo 28.12., 11:45): bewegte Texte (tools/airfryer/textshow.py), Titel immer im selben Wortlaut (Kev 11:33). D = Instagram/YouTube, F = Grundlage für Facebook (Kopfzeile verschwindet vor der Folgen-Karte).
#   Mit AUSGLEICH=0, NACH=1.2 schneiden. python3 plan_airfryer001d.py > plan_airfryer001d.json
import json
from plan_nudel import s, HF
B = 15.0
TEXT = "100 Sattmacher Airfryer Rezepte ohne viel Schnickschnack. Rezept 1 von 100: Pesto-Hähnchen mit Tomate und Mozzarella, nur 370 Kalorien. Hähnchen würzen, Pesto drauf, Tomate und Mozzarella, und 16 Minuten in den Airfryer. Folge mir, wenn du keine Rezepte verpassen möchtest."
GESPROCHEN = "Hundert Sattmacher Airfryer Rezepte ohne viel Schnickschnack. Rezept eins von hundert: Pesto-Hähnchen mit Tomate und Mozzarella, nur dreihundertsiebzig Kalorien. Hähnchen würzen, Pesto drauf, Tomate und Mozzarella, und sechzehn Minuten in den Airfryer. Folge mir, wenn du keine Rezepte verpassen möchtest."
# Wörter: 0 100 1 Sattmacher 2 Airfryer 3 Rezepte 4 ohne 5 viel 6 Schnickschnack. 7 Rezept 8 1 9 von 10 100: 11 Pesto-Hähnchen 12 mit 13 Tomate 14 und 15 Mozzarella, 16 nur 17 370 18 Kalorien.
#   19 Hähnchen 20 würzen, 21 Pesto 22 drauf, 23 Tomate 24 und 25 Mozzarella, 26 und 27 16 28 Minuten 29 in 30 den 31 Airfryer. 32 Folge 33 mir, …
def d(a, b, dauer): return dict(s(a, b), d=dauer)
OHNE_KOPF = [0.10, 0.14, 0.96, 1.00]   # ohne die Silberleiste oben: sonst läuft der Aufkleber hinter der Kopfzeile durch
# Essen sofort sichtbar: die erste Szene beginnt erst, wenn der Korb schon offen steht (0,60). Korb-Szene nur bis 11,85, danach fährt die Kamera so nah, dass der Aufkleber hinter die Kopfzeile wandert.
TEILE = [d(0.60, 1.90, 1.3), d(3.3, 5.2, 1.9), s(5.55, 7.2, 11), s(8.1, 10.1, 14), d(10.95, 11.85, 0.9), dict(d(13.7, 14.8, 0.95), crop=OHNE_KOPF), s(6.95, 7.9, 19), s(B + 0.05, B + 1.25, 21), s(B + 2.6, B + 4.6, 23), s(B + 5.6, B + 6.8, 25), s(B + 8.8, B + 9.75, 26),
         s(B + 10.3, B + 12.0, 28), s(B + 12.35, B + 14.4, 32), d(0.60, 2.10, 1.5), dict(s(12.95, 14.95, "ende"), crop=OHNE_KOPF)]
GRUEN, ORANGE, ROT, GELB = [150, 225, 70], [255, 170, 90], [255, 92, 72], [255, 214, 48]
SHOW = {"farbe": GRUEN, "titel": [["100", "Sattmacher"], ["Airfryer", "Rezepte"], ["ohne", "viel", "Schnickschnack"]], "zahl": "Rezept 1 von 100", "titel_bis": 11, "ut_ab": 11,
        "kcal": {"von": 16, "bis": 19, "zahl": 370, "statt": 640},
        "karten": [{"von": 19, "bis": 21, "text": "2|Hähnchenbrustfilets", "farbe": ORANGE}, {"von": 21, "bis": 23, "text": "2 EL|Pesto", "farbe": GRUEN}, {"von": 23, "bis": 25, "text": "2|kleine Tomaten", "farbe": ROT},
                   {"von": 25, "bis": 26, "text": "125 g|Mozzarella light", "farbe": GELB}],
        "zaehler": {"von": 26, "bis": 32, "grad": 180, "min": 16}, "schluss": {"von": 32, "dauer": 1.4, "text": "Fertig!"}}
def jobs(): return [{"name": "Airfryer001d", "titel": "Rezept 1 von 100 · Pesto-Hähnchen · 370 kcal", "roh": [HF + "airfryer/roh/R001k_A.mp4", HF + "airfryer/roh/R001k_B.mp4"], "voice": None, "text": TEXT, "gesprochen": GESPROCHEN, "tempo": 1.08, "ziel": "airfryer/fertig",
                     "fassungen": {"D": {"teile": TEILE, "show": SHOW, "art": "Airfryer-Reihe"}, "F": {"teile": TEILE, "show": dict(SHOW, kopf_bis=32), "art": "Grundlage Facebook"}}}]
if __name__ == "__main__": print(json.dumps(jobs(), ensure_ascii=False))
