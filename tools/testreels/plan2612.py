# -*- coding: utf-8 -*-
# Schnittplan Sa 26.12.2026 für tools/testreels/fassungen.py: die zwei neuen öffentlichen Reels (14:00 Kartoffelsalat-Auflauf mit Ofen-Anfang, 19:00 Plätzchen-Crumble), je EINE Fassung A,
#   und die Probe-Reels ab T091 (5 Gerichte, je zwei Fassungen: D Handlung oder Hitze zuerst · F fertiges Gericht zuerst, sonst alles gleich wie am 25.12.).
# Beide mit Stimme, Untertiteln und kurzer Frage oben. „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt. Stimm-Links stehen in einer privaten Datei (nicht im Repo).
#   python3 plan2612.py > plan_2612.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
import json, sys, os
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
HIER = os.path.dirname(os.path.abspath(__file__))
def s(a, b, bis=None, halt="ganz", crop=None, d=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("d", d), ("halt", halt), ("crop", crop)):
        if v is not None: p[k] = v
    return p
E, ENDE = "ende", "ende"
NAH = [0.10, 0.16, 0.90, 0.96]   # zweite Verwendung einer Szene, näher heran
# Crumble: Rühren nur bis 5,1 s (danach ist rechts am Löffel eine Hand zu sehen).
# Sprecher (Wort-Nummern):
#   Kartoffelsalat 0 Kartoffelsalat übrig? 2 Ab in den Ofen. 6 Würstchen in Scheiben dazu, 10 Eier und Skyr drüber, 14 Käse drauf. 16 Goldbraun backen. 18 Eine Portion hat 21 nur 445 Kalorien.
#   Gnocchi        0 Kloßteig übrig? 2 Mach Gnocchi draus. 5 Rolle formen, 7 kleine Stücke schneiden, 10 in Butter 12 goldbraun 13 braten. 14 Tomaten und Parmesan drüber. 18 Eine Portion hat 21 nur 435 Kalorien.
#   Toast          0 Toast übrig? 2 Ab ins Muffinblech. 5 Platt rollen, 7 in die Form drücken, 11 Schinken und ein Ei hinein, 16 Käse drauf. 18 Goldbraun backen. 20 Ein Stück hat 23 nur 210 Kalorien.
#   Mozzarella     0 Mozzarella-Sticks ohne Fritteuse. 3 Käse in Streifen schneiden, 7 erst in Ei, 10 dann in Cornflakes wälzen. 14 Einfrieren und 16 knusprig backen. 18 Ein Stick hat 21 nur 100 Kalorien.
#   Bananen        0 Bananen zu braun? 3 Ab in die Pfanne. 7 Zerdrücken, 8 Eier und Haferflocken dazu, 12 klein und 14 dick ausbacken. 16 Himbeeren und Honig drauf. 20 Ein Pancake hat 23 nur 105 Kalorien.
#   Tasse          0 Lust auf Kuchen? 3 Ab in die Mikrowelle. 7 Mehl, Kakao, 9 Ei und 11 Skyr verrühren, 13 Schokolade in die Mitte, 17 90 Sekunden warten. 20 Die ganze Tasse hat 24 nur 335 Kalorien.
#   Plätzchen      0 Plätzchen übrig? 2 Ab auf die Beeren. 6 Grob zerbröseln, 8 Haferflocken dazu, 10 dick auf gefrorene Beeren streuen. 15 Goldbraun backen, 17 Vanille-Skyr drauf. 19 Eine Portion hat 22 nur 315 Kalorien.
P = {
 "KartoffelsalatAuflauf": {
  "A": [s(0.1, 2.4, 2), s(3.4, 4.95, 6), s(5.2, 7.4, 10), s(7.75, 9.2, 14), s(9.3, 10.2, 16), s(1.0, 2.45, 18, E, NAH), s(10.6, 11.85, 21), s(12.3, 14.95, ENDE)]},
 "PlaetzchenCrumble": {
  "A": [s(0.4, 2.1, 2), s(2.35, 3.95, 6), s(1.0, 2.15, 8, E, NAH), s(4.06, 5.15, 10), s(6.2, 7.95, 15), s(8.3, 10.2, 17), s(12.7, 13.95, 19), s(13.9, 14.95, 22, "ganz", NAH), s(10.28, 12.6, ENDE)]},
 # ---------------- Probe-Reels ----------------
 "KlossteigGnocchi": {
  "D": [s(0.05, 2.4, 2), s(5.1, 6.25, 5), s(2.55, 4.95, 10), s(9.02, 10.0, 13), s(1.5, 2.4, 14, E, NAH), s(10.1, 11.5, 18), s(11.5, 12.2, 21, "ganz", NAH), s(12.3, 13.85, d=2.0), s(13.9, 14.97, ENDE)],
  "F": [s(10.1, 12.2, 2), s(5.1, 6.25, 5), s(2.55, 4.95, 10), s(9.02, 10.0, 13), s(1.5, 2.4, 14, E), s(10.6, 12.2, 18, "ganz", NAH), s(0.2, 1.3, 21), s(12.3, 13.85, d=2.0), s(13.9, 14.97, ENDE)]},
 "ToastMuffins": {
  "D": [s(0.05, 2.45, 5), s(2.6, 3.8, 7), s(0.4, 1.7, 11, "ganz", NAH), s(5.32, 6.45, 16), s(6.5, 7.7, 18), s(7.9, 9.95, 20), s(10.4, 11.3, 23), s(12.62, 14.97, ENDE)],
  "F": [s(12.62, 14.97, 5), s(2.6, 3.8, 7), s(0.4, 1.9, 11), s(5.32, 6.45, 16), s(6.5, 7.7, 18), s(7.9, 9.95, 20), s(10.4, 11.3, 23), s(12.62, 14.97, ENDE, "ganz", NAH)]},
 "MozzarellaSticks": {
  "D": [s(0.05, 2.45, 3), s(2.6, 4.9, 7), s(5.9, 7.4, 10), s(7.6, 9.8, 14), s(0.4, 2.45, 18, "ganz", NAH), s(10.1, 11.1, 21), s(12.35, 14.97, ENDE)],
  "F": [s(12.35, 14.97, 3), s(2.6, 4.9, 7), s(5.9, 7.4, 10), s(7.6, 9.8, 14), s(0.05, 2.45, 18), s(10.1, 11.1, 21), s(12.35, 14.97, ENDE, "ganz", NAH)]},
 "BananenPancakes": {
  "D": [s(0.05, 2.45, 7), s(3.6, 4.9, 8), s(5.0, 7.4, 12), s(7.95, 10.1, 16), s(10.3, 12.4, 20), s(1.5, 2.45, 23, "ganz", NAH), s(12.6, 14.97, ENDE)],
  "F": [s(10.3, 12.4, 7), s(3.6, 4.9, 8), s(5.0, 7.4, 12), s(7.95, 8.9, 14), s(0.6, 2.2, 16), s(10.6, 12.4, 20, "ganz", NAH), s(1.5, 2.45, 23, "ganz", NAH), s(12.6, 14.97, ENDE)]},
 "TassenKuchen": {
  "D": [s(0.05, 2.45, 7), s(2.65, 4.05, 9), s(4.25, 4.9, 11), s(5.4, 7.2, 13), s(7.5, 9.3, 17), s(0.4, 2.45, 20, "ganz", NAH), s(10.4, 11.7, 24), s(12.35, 14.97, ENDE)],
  "F": [s(12.6, 14.97, 7), s(2.65, 4.05, 9), s(4.25, 4.9, 11), s(5.4, 7.2, 13), s(7.5, 9.3, 17), s(0.15, 2.4, 20), s(10.4, 11.7, 24), s(12.35, 14.97, ENDE, "ganz", NAH)]}}
