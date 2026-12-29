# -*- coding: utf-8 -*-
# Drei Plan-Reels im Aufbau „bester Moment zuerst“ (Kev Di 29.12.2026, 16:03): Käsefäden/Eigelb in den ersten Sekunden, dann schnelle Schritte, ruhiges Schlussbild mit Buch-Karte = fast das erste Bild (Schleife).
#   Schneiden mit AUSGLEICH=0, NACH=1.2.   python3 plan_zach3.py > plan_zach3.json   (Stimm-Links nur über env STIMMEN)
# Fassung 4 (Kev 17:19): CTA nennt alle Rezepte aus Plan + 3 Rezeptbüchern (53 + 109 = 162)
# Fassung 5 (Kev 17:40): oben in den ersten 2 Sekunden „Aus meiner 50kg Abnehmreise“
import json
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/zach3/roh/"
def s(a, b, bis=None, zeit=None, crop=None, halt=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("zeit", zeit), ("crop", crop), ("halt", halt)):
        if v is not None: p[k] = v
    return p
B, C, E = 15.0, 30.0, 45.0
# Zweite Fassung (Kev 29.12., 16:49): Mac2 = Pfanne fast ohne Fett (Rohvideo C) · Croque2 = Szene 2 mit demselben Toast wie Szene 1 (Rohvideo E) · Schluss: Smartphone statt Karte (tools/video/handy_ende.py)
R = [
 ("Parm5", "Chicken Parmesan · 475 kcal", "AB", "Aus meiner|50kg Abnehmreise",
  "Chicken Parmesan mit nur 475 Kalorien. Hähnchen durchs Ei ziehen, in Haferflocken und Parmesan wenden und knusprig backen. Tomatensoße und Käse drauf und kurz überbacken. Das ist Tag 19 aus meinem 30-Tage-Plan. Im Paket mit meinen 3 Rezeptbüchern bekommst du 162 Rezepte.",
  "Chicken Parmesan mit nur vierhundertfünfundsiebzig Kalorien. Hähnchen durchs Ei ziehen, in Haferflocken und Parmesan wenden und knusprig backen. Tomatensoße und Käse drauf und kurz überbacken. Das ist Tag neunzehn aus meinem Dreißig-Tage-Plan. Im Paket mit meinen drei Rezeptbüchern bekommst du hundertzweiundsechzig Rezepte.",
  [s(0.2, 2.35, zeit=2.25), s(4.35, 6.2, 6, crop=[0.0, 0.1, 0.74, 0.84]), s(B+0.1, B+2.0, 10), s(B+2.6, B+4.85, 16), s(B+5.75, B+7.2, 18), s(B+7.6, B+8.8, 20), s(B+10.1, B+11.2, 23), s(B+12.6, B+14.5, 25), s(9.05, 14.95, "ende")]),
 ("Mac5", "Mac and Cheese mit Hähnchen · 425 kcal", "ABC", "Aus meiner|50kg Abnehmreise",
  "Mac and Cheese mit Hähnchen, nur 425 Kalorien. Hähnchen goldbraun braten. Käse in warmer Milch schmelzen, mit den Nudeln mischen und kurz überbacken. Das ist Tag 22 aus meinem 30-Tage-Plan. Im Paket mit meinen 3 Rezeptbüchern bekommst du 162 Rezepte.",
  "Mac and Cheese mit Hähnchen, nur vierhundertfünfundzwanzig Kalorien. Hähnchen goldbraun braten. Käse in warmer Milch schmelzen, mit den Nudeln mischen und kurz überbacken. Das ist Tag zweiundzwanzig aus meinem Dreißig-Tage-Plan. Im Paket mit meinen drei Rezeptbüchern bekommst du hundertzweiundsechzig Rezepte.",
  [s(0.15, 2.75, zeit=2.6), s(4.55, 6.4, 8), s(C+0.2, C+1.25, zeit=5.3), s(C+5.35, C+6.7, 11), s(B+2.6, B+4.7, 16), s(B+5.35, B+7.2, 20), s(6.6, 9.3, 23), s(9.6, 14.95, "ende")]),
 ("Croque5", "Croque Madame · 425 kcal", "ABCE", "Aus meiner|50kg Abnehmreise",
  "Croque Madame mit nur 425 Kalorien. Toast mit Senfcreme bestreichen, Schinken und Käse drauf, zuklappen, noch mehr Käse. Kurz überbacken und ein Spiegelei obendrauf. Das ist Tag 26 aus meinem 30-Tage-Plan. Im Paket mit meinen 3 Rezeptbüchern bekommst du 162 Rezepte.",
  "Croque Madame mit nur vierhundertfünfundzwanzig Kalorien. Toast mit Senfcreme bestreichen, Schinken und Käse drauf, zuklappen, noch mehr Käse. Kurz überbacken und ein Spiegelei obendrauf. Das ist Tag sechsundzwanzig aus meinem Dreißig-Tage-Plan. Im Paket mit meinen drei Rezeptbüchern bekommst du hundertzweiundsechzig Rezepte.",
  [s(1.25, 3.2, zeit=1.85), s(E+0.35, E+2.3, 6), s(B+0.2, B+2.3, 10), s(B+2.75, B+3.9, 13), s(B+5.2, B+6.4, 14), s(B+7.6, B+8.7, 15), s(B+9.1, B+10.3, 18), s(B+10.7, B+12.2, 21), s(B+12.55, B+14.4, 24), s(C+0.1, C+7.9, "ende")]),
]
def jobs():
    return [{"name": n, "titel": t, "roh": [f"{HF}{n.rstrip('5')}_{x}.mp4" for x in roh], "roh_laenge": 15.0, "voice": None, "text": txt, "gesprochen": g, "ziel": "zach3",
             "fassungen": {"D": {"teile": teile, "hook": hook, "hook_dauer": 2.0, "art": "Bester Moment zuerst · Frage oben + Stimme · Plan am Ende"}}} for n, t, roh, hook, txt, g, teile in R]
if __name__ == "__main__":
    for *_, a, b, _t in R: assert len(a.split()) == len(b.split())
    print(json.dumps(jobs(), ensure_ascii=False))
