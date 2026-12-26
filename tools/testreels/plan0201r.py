# -*- coding: utf-8 -*-
# Schnittplan für das neue öffentliche Reel am Sa 2.1.2027, 19:00 (Facebook + Instagram), geschnitten mit tools/testreels/fassungen.py:
#   Germknödel als Kuchen (D: Ofen-Zeitraffer zuerst; ein Muse-Rohvideo, 6 Einstellungen).
# Mit kurzer Frage oben, Stimme und Untertiteln. „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt.
#   python3 plan0201r.py > plan_0201r.json   (ohne Stimme; der Link kommt beim HF-Job über env STIMMEN)
# Rohvideo geprüft am Sa 26.12. (Übersicht, sprung_pruefen.py 0 Funde, Rand-Streifen der Mohn- und der Soßen-Szene, ganze Bilder der Form): keine Hand, keine Schrift, Geschirr ganz.
#   Ofen-Zeitraffer 0–2,5 · Springform mit Teigboden und Pflaumenmus 2,5–5,0 · Teigdeckel 5,0–7,5 · Mohn rieselt aus einer Schale auf den gebackenen Kuchen 7,5–10,25 ·
#   Vanillesoße läuft aus einem Kännchen über ein Stück 10,25–12,58 · Teller mit Stück, Mohn und Soße 12,58–15 (Teller unten, oben ruhige Wand mit Lichtern).
# Was ich beschneide („Keine KI-Fehler“):
#   Pflaumenmus-Szene: das Backpapier am oberen Rand der Form hat dunkle Flecken wie ein Aufdruck → oberes gutes Viertel weg (MUS) und erst ab 3,9.
#     Den ersten Halbsatz („Hefeteig in die Form“) zeigt deshalb die glatte Teigplatte aus der Deckel-Einstellung; beim „Teigdeckel“ kommt sie noch einmal näher.
#   Soßen-Szene: das Kännchen oben rechts wird ab etwa 11,0 unscharf und durchscheinend → erst ab 11,0 und ohne das obere Fünftel (OHNE_KANNE): die Soße läuft von oben ins Bild.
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
MUS = [0.14, 0.28, 0.86, 1.00]   # Pflaumenmus in der Form ohne den oberen Rand mit dem fleckigen Backpapier
OHNE_KANNE = [0.10, 0.20, 0.90, 1.00]   # Soße läuft über das Stück, ohne das obere Fünftel
# Sprecher (Wort-Nummern):
#   0 Germknödel als Kuchen. 3 Hefeteig in die Form, 7 Pflaumenmus darauf, 9 Teigdeckel drüber 11 und goldbraun backen. 14 Dazu Mohn und 17 warme Vanillesoße.
#   19 Ein Stück hat nur 210 24 Kalorien.   (Aufnahme a: 0,918 · Stimme endet nach 12,22 s → Reel rund 14,0 s; Whisper schreibt „Gärmknödel“, gesprochen ist es richtig)
P = {
 "GermknoedelKuchen": {   # D: Ofen-Zeitraffer · Teigplatte in der Form · Pflaumenmus (ohne oberen Rand) · Teigdeckel näher · Ofen näher · Mohn rieselt · Soße läuft über das Stück · Teller näher · Teller
  "D": [s(0.05, 2.4, 3), s(5.2, 7.4, 7, AN), s(3.9, 4.92, 9, AN, MUS), s(6.2, 7.4, 11, AN, NAH), s(0.9, 2.4, 14, "ende", NAH), s(7.7, 10.15, 17, AN),
        s(11.0, 12.5, 19, AN, OHNE_KANNE), s(12.75, 14.95, 24, AN, NAH), s(12.75, 14.95, ENDE, "ende")]}}
ERST = {"GermknoedelKuchen": {"D": "Ofen-Zeitraffer"}}
def roh(n): return HF + f"reels0201/roh/{n}.mp4"
def jobs(namen=None):
    T = json.load(open(HIER + "/tr0201r_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": roh(n), "voice": None, "text": T[n]["sprecher"], "ziel": "reels0201",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · Frage oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__": print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
