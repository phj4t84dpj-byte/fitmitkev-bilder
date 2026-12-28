# -*- coding: utf-8 -*-
# Schnittplan für das öffentliche Reel am So 3.1.2027, 19:00: Pizza-Baguettes (D: Ofen-Zeitraffer zuerst; ein Muse-Rohvideo, 6 Einstellungen).
#   python3 plan0301r.py > plan_0301r.json   (ohne Stimme; der Link kommt beim HF-Job über env STIMMEN)
# Beschnitten: Soßen-Szene erst ab 6,1 und ohne das obere Fünftel (vorher ist oben das Kännchen zu sehen).
import json, sys, os
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
HIER = os.path.dirname(os.path.abspath(__file__))
def s(a, b, bis=None, halt="ganz", crop=None, d=None, zeit=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("d", d), ("zeit", zeit), ("halt", halt), ("crop", crop)):
        if v is not None: p[k] = v
    return p
E, ENDE, AN = "ende", "ende", "anfang"
NAH = [0.10, 0.16, 0.90, 0.96]   # zweite Verwendung einer Szene, näher heran
KAESE = [0.14, 0.28, 0.86, 1.00]   # Käse fällt, ohne die Schale oben
OHNE_OBEN = [0.10, 0.20, 0.90, 1.00]   # ohne das obere Fünftel (Kännchen, Finger am oberen Rand)
P = {"PizzaBaguettes": {   # D: Ofen-Zeitraffer · Käsefäden · Hälften · Soße · Käse fällt · Ofen näher · Käsefäden näher · Teller
  "D": [s(0.05, 2.65, 2), s(9.85, 12.3, 5, AN), s(2.9, 5.15, 7, AN), s(6.1, 7.2, 9, AN, OHNE_OBEN), s(7.9, 9.5, 13, AN, KAESE), s(0.5, 2.65, 18, "ganz", NAH), s(10.2, 12.3, 23, AN, NAH), s(12.6, 14.95, ENDE, AN)]}}
ERST = {"PizzaBaguettes": {"D": "Ofen-Zeitraffer"}}
def roh(n): return HF + f"testreels0301/roh/{n}.mp4"
def jobs(namen=None):
    T = json.load(open(HIER + "/tr0301r_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": roh(n), "voice": None, "text": T[n]["sprecher"], "ziel": "reels0301",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · Frage oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__": print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
