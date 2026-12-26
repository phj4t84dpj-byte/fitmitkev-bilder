# -*- coding: utf-8 -*-
# Schnittplan für das Buch-Reel K2 am Mi 30.12.2026, 16:50 (Facebook + Instagram), geschnitten mit tools/testreels/fassungen.py:
#   „Burger mit Käsefüllung“ aus „Satt durch den Januar“ (Tag 13, Seite 145). Drittes der vier längeren Reels (rund 21 s),
#   zwei Rohvideos: KaeseBurger + KaeseBurgerB = Verlängerung (Muse „video_extend“), das zweite beginnt bei 15,0 s.
#   Kurze Frage oben, Stimme, Untertitel. Das Buch kommt erst in den letzten rund 5 Sekunden (tools/video/buch_ende.py legt die Karte über das ruhige Schlussbild).
#   python3 plan3012r.py > plan_3012r.json   (ohne Stimmen; der Link kommt beim HF-Job über env STIMMEN)
# Rohvideos (60er-Bögen, große Standbilder, Lupen, sprung_pruefen.py vom 26.12.) – was ich nehme und was nicht („Keine KI-Fehler“):
#   KaeseBurger   Hook 0,05–2,95 halbierter Burger, Käse läuft aus dem Patty · 3,1–4,95 vier rohe Patties, auf zweien eine gefaltete Käsescheibe ·
#                 Wenden 5,1–7,42 (Bild für Bild schlüssig, kein Finger am rechten Rand) · Soße: nur 7,56–8,33 (bei 8,42 ein hautfarbener Fleck am rechten Rand,
#                 direkt danach springt das Bild auf die fertige Soße) · offener Burger 9,8–11,7 · Schlussbild 11,85–14,95 (hier nicht gebraucht).
#   KaeseBurgerB  0,05–3,95 geschlossener Burger auf dem Teller, ruhig (Burger bei 43–78 % der Höhe, oben Platz für die Buch-Karte) · 4,1–6,9 zwei dicke rohe Patties
#                 mit zusammengedrücktem Rand · 7,05–10,5 Brötchenhälften rösten in der Pfanne · 10,65–14,95 halbierter Burger mit auslaufendem Käse (wie im Hook).
#   Der Aufbau im Hook (Patty über dem Salat) und im offenen Burger (Patty obenauf) ist verschieden: Die beiden Bilder liegen nie direkt hintereinander.
import json, sys, os
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
HIER = os.path.dirname(os.path.abspath(__file__))
def s(a, b, bis=None, halt="ganz", crop=None, d=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("d", d), ("halt", halt), ("crop", crop)):
        if v is not None: p[k] = v
    return p
ENDE = "ende"; AN = "anfang"; B = 15.0   # B: Beginn des zweiten Rohvideos
# Sprecher (Wort-Nummern, Zeiten der gewählten Aufnahme a in Sekunden):
#   0 Burger mit Käsefüllung. 3 Der Käse steckt im Patty: 8 zwischen (3,52) zwei dünne Scheiben Hack legen, 14 Ränder (5,62) fest andrücken. 17 Von (7,20) beiden Seiten braten,
#   21 Brötchen (8,72) kurz anrösten. 24 Mit 25 Senfsoße, (10,64) 26 Salat, (11,50) Tomate und Gurke belegen. 31 Ein (13,90) Burger hat nur 35 410 Kalorien.
#   37 Das (16,41) Rezept ist Tag 41 13 aus meinem 44 30-Tage-Plan. (Ende 19,39; Nachlauf 1,6 → rund 21,0 s; die Buch-Karte liegt ab „Das“ über dem Schlussbild)
ROH = {"KaeseBurger": ["KaeseBurger", "KaeseBurgerB"]}
P = {
 "KaeseBurger": {   # D: halbierter Burger · Patties mit Käse · dicke Patties mit Rand · Wenden · Brötchen rösten · Soße rühren · offener Burger · halbierter Burger (B) · Schlussbild (B)
  "D": [s(0.05, 2.95, 8), s(3.1, 4.95, 14), s(B + 4.3, B + 6.85, 17, AN), s(5.75, 7.3, 21), s(B + 7.3, B + 10.4, 25, AN), s(7.56, 8.33, 26),
        s(9.82, 11.7, 31), s(B + 10.9, B + 14.9, 37, AN), s(B + 0.05, B + 3.95, ENDE)]}}
HOOK = {"KaeseBurger": "Käse im Burger-Patty?|410 statt 900 kcal!"}
# Gewählte Stimm-Fassung (stimmen_pruefen.py, Ähnlichkeit zu Kevs Probe): a 0,905 (19,63 s; b 0,889, c 0,883; alle Wörter verstanden, auch „Patty“ und „30-Tage-Plan“).
ERST = {"KaeseBurger": {"D": "Halbierter Burger"}}
def roh(n):
    r = ROH.get(n, n)
    return [HF + f"reels3012/roh/{x}.mp4" for x in r] if isinstance(r, list) else HF + f"reels3012/roh/{r}.mp4"
def jobs(namen=None):
    T = json.load(open(HIER + "/tr3012r_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": roh(n), "voice": None, "text": T[n]["sprecher"], "ziel": "reels3012",
             "fassungen": {x: {"teile": t, "hook": HOOK[n], "art": f"{ERST[n][x]} zuerst · Frage oben + Stimme · Buch am Ende"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__": print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
