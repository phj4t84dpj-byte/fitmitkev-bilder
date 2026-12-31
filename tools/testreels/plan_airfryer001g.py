# -*- coding: utf-8 -*-
# Airfryer-Reihe, Rezept 1 von 100: Pesto-Hähnchen mit Tomate und Mozzarella. Fassung g (Do 31.12.2026): Schnitt auf KEVS EIGENE Aufnahme.
#   Er sagt „Rezept Nummer 1 von 100“ und „nur 370 statt 640 Kalorien“ (Sprechertext vom 29.12.). Rohvideos wie Fassung f: A (Schnitte rund 3,0 · 5,45 · 8,0 · 10,45), B (+ 15 s; rund 2,5 · 5,45 · 7,5 · 9,95 · 12,2).
#   Stimme: fertig bearbeitet ("stimme_fertig"), kein Tempo. Mit AUSGLEICH=0, NACH=1.2, WARM=1 über tools/airfryer/kev_reel.py schneiden. python3 plan_airfryer001g.py > plan_airfryer001g.json
import json
from plan_nudel import s, HF
B = 15.0
TEXT = "100 Sattmacher Airfryer Rezepte ohne viel Schnickschnack. Rezept Nummer 1 von 100: Pesto-Hähnchen mit Tomate und Mozzarella, nur 370 statt 640 Kalorien. Hähnchen würzen, Pesto drauf, Tomate und Mozzarella, und 16 Minuten in den Airfryer. Folge mir, wenn du keine Rezepte verpassen möchtest."
GESPROCHEN = "Hundert Sattmacher Airfryer Rezepte ohne viel Schnickschnack. Rezept Nummer eins von hundert: Pesto-Hähnchen mit Tomate und Mozzarella, nur dreihundertsiebzig statt sechshundertvierzig Kalorien. Hähnchen würzen, Pesto drauf, Tomate und Mozzarella, und sechzehn Minuten in den Airfryer. Folge mir, wenn du keine Rezepte verpassen möchtest."
# Wörter: 0 100 1 Sattmacher 2 Airfryer 3 Rezepte 4 ohne 5 viel 6 Schnickschnack. 7 Rezept 8 Nummer 9 1 10 von 11 100: 12 Pesto-Hähnchen 13 mit 14 Tomate 15 und 16 Mozzarella, 17 nur 18 370 19 statt 20 640 21 Kalorien.
#   22 Hähnchen 23 würzen, 24 Pesto 25 drauf, 26 Tomate 27 und 28 Mozzarella, 29 und 30 16 31 Minuten 32 in 33 den 34 Airfryer. 35 Folge 36 mir, …
# Kevs Zeiten (mit 0,3 s Vorlauf, Näherung): Rezept 4,2 · Pesto-Hähnchen 5,8 · nur 8,2 · Hähnchen 11,5 · Pesto 12,8 · Tomate 13,6 · und 15,0 · Minuten 15,7 · Folge 17,2 · Ende 19,7
def d(a, b, dauer): return dict(s(a, b), d=dauer)
def z(a, b, zeit): return dict(s(a, b), zeit=zeit)
OHNE_KOPF = [0.10, 0.14, 0.96, 1.00]
TEILE = [d(0.60, 1.60, 1.3), d(3.3, 5.2, 1.9), s(5.55, 7.9, 12), s(8.1, 10.1, 17), d(10.95, 11.85, 1.1), dict(s(11.9, 13.9, 22), crop=OHNE_KOPF),
         s(B + 0.05, B + 1.25, 24), s(B + 2.6, B + 4.6, 26), z(B + 5.6, B + 6.8, 14.25), s(B + 8.8, B + 9.75, 29), s(B + 10.3, B + 12.0, 31), s(B + 12.35, B + 14.4, 35),
         d(0.60, 2.10, 1.5), dict(s(12.95, 14.95, "ende"), crop=OHNE_KOPF)]
GRUEN = [150, 225, 70]
SHOW = {"einfach": True, "titel_ende": 3.9, "farbe": GRUEN, "titel": [["100", "Sattmacher"], ["Airfryer", "Rezepte"], ["ohne", "viel", "Schnickschnack"]], "zahl": "1 von 100", "titel_bis": 12, "ut_ab": 7}
def jobs(): return [{"name": "Airfryer001g", "titel": "Rezept 1 von 100 · Pesto-Hähnchen · 370 kcal", "roh": [HF + "airfryer/roh/R001k_A.mp4", HF + "airfryer/roh/R001k_B.mp4"], "voice": None, "text": TEXT, "gesprochen": GESPROCHEN,
                     "stimme_fertig": True, "stimme_pegel": 1.1, "ziel": "airfryer/fertig", "fassungen": {"D": {"teile": TEILE, "show": SHOW, "art": "Airfryer-Reihe"}}}]
if __name__ == "__main__": print(json.dumps(jobs(), ensure_ascii=False))
