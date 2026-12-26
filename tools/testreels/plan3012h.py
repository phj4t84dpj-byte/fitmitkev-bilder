# -*- coding: utf-8 -*-
# Schnittplan für das neue öffentliche Reel am Mi 30.12.2026, 19:00 (Facebook + Instagram), geschnitten mit tools/testreels/fassungen.py:
#   Mini-Schinken-Käse-Hörnchen aus Quark-Teig (D: Ofen-Zeitraffer zuerst; zwei Rohvideos: MiniHoernchen + MiniHoernchenB, das zweite beginnt bei 15,0 s).
# Mit kurzer Frage oben, Stimme und Untertiteln. „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt.
#   python3 plan3012h.py > plan_3012h.json   (ohne Stimme; der Link kommt beim HF-Job über env STIMMEN)
# Rohvideos (60er-Bögen, Lupen, sprung_pruefen.py vom 26.12.) – was ich nehme und was nicht („Keine KI-Fehler“, „Was das Bild zeigt, steht im Rezept“):
#   MiniHoernchen   Ofen-Zeitraffer 0–3,5 · Teigkreis in Dreiecken 3,5–5,5 · Schinken und Käse auf den Dreiecken 5,5–7,5: brauchbar.
#                   NICHT: Pinsel-Szene 7,5–9,75 (Ei dick und deckend gelb, der Pinsel verschmilzt damit) · Anschnitt 9,75–11,79 und Teller 11,79–15:
#                   blättrig wie Croissant mit Waben. Das passt nicht zu einem Quark-Teig und nicht zum Satz „ohne Blätterteig“.
#   MiniHoernchenB  Ersatz-Video mit vier ruhigen Einstellungen ohne Werkzeug, Hörnchen wie kleine Brötchen: rohe Hörnchen auf dem Blech 0–3,8 ·
#                   gebacken auf dem Blech 3,9–6,9 · Anschnitt mit heller Brotkrume 7,0–10,9 · Teller 11,1–15 (Teller unten, oben ruhige Wand). Keine Sprünge.
import json, sys, os
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
HIER = os.path.dirname(os.path.abspath(__file__))
def s(a, b, bis=None, halt="ganz", crop=None, d=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("d", d), ("halt", halt), ("crop", crop)):
        if v is not None: p[k] = v
    return p
ENDE = "ende"; AN = "anfang"; B = 15.0   # B: Beginn des zweiten Rohvideos
NAH = [0.10, 0.16, 0.90, 0.96]   # zweite Verwendung einer Szene, näher heran
# Sprecher (Wort-Nummern):
#   0 Schinken-Käse-Hörnchen fürs Silvester-Buffet, 3 ohne Hefe und 6 ohne Blätterteig. 8 Teig ausrollen, 10 in Dreiecke schneiden, 13 mit Schinken und Käse 17 aufrollen,
#   18 goldbraun backen. 20 Ein Hörnchen hat nur 24 110 25 Kalorien.
ROH = {"MiniHoernchen": ["MiniHoernchen", "MiniHoernchenB"]}
P = {
 "MiniHoernchen": {   # D: Ofen-Zeitraffer · Anschnitt (Brotkrume) · Teigkreis · Schinken und Käse · rohe Hörnchen · gebacken auf dem Blech · Anschnitt näher · Teller
  "D": [s(0.05, 3.45, 6), s(B + 7.1, B + 10.85, 8, AN), s(3.6, 5.45, 13), s(5.6, 6.7, 17), s(B + 1.0, B + 3.6, 18, AN), s(B + 3.95, B + 6.85, 20, AN),
        s(B + 8.6, B + 10.85, 24, AN, NAH), s(B + 11.1, B + 14.95, ENDE, AN)]}}
HOOK = {"MiniHoernchen": "Silvester-Buffet?|Die sind zuerst weg!"}
# Gewählte Stimm-Fassung (stimmen_pruefen.py, Ähnlichkeit zu Kevs Probe): c 0,888 (12,97 s; Nachlauf 1,6 s → rund 14,6 s).
ERST = {"MiniHoernchen": {"D": "Ofen-Zeitraffer"}}
def roh(n):
    r = ROH.get(n, n)
    return [HF + f"reels3012/roh/{x}.mp4" for x in r] if isinstance(r, list) else HF + f"reels3012/roh/{r}.mp4"
def jobs(namen=None):
    T = json.load(open(HIER + "/tr3012h_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": roh(n), "voice": None, "text": T[n]["sprecher"], "ziel": "reels3012",
             "fassungen": {x: {"teile": t, "hook": HOOK[n], "art": f"{ERST[n][x]} zuerst · Frage oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__": print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
