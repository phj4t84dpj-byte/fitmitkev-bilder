# -*- coding: utf-8 -*-
# Pizza-Nudelauflauf (Tag 17), dritte Fassung: gleiche Bilder wie plan_nudel_viral.py, neuer Schluss mit Smartphone und 162 Rezepten im Paket (Kev Mi 30.12.2026, 09:51 „Ja ok“).
#   Schneiden mit AUSGLEICH=0, NACH=1.2, danach tools/buch/handy.py + tools/video/handy_ende.py (Handy ab dem Wort „Das“).   python3 plan_nudel3.py > plan_nudel3.json
import json
from plan_nudel import s, HF
from plan_nudel_viral import N, OFEN_NAH, KRUSTE
TXT = ("Pizza trifft Auflauf. Nudeln kurz vorkochen, mit Schinken, Champignons, Paprika und Tomatensoße mischen. Ab in die Form, Käse darauf und überbacken, bis er Fäden zieht. "
       "Eine Portion hat nur 410 Kalorien. Das ist Tag 17 aus meinem 30-Tage-Plan. Im Paket mit meinen 3 Rezeptbüchern bekommst du 162 Rezepte.")
GES = TXT.replace("410", "vierhundertzehn").replace("Tag 17", "Tag siebzehn").replace("30-Tage", "Dreißig-Tage").replace("meinen 3", "meinen drei").replace("162", "hundertzweiundsechzig")
# Der Schluss liegt hinter dem Handy: erst die fertige Form, dann wieder der Ofen vom Anfang (Schleife)
TEILE = [s(0.45, 2.94, 4), s(N + 3.6, N + 5.8, 6), s(3.02, 5.45, 10), s(5.55, 7.3, 13), s(7.55, 10.05, 20), s(1.7, 2.94, 23, crop=OFEN_NAH), s(10.2, 12.72, 29),
         s(12.82, 14.6, 31, crop=KRUSTE), s(12.82, 15.96, 41), s(0.2, 2.94, "ende")]
def jobs():
    return [{"name": "PizzaNudelauflauf3", "titel": "Pizza-Nudelauflauf · 410 kcal pro Portion", "roh": [HF + "reel_nudel/roh/NudelViral.mp4", HF + "reel_nudel/roh/NudelNeu1.mp4"], "roh_laenge": N, "voice": None,
             "text": TXT, "gesprochen": GES, "ziel": "reel_nudel",
             "fassungen": {"D": {"teile": TEILE, "hook": "Pizza oder Nudelauflauf?|410 statt 800 kcal!", "art": "Ofen zuerst · Frage oben + Stimme · Smartphone am Ende"}}}]
if __name__ == "__main__":
    w = TXT.split(); assert len(w) == len(GES.split()); assert w[31] == "Das" and w[38] == "Im" and w[29] == "410", (w[29], w[31], w[38])
    print(json.dumps(jobs(), ensure_ascii=False))
