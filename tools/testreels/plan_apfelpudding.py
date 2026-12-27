# -*- coding: utf-8 -*-
# Schnittplan für das Buch-Reel „Apfel-Puddingkuchen vom Blech“ (Tag 1 aus „Satt durch den Januar“, Buchseite 32), Aufbau wie die viralen Reels.
#   Kev So 27.12.2026, 17:02: kein Burger-Reel mehr, „eventuell machen wir ein anderes Reel, was eventuell zu unseren aktuellen viralen reels passt + sich auch im buch findet“
#   Rohvideos (Muse, je 15 s, ohne Fotovorlage): ApfelA (Schnitte 2,5 · 5,0 · 7,5 · 10,04 · 12,5) und ApfelB (Zeiten + 15 s; Schnitte 2,95 · 5,95 · 8,95 · 11,45)
#   Drittes Rohvideo ApfelEnde2 (7 s, Zeiten + 30 s): eckiges Stück vom Blech, die Gabel sticht einen Bissen ab. (Das Schlussbild aus ApfelB zeigte ein dreieckiges Tortenstück.) Mit NACH=2.2 schneiden, buch_ende.py dann ohne „halten“.
#   Aufbau: Ofen-Zeitraffer · Pudding kochen · Pudding auf den Teig · glatt streichen · Apfelreihen + Zimt · Ofen nah · Äpfel nah · Stück herausheben · Gabel mit Bissen (Buch-Karte darüber)
#   Nicht nehmen: ApfelB 6,0–8,9 s (Äpfel im Ofen grünlich) und ApfelA ab 13,6 s (Gabel zerdrückt das Stück).
#   Danach tools/video/buch_ende.py mit buchkarten/K5-Apfel-FB.png und K5-Apfel-IG.png.
#   python3 plan_apfelpudding.py > plan_apfelpudding.json   (die Stimme kommt beim HF-Job über env STIMMEN)
import json
from plan_nudel import s, HF
B = 15.0
OFEN_NAH = [0.10, 0.12, 0.80, 0.82]
UNTEN = [0.04, 0.0, 0.96, 0.92]     # Schlussbild etwas tiefer, damit der Bissen auf der Gabel unter der Buch-Karte bleibt (Karte bis 39,5 % der Höhe)
SPRECHER = ("Apfelkuchen mit einer dicken Schicht Vanillepudding. Den Teig aufs Blech drücken, den Pudding darauf verteilen, dann Apfelspalten und Zimt. "
            "Backen und kalt stellen. Ein Stück hat nur 185 Kalorien. Und den gibt es schon an Tag 1 in meinem 30-Tage-Plan.")
# Wörter: 0 Apfelkuchen mit einer dicken 4 Schicht 5 Vanillepudding. 6 Den Teig aufs Blech 10 drücken, 11 den Pudding 13 darauf verteilen, 15 dann Apfelspalten und Zimt. 19 Backen und 21 kalt stellen.
#   23 Ein Stück hat nur 27 185 Kalorien. 29 Und den gibt es schon an 35 Tag 1 in meinem 39 30-Tage-Plan.
TEILE = [s(0.08, 2.46, 5), s(B + 0.1, B + 2.9, 6), s(2.6, 4.97, 13), s(5.06, 7.46, 15), s(7.6, 10.0, 19), s(1.4, 2.46, 21, "ende", crop=OFEN_NAH), s(B + 9.05, B + 11.4, 23),
         s(10.08, 12.46, 29), s(2 * B + 0.12, 2 * B + 5.5, "ende", crop=UNTEN)]
def jobs():
    return [{"name": "ApfelPuddingkuchen", "titel": "Apfel-Puddingkuchen vom Blech · 185 kcal pro Stück", "roh": [HF + "reel_apfelpudding/roh/ApfelA.mp4", HF + "reel_apfelpudding/roh/ApfelB.mp4", HF + "reel_apfelpudding/roh/ApfelEnde2.mp4"], "voice": None,
             "text": SPRECHER, "ziel": "reel_apfelpudding",
             "fassungen": {"D": {"teile": TEILE, "hook": "Apfelkuchen mit Pudding?|185 statt 350 kcal!", "art": "Ofen zuerst · Frage oben + Stimme · Buch am Ende"}}}]
if __name__ == "__main__": print(json.dumps(jobs(), ensure_ascii=False))
