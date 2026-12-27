# -*- coding: utf-8 -*-
# Schnittplan für das Buch-Reel „Pizza-Nudelauflauf“ (Tag 17), zweite Fassung im Aufbau der viralen Reels.
#   Kev So 27.12.2026, 12:36: „Ich finde den Anfang beim Nudelauflauf so Ai slop, mach es bitte wie alle unseren viralen reels vom aufbau her es ist nicht so schlimm wenn es nicht direkt wie das Bild aussieht“
#   Rohvideo NudelViral (Muse, 16 s, ohne Fotovorlage, normale Küche mit Holzplatte; Schnitte 2,96 · 5,50 · 7,45 · 10,15 · 12,75), kochende Nudeln aus NudelNeu1 (Zeiten + 16 s).
#   Aufbau: Ofen-Zeitraffer · Nudeln kochen · Zutaten fallen auf die Nudeln · Soße · Käse · Ofen nah · großer Löffel mit Käsefäden · Kruste nah · ruhiges Schlussbild (Buch-Karte darüber)
#   python3 plan_nudel_viral.py > plan_nudel_viral.json   (die Stimme kommt beim HF-Job über env STIMMEN)
import json
from plan_nudel import s, HF, SPRECHER
N = 16.0
OFEN_NAH = [0.12, 0.20, 0.87, 0.95]     # zweite Ofen-Szene näher heran
KRUSTE = [0.14, 0.30, 0.84, 1.0]        # Kruste nah, danach das ganze Schlussbild
# Wörter: 0 Pizza trifft Auflauf. 3 Nudeln kurz vorkochen, 6 mit Schinken, Champignons, Paprika 10 und Tomatensoße mischen. 13 Ab in die Form, 17 Käse darauf und 20 überbacken, bis er 23 Fäden zieht.
#   25 Eine Portion hat nur 29 410 Kalorien. 31 Das Rezept ist Tag 17 aus meinem 30-Tage-Plan.
TEILE = [s(0.45, 2.94, 4), s(N + 3.6, N + 5.8, 6), s(3.02, 5.45, 10), s(5.55, 7.3, 13), s(7.55, 10.05, 20), s(1.7, 2.94, 23, crop=OFEN_NAH), s(10.2, 12.72, 29),
         s(12.82, 14.6, 31, crop=KRUSTE), s(12.82, 15.96, "ende")]
def jobs():
    return [{"name": "PizzaNudelauflauf2", "titel": "Pizza-Nudelauflauf · 410 kcal pro Portion", "roh": [HF + "reel_nudel/roh/NudelViral.mp4", HF + "reel_nudel/roh/NudelNeu1.mp4"], "roh_laenge": N, "voice": None,
             "text": SPRECHER, "ziel": "reel_nudel",
             "fassungen": {"D": {"teile": TEILE, "hook": "Pizza oder Nudelauflauf?|410 statt 800 kcal!", "art": "Ofen zuerst · Frage oben + Stimme · Buch am Ende"}}}]
if __name__ == "__main__": print(json.dumps(jobs(), ensure_ascii=False))
