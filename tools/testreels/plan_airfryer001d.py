# -*- coding: utf-8 -*-
# Airfryer-Reihe, Rezept 1 von 100, Fassung „Mein Airfryer hat heute Dienst“ (Mo 28.12.2026, 11:40): gleiche Rohvideos wie plan_airfryer001k.py, neue Stimme, bewegte Texte (tools/airfryer/textshow.py).
#   AUSGLEICH=0, NACH=1.2. python3 plan_airfryer001d.py > plan_airfryer001d.json
import json
from plan_nudel import s, HF
B = 15.0
TEXT = "Mein Airfryer hat heute Dienst. Schicht 1 von 100: Pesto-Hähnchen mit Tomate und Mozzarella, nur 370 Kalorien. Hähnchen würzen, Pesto drauf, Tomate und Mozzarella, und 16 Minuten in den Airfryer. Folge mir, wenn du keine Rezepte verpassen möchtest."
GESPROCHEN = "Mein Airfryer hat heute Dienst. Schicht eins von hundert: Pesto-Hähnchen mit Tomate und Mozzarella, nur dreihundertsiebzig Kalorien. Hähnchen würzen, Pesto drauf, Tomate und Mozzarella, und sechzehn Minuten in den Airfryer. Folge mir, wenn du keine Rezepte verpassen möchtest."
# Wörter: 0 Mein 1 Airfryer 2 hat 3 heute 4 Dienst. 5 Schicht 6 1 7 von 8 100: 9 Pesto-Hähnchen 10 mit 11 Tomate 12 und 13 Mozzarella, 14 nur 15 370 16 Kalorien. 17 Hähnchen 18 würzen,
#   19 Pesto 20 drauf, 21 Tomate 22 und 23 Mozzarella, 24 und 25 16 26 Minuten 27 in 28 den 29 Airfryer. 30 Folge 31 mir, …
def d(a, b, dauer): return dict(s(a, b), d=dauer)
TEILE = [s(0.35, 2.20, 5), s(3.3, 5.2, 9), s(5.6, 7.1, 12), s(8.1, 10.1, 14), s(11.25, 12.6, 16), s(6.95, 7.9, 17), s(B + 0.05, B + 1.25, 19), s(B + 2.6, B + 4.6, 21), s(B + 5.6, B + 6.8, 23), s(B + 8.8, B + 9.75, 24),
         s(B + 10.3, B + 12.0, 26), s(B + 12.35, B + 14.4, 30), d(0.55, 2.10, 1.5), s(12.95, 14.95, "ende")]
GRUEN, ORANGE, ROT, GELB = [150, 225, 70], [255, 170, 90], [255, 92, 72], [255, 214, 48]
SHOW = {"farbe": GRUEN, "titel": [["Mein", "Airfryer"], ["hat", "heute", "Dienst"]], "betont": ["Dienst"], "zahl": "Schicht 1/100", "titel_bis": 9, "ut_ab": 9,
        "kcal": {"von": 14, "bis": 17, "zahl": 370, "statt": 640},
        "karten": [{"von": 17, "bis": 19, "text": "2|Hähnchenbrustfilets", "farbe": ORANGE}, {"von": 19, "bis": 21, "text": "2 EL|Pesto", "farbe": GRUEN}, {"von": 21, "bis": 23, "text": "2|kleine Tomaten", "farbe": ROT},
                   {"von": 23, "bis": 24, "text": "125 g|Mozzarella light", "farbe": GELB}],
        "zaehler": {"von": 24, "bis": 30, "grad": 180, "min": 16}, "schluss": {"von": 30, "dauer": 1.5, "text": "Feierabend!"}}
def jobs(): return [{"name": "Airfryer001d", "titel": "Schicht 1 von 100 · Pesto-Hähnchen · 370 kcal", "roh": [HF + "airfryer/roh/R001k_A.mp4", HF + "airfryer/roh/R001k_B.mp4"], "voice": None, "text": TEXT, "gesprochen": GESPROCHEN, "tempo": 1.08, "ziel": "airfryer/fertig",
                     "fassungen": {"D": {"teile": TEILE, "show": SHOW, "art": "Airfryer-Reihe"}}}]
if __name__ == "__main__": print(json.dumps(jobs(), ensure_ascii=False))
