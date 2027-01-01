# -*- coding: utf-8 -*-
# Airfryer-Reihe, Rezept 1 von 100: Pesto-Hähnchen mit Tomate und Mozzarella. Fassung h (Fr 1.1.2027): Schnitt auf Kevs NEUE Aufnahme vom 1.1. (langsamer, 22,6 s).
#   Er sagt „Rezept 1 von 100“ und „nur 370 statt 640 Kalorien“ (Sprechertext vom 29.12.). Rohvideos wie Fassung f: A (Schnitte rund 3,0 · 5,45 · 8,0 · 10,45), B (+ 15 s; rund 2,5 · 5,45 · 7,5 · 9,95 · 12,2).
#   Stimme: fertig bearbeitet ("stimme_fertig"), kein Tempo. Mit AUSGLEICH=0, NACH=1.2, WARM=1 über tools/airfryer/kev_reel.py schneiden. python3 plan_airfryer001h.py > plan_airfryer001h.json
import json
from plan_nudel import s, HF
B = 15.0
TEXT = "100 Sattmacher Airfryer Rezepte ohne viel Schnickschnack. Rezept 1 von 100: Pesto-Hähnchen mit Tomate und Mozzarella, nur 370 statt 640 Kalorien. Hähnchen würzen, Pesto drauf, Tomate und Mozzarella, und 16 Minuten in den Airfryer. Folge mir, wenn du keine Rezepte verpassen möchtest."
GESPROCHEN = "Hundert Sattmacher Airfryer Rezepte ohne viel Schnickschnack. Rezept eins von hundert: Pesto-Hähnchen mit Tomate und Mozzarella, nur dreihundertsiebzig statt sechshundertvierzig Kalorien. Hähnchen würzen, Pesto drauf, Tomate und Mozzarella, und sechzehn Minuten in den Airfryer. Folge mir, wenn du keine Rezepte verpassen möchtest."
# Wörter: 0 100 1 Sattmacher 2 Airfryer 3 Rezepte 4 ohne 5 viel 6 Schnickschnack. 7 Rezept 8 1 9 von 10 100: 11 Pesto-Hähnchen 12 mit 13 Tomate 14 und 15 Mozzarella, 16 nur 17 370 18 statt 19 640 20 Kalorien.
#   21 Hähnchen 22 würzen, 23 Pesto 24 drauf, 25 Tomate 26 und 27 Mozzarella, 28 und 29 16 30 Minuten 31 in 32 den 33 Airfryer. 34 Folge 35 mir, …
# Kevs Zeiten am 1.1. (mit 0,3 s Vorlauf, Näherung): Rezept 4,4 · Pesto-Hähnchen 6,4 · nur 9,65 · Hähnchen 13,3 · Pesto 14,8 · Tomate 15,8 · und 17,5 · in 18,6 · Folge 19,9 · Ende 22,9
def d(a, b, dauer): return dict(s(a, b), d=dauer)
def z(a, b, zeit): return dict(s(a, b), zeit=zeit)
OHNE_KOPF = [0.10, 0.14, 0.96, 1.00]
TEILE = [d(0.40, 1.60, 1.25), d(3.05, 5.2, 2.35),   # Schublade nur bis 1,6 (danach läge „1 von 100“ auf dem Aufkleber)
         d(5.55, 7.9, 2.35), z(8.05, 10.3, 8.4), z(10.55, 11.85, 9.85), dict(s(11.9, 14.9, 21), crop=OHNE_KOPF),
         s(B + 0.05, B + 1.5, 23), s(B + 3.0, B + 4.1, 25), z(B + 5.6, B + 6.5, 16.6), s(B + 8.8, B + 9.6, 28), s(B + 10.3, B + 11.45, 31), s(B + 12.35, B + 13.65, 34),
         d(0.60, 2.10, 1.5), dict(s(12.3, 14.95, "ende"), crop=OHNE_KOPF)]
GRUEN = [150, 225, 70]
SHOW = {"einfach": True, "titel_ende": 4.05, "farbe": GRUEN, "titel": [["100", "Sattmacher"], ["Airfryer", "Rezepte"], ["ohne", "viel", "Schnickschnack"]], "zahl": "1 von 100", "titel_bis": 11, "ut_ab": 7}
def jobs(): return [{"name": "Airfryer001h", "titel": "Rezept 1 von 100 · Pesto-Hähnchen · 370 kcal", "roh": [HF + "airfryer/roh/R001k_A.mp4", HF + "airfryer/roh/R001k_B.mp4"], "voice": None, "text": TEXT, "gesprochen": GESPROCHEN,
                     "stimme_fertig": True, "stimme_pegel": 1.1, "ziel": "airfryer/fertig", "fassungen": {"D": {"teile": TEILE, "show": SHOW, "art": "Airfryer-Reihe"}}}]
if __name__ == "__main__": print(json.dumps(jobs(), ensure_ascii=False))
