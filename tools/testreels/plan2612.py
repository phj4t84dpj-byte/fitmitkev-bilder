# -*- coding: utf-8 -*-
# Schnittplan Sa 26.12.2026 für tools/testreels/fassungen.py: die zwei neuen öffentlichen Reels (14:00 Kartoffelsalat-Auflauf mit Ofen-Anfang, 19:00 Plätzchen-Crumble), je EINE Fassung A.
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
#   Plätzchen      0 Plätzchen übrig? 2 Ab auf die Beeren. 6 Grob zerbröseln, 8 Haferflocken dazu, 10 dick auf gefrorene Beeren streuen. 15 Goldbraun backen, 17 Vanille-Skyr drauf. 19 Eine Portion hat 22 nur 315 Kalorien.
P = {
 "KartoffelsalatAuflauf": {
  "A": [s(0.05, 2.45, 2), s(3.35, 4.95, 6), s(5.2, 7.4, 10), s(7.75, 9.2, 14), s(9.3, 10.2, 16), s(1.0, 2.45, 18, E, NAH), s(10.3, 12.2, 21), s(12.5, 14.95, ENDE)]},
 "PlaetzchenCrumble": {
  "A": [s(0.05, 2.15, 2), s(2.35, 3.95, 6), s(1.0, 2.15, 8, E, NAH), s(4.1, 5.1, 10), s(6.2, 7.95, 15), s(8.3, 10.2, 17), s(12.7, 13.95, 19), s(13.9, 14.95, 22, "ganz", NAH), s(10.4, 12.6, ENDE)]}}
HOOK = {"KartoffelsalatAuflauf": "Kartoffelsalat übrig?|Ab in den Ofen!", "PlaetzchenCrumble": "Plätzchen übrig?|Ab auf die Beeren!"}
ERST = {"KartoffelsalatAuflauf": {"A": "Ofen-Zeitraffer"}, "PlaetzchenCrumble": {"A": "Plätzchen zerbröseln"}}
def jobs(namen=None):
    T = json.load(open(HIER + "/tr2612_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": HF + f"testreels2612/roh/{n}.mp4", "voice": None, "text": T[n]["sprecher"], "ziel": "testreels2612",
             "fassungen": {x: {"teile": t, "hook": HOOK[n], "art": f"{ERST[n][x]} zuerst · Frage oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__": print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
