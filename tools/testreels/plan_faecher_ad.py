# -*- coding: utf-8 -*-
# Anzeige „Fächerkartoffeln“ (Kev Do 31.12.2026, 09:53 „Ja“): Bilder aus plan2912r.py, neue Stimme ohne „Silvester“, Werte aus der Festtagsküche S. 32 (275 kcal je Portion), Schluss mit Smartphone ab dem Wort „Das“.
#   Schneiden mit AUSGLEICH=0, NACH=1.2, danach tools/video/handy_ende.py.   python3 plan_faecher_ad.py > plan_faecher_ad.json   (Stimme nur über env STIMMEN)
import json
from plan2912r import s, B, NAH, roh
TXT = ("Der Trick für Fächerkartoffeln: Zwischen zwei Kochlöffeln einschneiden, so bleibt die Kartoffel unten ganz. Mit Knoblauchöl bestreichen und backen. Dann Käse in die Schlitze und noch mal kurz in den Ofen. "
       "Dazu ein schneller Kräuter-Dip. Eine Portion hat nur 275 Kalorien. Das Rezept steht in meiner Festtagsküche. Im Paket mit meinem 30-Tage-Plan bekommst du alle 3 Rezeptbücher, zusammen 162 Rezepte.")
GES = TXT.replace("275", "zweihundertfünfundsiebzig").replace("30-Tage", "Dreißig-Tage").replace("alle 3", "alle drei").replace("162", "hundertzweiundsechzig")
TEILE = [s(0.05, 2.9, 4), s(3.02, 5.22, 8), s(3.6, 5.22, 14, "ganz", NAH), s(7.55, 10.3, 19, "anfang"), s(10.42, 12.3, 24, "ende"), s(1.3, 2.9, 28, "ende", NAH), s(12.55, 14.95, 31, "anfang"),
         s(B + 3.05, B + 4.45, 34, "anfang"), s(B + 5.6, B + 6.5, 35), s(B + 6.85, B + 10.3, 41, "anfang"),
         s(B + 10.55, B + 14.95, 48, "anfang"), s(B + 6.85, B + 10.3, 54, "anfang"), s(12.55, 14.95, 57, "anfang"), s(0.05, 2.9, "ende")]
def jobs():
    return [{"name": "FaecherAD", "titel": "Fächerkartoffeln · 275 kcal pro Portion", "roh": roh("FaecherKartoffeln"), "voice": None, "text": TXT, "gesprochen": GES, "ziel": "anzeigen_reels",
             "fassungen": {"D": {"teile": TEILE, "hook": "Fächerkartoffeln?|Der Kochlöffel-Trick!", "art": "Ofen zuerst · Frage oben + Stimme · Smartphone am Ende"}}}]
if __name__ == "__main__":
    w = TXT.split(); assert len(w) == len(GES.split()) == 60, len(w); assert (w[4], w[14], w[41], w[47]) == ("Zwischen", "Mit", "Das", "Im")
    print(json.dumps(jobs(), ensure_ascii=False))
