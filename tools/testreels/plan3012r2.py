# -*- coding: utf-8 -*-
# Schnittplan für das NEUE Buch-Reel K2 (Mi 30.12.2026, 16:50): „Burger mit Käsefüllung“ genau wie das Burger-Foto im Buch.
#   Kev So 27.12.2026, 10:54: „Das Burger Foto hat 2 dünnere Fleisch Pattys siehst du das ? Kannst du das Reel genau so bauen wie das Burger Foto ? damit das halbwegs gleich aussieht“
#   Rohvideos (Muse mit dem Foto als image_references, Prompts /home/claude/ws/reels3012/prompts3012r_neu.py): BurgerNeu1 (0–15 s), BurgerNeu2 (15–30 s), BurgerNeu3 = Verlängerung des Schlussbilds (30 s ff.).
#   Ton: unverändert aus dem ersten Reel (ton_aus), gleicher Sprechertext, gleiche Beitragstexte. Danach tools/video/buch_ende.py mit den neuen Karten (Buchseite 145 mit dem neuen Foto).
#   python3 plan3012r2.py > plan_3012r2.json
import json, os
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
HIER = os.path.dirname(os.path.abspath(__file__))
# halt="anfang": jede Szene läuft in Originalgeschwindigkeit (mit „ganz“ fielen bei der Kamerafahrt am Schluss einzelne Bilder weg, das ruckelte bei 17,38 und 18,29 s).
def s(a, b, bis=None, halt="anfang", crop=None, d=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("d", d), ("halt", halt), ("crop", crop)):
        if v is not None: p[k] = v
    return p
B, C = 15.0, 30.0
# Sprecher (Wort-Nummern, Zeiten in Sekunden):
#   0 Burger mit Käsefüllung. 3 Der Käse steckt im Patty: 8 zwischen (3,52) zwei dünne Scheiben Hack legen, 14 Ränder (5,62) fest andrücken. 17 Von (7,20) beiden Seiten braten,
#   21 Brötchen (8,72) kurz anrösten. 24 Mit 25 Senfsoße, (10,64) 26 Salat, (11,50) Tomate und Gurke belegen. 31 Ein (13,90) Burger hat nur 35 410 Kalorien.
#   37 Das (16,41) Rezept ist Tag 41 13 aus meinem 44 30-Tage-Plan. (Ende 19,39; die Buch-Karte liegt ab „Das“ über dem Schlussbild)
# Pfanne nur bis 12,93: danach bekommt die gebratene Kruste ein gleichmäßiges Schuppen-Muster und ab 13,4 kommt der Wender rechts wieder ins Bild.
TEILE = [s(0.05, 3.9, 8), s(4.55, 6.9, 14), s(7.5, 9.2, 17), s(11.38, 12.93, 21), s(B + 0.1, B + 2.88, 25), s(B + 3.05, B + 4.35, 26),
         s(B + 5.6, B + 8.85, 31), s(B + 9.05, B + 11.85, 37), s(C + 0.1, C + 5.4, "ende", crop=[0.04, 0.0, 0.96, 0.92])]   # Schlussbild: unten 8 % weg, damit das Brötchen unter der Buch-Karte beginnt (Karte bis 39,5 % der Höhe)
def jobs():
    T = json.load(open(HIER + "/tr3012r_texte.json", encoding="utf-8"))["KaeseBurger"]
    return [{"name": "KaeseBurger2", "titel": f"{T['titel']} · {T['kcal']} kcal {T['portion']}", "roh": [HF + f"reels3012/roh/BurgerNeu{i}.mp4" for i in (1, 2, 3)], "voice": None,
             "ton_aus": HF + "reels3012/KaeseBurger_D.mp4", "bogen_name": "KaeseBurger2", "text": T["sprecher"], "ziel": "reels3012",
             "fassungen": {"D": {"teile": TEILE, "hook": "Käse im Burger-Patty?|410 statt 900 kcal!", "art": "Burger wie im Buch-Foto zuerst · Frage oben + Stimme · Buch am Ende"}}}]
if __name__ == "__main__": print(json.dumps(jobs(), ensure_ascii=False))
