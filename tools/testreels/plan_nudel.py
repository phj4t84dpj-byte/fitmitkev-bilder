# -*- coding: utf-8 -*-
# Schnittplan für das Buch-Reel „Pizza-Nudelauflauf“ (Tag 17 aus „Satt durch den Januar“, Buchseite 193), gebaut nach dem Foto im Buch.
#   Kev So 27.12.2026, 11:20: „kannst du Tag 17, PIZZA-NUDELAUFLAUF als reel machen ? mit cta zum Buch, ich will schauen wie mir das Reel gefällt, ob es mir besser gefällt wie der burger“
#   Rohvideos (Muse mit dem Foto als image_references): NudelNeu1 (0–15 s; Schnitte 3,45 · 5,95 · 8,45 · 11,45), NudelNeu2 (15–30 s; Schnitte 3,95 · 6,45 · 9,7).
#   Danach tools/video/buch_ende.py mit den Karten buchkarten/K4-Nudel-FB.png und K4-Nudel-IG.png (Buchseite 193).
#   python3 plan_nudel.py > plan_nudel.json   (die Stimme kommt beim HF-Job über env STIMMEN, Aufnahme a)
import json
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
def s(a, b, bis=None, halt="anfang", crop=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("halt", halt), ("crop", crop)):
        if v is not None: p[k] = v
    return p
B = 15.0
NAH = [0.06, 0.10, 0.88, 0.92]      # zweite Verwendung der Löffel-Szene, näher an den Käsefäden
UNTEN = [0.04, 0.0, 0.96, 0.92]     # Schlussbild: unten 8 % weg, damit die Form unter der Buch-Karte beginnt (Karte bis 39,5 % der Höhe)
SPRECHER = ("Pizza trifft Auflauf. Nudeln kurz vorkochen, mit Schinken, Champignons, Paprika und Tomatensoße mischen. Ab in die Form, Käse darauf und überbacken, bis er Fäden zieht. "
            "Eine Portion hat nur 410 Kalorien. Das Rezept ist Tag 17 aus meinem 30-Tage-Plan.")
# Wörter: 0 Pizza trifft Auflauf. 3 Nudeln 4 kurz vorkochen, 6 mit Schinken, Champignons, Paprika 10 und Tomatensoße mischen. 13 Ab in die Form, 17 Käse 18 darauf und überbacken, bis er 23 Fäden zieht.
#   25 Eine Portion hat nur 29 410 Kalorien. 31 Das Rezept ist Tag 17 aus meinem 30-Tage-Plan.
# Soße erst ab 9,62 s: davor wirkt das Kännchen rechts unter dem Rand leicht durchsichtig.
# Szenen: Löffel hebt eine Portion mit Käsefäden · Nudeln kochen · Zutaten auf dem Brett · Soße läuft · Käse fällt auf die Form · Ofen-Zeitraffer (erst ab 1,15 s: davor taucht der Thymianzweig plötzlich auf) ·
#   Käsefäden nah · Oberfläche ganz nah · Teller · ganze Form (Buch-Karte darüber)
TEILE = [s(0.05, 3.4, 4), s(3.6, 5.8, 6), s(6.05, 8.35, 10), s(9.62, 11.4, 13), s(11.6, 13.6, 18), s(B + 1.15, B + 3.85, 23, "ganz"), s(1.7, 3.4, 25, crop=NAH),
         s(B + 4.1, B + 6.35, 29), s(B + 7.9, B + 9.6, 31), s(B + 10.3, B + 14.95, "ende", crop=UNTEN)]
def jobs():
    return [{"name": "PizzaNudelauflauf", "titel": "Pizza-Nudelauflauf · 410 kcal pro Portion", "roh": [HF + f"reel_nudel/roh/NudelNeu{i}.mp4" for i in (1, 2)], "voice": None, "text": SPRECHER, "ziel": "reel_nudel",
             "fassungen": {"D": {"teile": TEILE, "hook": "Pizza oder Nudelauflauf?|410 statt 800 kcal!", "art": "Löffel mit Käsefäden zuerst · Frage oben + Stimme · Buch am Ende"}}}]
if __name__ == "__main__": print(json.dumps(jobs(), ensure_ascii=False))
