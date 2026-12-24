# -*- coding: utf-8 -*-
# Schnittplan für die zwei neuen öffentlichen Reels am So 27.12.2026 (Facebook + Instagram), geschnitten mit tools/testreels/fassungen.py:
#   16:50 Käse-Reis-Taler aus der Pfanne (D: Wenden in der Pfanne zuerst) · 19:00 Kirschenmichel wie bei Oma (E: Ofen-Zeitraffer zuerst).
# Beide mit kurzer Frage oben, Stimme und Untertiteln. „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt.
#   python3 plan2712r.py > plan_2712r.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
# Was ich in den Rohvideos weglasse (60er-Bogen und Lupe, „Keine KI-Fehler“):
#   KaeseReisTaler  Schüssel: Fingerspitze am rechten Rand bei 3,95–4,0 und 5,0 → nur 2,65–3,85 und 4,45–4,95, dazu Ausschnitt RND. Im Bild liegen 3 Eigelb → Rezept auf 3 Eier gestellt.
#                   Löffel-Szene erst ab 5,5 (bei 5,3 hängt Reis ohne Löffel in der Luft). Nahaufnahme 7,5–9,5 ganz weg (Käsefäden am Rand ringeln sich wie Schweineschwänzchen).
#                   Gabel-Szene: Fingerspitze am rechten Rand 12,6–13,2 und Dampf als Spirale oben ab 14,0 → erst ab 13,3 und Ausschnitt UNT.
#   Kirschenmichel  Brot schneiden: Finger oben links (3,0–3,45 · 3,9–4,5 · ab 4,95) → Ausschnitt MES. Fertige Form: Kräuterzweig unten links → HRB.
#                   Löffel-Szene: der Dampf über der Portion dreht sich ab 13,8 zu Kringeln (Lupe 24.12.) → ab 13,45 näher heran mit Ausschnitt KRP, der Dampf oben ist dann nicht mehr im Bild.
# Gewählte Stimm-Fassungen (stimmen_pruefen.py, Ähnlichkeit zu Kevs Probe): KaeseReisTaler b 0,857 (bei a und c hörte Whisper „Thala“ statt „Taler“) · Kirschenmichel c 0,895 (alle Wörter richtig).
import json, sys, os
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
HIER = os.path.dirname(os.path.abspath(__file__))
def s(a, b, bis=None, halt="ganz", crop=None, d=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("d", d), ("halt", halt), ("crop", crop)):
        if v is not None: p[k] = v
    return p
ENDE = "ende"
NAH = [0.10, 0.16, 0.90, 0.96]   # zweite Verwendung einer Szene, näher heran
RND = [0.0, 0.05, 0.90, 0.95]    # Reis-Schüssel: ohne den rechten Rand
UNT = [0.14, 0.28, 0.86, 1.0]    # Gabel bricht den Taler auf: nur der Teller unten (ohne rechten Rand, ohne Dampf-Spirale oben)
MES = [0.22, 0.22, 1.0, 1.0]     # Brot schneiden: ohne die Ecke oben links
HRB = [0.08, 0.0, 1.0, 0.92]     # fertige Form: ohne den Zweig unten links
NAB = [0.14, 0.10, 0.94, 0.90]   # fertige Form näher (auch ohne Zweig)
KRP = [0.04, 0.22, 0.82, 1.0]    # Löffel mit der Portion näher: ohne den Dampf oben, der sich ab 13,8 zu Kringeln dreht
# Sprecher (Wort-Nummern):
#   Reis    0 Reis übrig? 2 Mach Taler draus. 5 Mit Eiern und Käse verrühren, 10 löffelweise in die Pfanne setzen, 15 goldbraun braten. 17 Dazu Kräuter-Dip. 19 Eine Portion hat 22 nur 420 Kalorien.
#   Kirsch  0 Brötchen von gestern? 3 Ab in den Ofen. 7 In Scheiben schneiden, 10 Kirschen dazu, 12 Eiermilch drüber, 14 goldbraun backen. 16 Das ist Omas Kirschenmichel. 20 Eine Portion hat 23 nur 335 Kalorien.
P = {
 "KaeseReisTaler": {   # D: Wenden in der Pfanne · Schüssel (zwei Teile) · Löffel setzt Taler · goldbrauner Taler näher · Teller mit Dip · Gabel bricht auf · Teller näher
  "D": [s(0.1, 2.45, 5), s(2.65, 3.85, None, "ganz", RND, 1.2), s(4.45, 4.95, 10, "ganz", RND), s(5.5, 7.3, 15), s(1.45, 2.45, 17, "ganz", NAH), s(9.6, 11.6, 19),
        s(13.3, 14.85, None, "ganz", UNT, 1.9), s(9.6, 11.6, ENDE, "ganz", NAH)]},
 "Kirschenmichel": {   # E: Ofen-Zeitraffer · Brot schneiden · Kirschen · Eiermilch · Ofen näher · fertige Form · Form näher · Löffel hebt eine Portion · Portion näher
  "E": [s(0.05, 2.45, 7), s(2.7, 3.9, 10, "anfang", MES), s(5.5, 6.6, 12), s(7.7, 8.9, 14), s(1.2, 2.45, 16, "ganz", NAH), s(10.15, 12.05, 20, "ganz", HRB),
        s(10.4, 11.75, None, "anfang", NAB, 1.3), s(12.2, 13.45, None, "ganz", None, 1.35), s(13.45, 14.9, ENDE, "ganz", KRP)]}}
HOOK = {"KaeseReisTaler": "Reis übrig?|Mach Taler draus!", "Kirschenmichel": "Brötchen von gestern?|Ab in den Ofen!"}
ERST = {"KaeseReisTaler": {"D": "Wenden in der Pfanne"}, "Kirschenmichel": {"E": "Ofen-Zeitraffer"}}
WAHL = {"KaeseReisTaler": "b", "Kirschenmichel": "c"}
def jobs(namen=None):
    T = json.load(open(HIER + "/tr2712r_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": HF + f"reels2712/roh/{n}.mp4", "voice": None, "text": T[n]["sprecher"], "ziel": "reels2712",
             "fassungen": {x: {"teile": t, "hook": HOOK[n], "art": f"{ERST[n][x]} zuerst · Frage oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__": print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
