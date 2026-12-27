# -*- coding: utf-8 -*-
# Schnittplan für das neue Test-Reel T180 (Sa 2.1.2027, 15:00): Käsespätzle-Waffeln, Fassung D (Waffeleisen geht auf). Kev So 27.12.2026: „Spätzle zuerst“.
#   Rohvideo KaesespaetzleWaffeln (Muse, 15 s, Schnitte bei 3,96 · 6,2 · 8,5 · 10,7 · 13,0). Geprüft: Übersicht 60 Bilder, Deckel und Käse-Schale Bild für Bild (keine Hand, Schale bleibt ganz, keine Schrift).
#   python3 plan0201b.py > plan_0201b.json   (die Stimme kommt beim HF-Job über env STIMMEN)
# Sprecher (Wort-Nummern): 0 Käsespätzle übrig? 2 Ab ins Waffeleisen. 5 Ei und Käse unterrühren, 9 goldbraun backen, 11 Röstzwiebeln darauf. 13 Außen knusprig, 15 innen zieht der Käse Fäden.
#   20 Eine Waffel hat nur 24 290 25 Kalorien.
import json, os
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
HIER = os.path.dirname(os.path.abspath(__file__))
def s(a, b, bis=None, halt="anfang", crop=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("halt", halt), ("crop", crop)):
        if v is not None: p[k] = v
    return p
WAFFEL = [0.14, 0.28, 0.86, 1.00]     # zweite Verwendung: die knusprige Waffel im Eisen, näher
ZWIEBEL = [0.14, 0.28, 0.86, 1.00]    # erste Verwendung des Tellers: Röstzwiebeln näher
# D: Deckel geht auf · Teller mit Käsespätzle vom Vortag · Käse fällt in die Schüssel · Masse im Waffeleisen · Röstzwiebeln (Teller näher) · knusprige Waffel im Eisen (näher) · Käsefäden · Teller
TEILE = [s(0.05, 2.0, 2), s(4.1, 5.9, 5), s(6.3, 8.35, 9), s(8.62, 10.55, 11), s(13.05, 14.6, 13, crop=ZWIEBEL), s(2.35, 3.8, 15, crop=WAFFEL), s(10.8, 12.9, 24, "ganz"), s(13.05, 14.95, "ende", "ganz")]
def jobs():
    T = json.load(open(HIER + "/tr0201b_texte.json", encoding="utf-8"))["KaesespaetzleWaffeln"]
    return [{"name": "KaesespaetzleWaffeln", "titel": f"{T['titel']} · {T['kcal']} kcal {T['portion']}", "roh": HF + "testreels0201/roh/KaesespaetzleWaffeln.mp4", "voice": None, "text": T["sprecher"], "ziel": "testreels0201",
             "fassungen": {"D": {"teile": TEILE, "hook": "|".join(T["oben"]), "art": "Waffeleisen geht auf · zwei Zeilen oben + Stimme"}}}]
if __name__ == "__main__": print(json.dumps(jobs(), ensure_ascii=False))
