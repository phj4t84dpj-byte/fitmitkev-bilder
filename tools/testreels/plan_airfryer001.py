# -*- coding: utf-8 -*-
# Airfryer-Reihe, Rezept 1 von 100: Pesto-Hähnchen mit Tomate und Mozzarella (370 kcal je Portion, 2 Portionen). Auftrag und Aufbau: claude/airfryer-reihe-2027.md
#   Rohvideos (Muse mit Foto-Vorlage, Schriftzug schon auf dem Gerät: tools/video/schriftzug.py): A (Schnitte 2,96 · 5,46 · 8,29 · 10,5), B (Zeiten + 15 s; Schnitte 2,5 · 5,4 · 7,46 · 9,79 · 12,5)
#   Mit AUSGLEICH=0, NACH=1.2 schneiden. python3 plan_airfryer001.py > plan_airfryer001.json
import json
from plan_nudel import s, HF
B = 15.0
TEXT = "100 Sattmacher Airfryer Rezepte ohne viel Schnickschnack. Rezept 1 von 100: Pesto-Hähnchen mit Tomate und Mozzarella, nur 370 Kalorien. Hähnchen würzen, Pesto drauf, Tomate und Mozzarella, und 16 Minuten in den Airfryer. Folge mir, wenn du keine Rezepte verpassen möchtest."
GESPROCHEN = "Hundert Sattmacher Airfryer Rezepte ohne viel Schnickschnack. Rezept eins von hundert: Pesto-Hähnchen mit Tomate und Mozzarella, nur dreihundertsiebzig Kalorien. Hähnchen würzen, Pesto drauf, Tomate und Mozzarella, und sechzehn Minuten in den Airfryer. Folge mir, wenn du keine Rezepte verpassen möchtest."
# Wörter: 0 100 1 Sattmacher 2 Airfryer 3 Rezepte 4 ohne 5 viel 6 Schnickschnack. 7 Rezept 8 1 9 von 10 100: 11 Pesto-Hähnchen 12 mit 13 Tomate 14 und 15 Mozzarella, 16 nur 17 370 18 Kalorien.
#   19 Hähnchen 20 würzen, 21 Pesto 22 drauf, 23 Tomate 24 und 25 Mozzarella, 26 und 27 16 28 Minuten 29 in 30 den 31 Airfryer. 32 Folge 33 mir, …
def d(a, b, dauer): return dict(s(a, b), d=dauer)
TEILE = [d(0.05, 1.90, 1.85), s(3.55, 5.38, 7), s(5.55, 7.08, 11), s(8.35, 10.3, 14), d(11.70, 13.05, 1.35), s(7.0, 8.22, 19), s(B + 0.3, B + 2.4, 21), s(B + 3.05, B + 4.9, 23), s(B + 5.6, B + 7.0, 25), s(B + 7.8, B + 9.3, 26),
         s(B + 9.95, B + 11.6, 28), s(B + 12.6, B + 14.9, 32), d(0.35, 1.90, 1.5), s(13.05, 14.95, "ende")]
REIHE = {"titel": {"zeilen": [["100", "Sattmacher"], ["Airfryer", "Rezepte"], ["ohne", "viel", "Schnickschnack"]]}, "schild": {"text": "Rezept 1 von 100", "bis": 11}, "untertitel_ab": 11,
         "liste": {"kopf": "Für 2 Portionen", "bis": 28, "zeilen": [["2 Hähnchenbrustfilets", 19], ["2 EL grünes Pesto", 21], ["2 kleine Tomaten", 23], ["125 g Mozzarella light", 25]]}}
def jobs(): return [{"name": "Airfryer001", "titel": "Rezept 1 von 100 · Pesto-Hähnchen · 370 kcal", "roh": [HF + "airfryer/roh/R001_A_logo.mp4", HF + "airfryer/roh/R001_B_logo.mp4"], "voice": None, "text": TEXT, "gesprochen": GESPROCHEN, "tempo": 1.08, "ziel": "airfryer/fertig",
                     "fassungen": {"D": {"teile": TEILE, "reihe": REIHE, "art": "Airfryer-Reihe"}}}]
if __name__ == "__main__": print(json.dumps(jobs(), ensure_ascii=False))
