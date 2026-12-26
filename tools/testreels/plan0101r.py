# -*- coding: utf-8 -*-
# Schnittplan für das neue öffentliche Reel am Fr 1.1.2027, 16:50 (Facebook + Instagram), geschnitten mit tools/testreels/fassungen.py:
#   Mandarinen-Quarkauflauf in leicht (D: Ofen-Zeitraffer zuerst; ein Muse-Rohvideo, 6 Einstellungen).
# Mit kurzer Frage oben, Stimme und Untertiteln. „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt.
#   python3 plan0101r.py > plan_0101r.json   (ohne Stimme; der Link kommt beim HF-Job über env STIMMEN)
# Rohvideo geprüft am Sa 26.12. (Übersicht, sprung_pruefen.py 0 Funde, Rand-Lupe der Mandarinen-Szene): keine Hand, keine Schrift, Geschirr ganz.
#   Ofen-Zeitraffer 0–2,5 · Schüssel mit Quark, drei Eigelb, Grieß, Puddingpulver 2,5–5,0 · glatt gerührt mit Schneebesen 5,0–7,29 ·
#   Mandarinen gleiten aus einer Schale auf die Masse 7,29–9,79 (im ersten Bild schwebt die Schale kurz → erst ab 7,6) ·
#   Form mit Anschnitt 9,79–12,29 · Teller mit einem Stück, bestäubt 12,29–15 (Teller unten, oben ruhige Wand mit Lichtern).
import json, sys, os
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
HIER = os.path.dirname(os.path.abspath(__file__))
def s(a, b, bis=None, halt="ganz", crop=None, d=None, zeit=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("d", d), ("zeit", zeit), ("halt", halt), ("crop", crop)):
        if v is not None: p[k] = v
    return p
ENDE = "ende"; AN = "anfang"
NAH = [0.10, 0.16, 0.90, 0.96]   # zweite Verwendung einer Szene, näher heran
# Sprecher (Wort-Nummern):
#   0 Quarkauflauf mit Mandarinen wie früher, 5 nur in leicht. 8 Quark, Eigelb, Grieß 11 und Puddingpulver verrühren, 14 Mandarinen darauf und 17 goldbraun backen.
#   19 Eine Portion hat nur 315 24 Kalorien.   (Aufnahme b: 0,902 · Stimme endet nach 12,22 s → Reel rund 14,0 s)
P = {
 "MandarinenQuarkauflauf": {   # D: Ofen-Zeitraffer · Form mit Anschnitt · Schüssel mit Zutaten · glatt gerührt · Mandarinen gleiten · Ofen näher · Anschnitt näher · Teller
  "D": [s(0.05, 2.45, 5), s(9.95, 12.2, 8, AN), s(2.65, 4.95, 11, AN), s(5.15, 7.2, 14, AN), s(7.6, 9.7, 17, AN), s(0.6, 2.45, 19, "ende", NAH),
        s(10.4, 12.2, 24, AN, NAH), s(12.45, 14.95, ENDE, AN)]}}
ERST = {"MandarinenQuarkauflauf": {"D": "Ofen-Zeitraffer"}}
def roh(n): return HF + f"reels0101/roh/{n}.mp4"
def jobs(namen=None):
    T = json.load(open(HIER + "/tr0101r_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": roh(n), "voice": None, "text": T[n]["sprecher"], "ziel": "reels0101",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · Frage oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__": print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