OEFF = ("KartoffelsalatAuflauf", "PlaetzchenCrumble")   # öffentliche Reels, der Rest sind Probe-Reels
HOOK = {"KartoffelsalatAuflauf": "Kartoffelsalat übrig?|Ab in den Ofen!", "PlaetzchenCrumble": "Plätzchen übrig?|Ab auf die Beeren!", "KlossteigGnocchi": "Kloßteig übrig?|Mach Gnocchi draus!",
        "ToastMuffins": "Toast übrig?|Ab ins Muffinblech!", "MozzarellaSticks": "Keine Fritteuse?|Ab in den Ofen!", "BananenPancakes": "Bananen zu braun?|Ab in die Pfanne!", "TassenKuchen": "Lust auf Kuchen?|Ab in die Mikrowelle!"}
ERST = {"KartoffelsalatAuflauf": {"A": "Ofen-Zeitraffer"}, "PlaetzchenCrumble": {"A": "Plätzchen zerbröseln"}, "KlossteigGnocchi": {"D": "Gnocchi brutzeln", "F": "voller Teller"},
        "ToastMuffins": {"D": "Glas drückt den Toast", "F": "Eigelb läuft"}, "MozzarellaSticks": {"D": "Ofen-Zeitraffer", "F": "Käsefäden"}, "BananenPancakes": {"D": "Pancake wenden", "F": "Turm mit Honig"},
        "TassenKuchen": {"D": "Kuchen geht auf", "F": "flüssiger Kern"}}
def jobs(namen=None):
    T = json.load(open(HIER + "/tr2612_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": HF + f"testreels2612/roh/{n}.mp4", "voice": None, "text": T[n]["sprecher"], "ziel": "testreels2612",
             "fassungen": {x: {"teile": t, "hook": HOOK[n], "art": f"{ERST[n][x]} zuerst · Frage oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__": print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
