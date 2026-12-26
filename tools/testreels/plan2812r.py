# -*- coding: utf-8 -*-
# Schnittplan für die zwei neuen öffentlichen Reels am Mo 28.12.2026 (Facebook + Instagram), geschnitten mit tools/testreels/fassungen.py:
#   16:50 Hack-Muffins mit Käsekern (E: Ofen-Zeitraffer zuerst, 15-s-Rohvideo) · 19:00 Mini-Langos ohne Fritteuse (D: Wenden in der Pfanne zuerst;
#   erstes der vier Reels mit 20–22 s, zwei Rohvideos: MiniLangos + MiniLangosB2, das zweite beginnt bei 15,0 s).
# Beide mit kurzer Frage oben, Stimme und Untertiteln. „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt.
#   python3 plan2812r.py > plan_2812r.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
# Rohvideos (60er-Bogen, Lupe, sprung_pruefen.py vom 26.12.) – was ich weglasse („Keine KI-Fehler“):
#   HackMuffins   Käsewürfel-Szene nur 5,35–6,7: danach liegt der Löffel in der Mulde und der Würfel ist kurz weg. Schüssel mit Ausschnitt RE8 (Löffelstiel am rechten Rand).
#                 Im Rohvideo springt das Bild bei 3,96 (Schüssel roh → vermengt) und bei 13,92 (Messer im Muffin → Hälften auseinander, Käse läuft): beides als Schnitt genutzt.
#   MiniLangos    Pfanne nur 0,05–1,82: ab 1,95 drückt ein dickes schwarzes Werkzeug von rechts auf den Fladen. (Mit Ende 1,75 kürzte fassungen.py auf 1,53, weil es das Wenden bei 1,55
#                 für einen Szenenwechsel hält und dieser dann näher als 0,25 s am Ende lag; der Fladen landete nicht mehr.) Schüssel mit RE16: bei 4,27 ist am rechten Rand eine Fingerkuppe.
#                 Nudelholz nur 6,3–7,95 (bei 8,04 verschwindet es von einem Bild zum nächsten) und mit LI20: am linken Ende hat es rötliche Flecken. Pinsel 11,0–12,65 und Löffel 12,8–14,4 (Sprung bei 12,71 dazwischen).
#   MiniLangosB2  = Verlängerung von MiniLangos (Muse „video_extend“): beginnt auf dem letzten Bild, Fladen sehen gleich aus. Käse erst ab 1,2 (bei 0,88 springt das Bild,
#                 bei 1,0 hängt der Käse einen Moment ohne Löffel im Bild), Schnittlauch 3,65–5,1 (bei 3,5 dasselbe). Der erste Versuch MiniLangosB (Fladen wie frittiert,
#                 beim Anschnitt 3–4 cm dick) wird nicht benutzt; MiniLangosB3 ist Reserve.
# Gewählte Stimm-Fassungen (stimmen_pruefen.py, Ähnlichkeit zu Kevs Probe): HackMuffins a 0,892 · MiniLangos c 0,895 (die Stimme sagt „Langosch“, so spricht man es).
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
RE8 = [0.0, 0.04, 0.92, 0.96]    # ohne die rechten 8 % (dort verlässt ein Stiel das Bild)
RE16 = [0.0, 0.08, 0.84, 0.92]   # ohne die rechten 16 % (Fingerkuppe am Rand)
LI20 = [0.2, 0.1, 1.0, 0.9]      # ohne die linken 20 % (Nudelholz: am linken Ende drehen sich rötliche Flecken mit)
# Sprecher (Wort-Nummern):
#   Hack    0 Hackbraten als Muffin, 3 mit Käsekern. 5 Hack würzen, 7 ins Muffinblech drücken, 10 Käse in die Mitte, 14 noch mal Hack darauf 18 und backen. 20 Ein Stück hat nur 24 105 25 Kalorien.
#   Langos  0 Langos für Silvester, 3 ganz ohne Fritteuse. 6 Mehl, Quark und Backpulver verkneten, 11 kleine Fladen ausrollen 14 und in der Pfanne backen, bis sie Blasen werfen.
#           23 Dann Knoblauchwasser drauf, 26 mit Quark bestreichen 29 und Käse darüber. 32 Außen knusprig, 34 innen weich. 36 Ein Mini-Langos hat nur 185 Kalorien.
ROH = {"MiniLangos": ["MiniLangos", "MiniLangosB2"]}
P = {
 "HackMuffins": {   # E: Ofen-Zeitraffer · Käse läuft (näher) · Schüssel · Käsewürfel · Hack darauf · Ofen näher · fertige Muffins auf dem Brett · Messer schneidet an · Käse läuft
  "E": [s(0.05, 2.45, 3), s(13.97, 14.95, 5, "ganz", NAH), s(2.55, 3.9, 7, "ganz", RE8), s(5.35, 6.7, 10), s(7.55, 10.1, 18), s(1.2, 2.45, 20, "ganz", NAH),
        s(10.25, 12.35, 25), s(13.05, 13.9, None, "ganz", None, 0.85), s(13.97, 14.95, ENDE)]},   # der Sprung bei 13,92 liegt genau zwischen den letzten zwei Teilen
 "MiniLangos": {    # D: Wenden in der Pfanne · Platte mit den fertigen · Schüssel · Nudelholz · Pfanne mit Blasen · Pinsel · Quark-Creme · Käse · Schnittlauch · Platte näher · Schlussbild
  "D": [s(0.05, 1.82, 3), s(B + 6.4, B + 8.4, 6), s(3.05, 5.45, 11, "ganz", RE16), s(6.3, 7.95, 14, "ganz", LI20), s(8.45, 10.9, 23), s(11.0, 12.65, 26, "ganz", RE8),
        s(12.8, 14.4, 29, "ganz", RE8), s(B + 1.2, B + 2.95, 32, "ganz", RE8), s(B + 3.65, B + 5.1, 34, "ganz", RE8), s(B + 8.7, B + 10.2, 36), s(B + 10.5, B + 14.95, ENDE, AN)]}}
HOOK = {"HackMuffins": "Hackbraten als Muffin?|Mit flüssigem Käsekern!", "MiniLangos": "Langos ohne Fritteuse?|Geht in der Pfanne!"}
ERST = {"HackMuffins": {"E": "Ofen-Zeitraffer"}, "MiniLangos": {"D": "Wenden in der Pfanne"}}
WAHL = {"HackMuffins": "a", "MiniLangos": "c"}
def roh(n):
    r = ROH.get(n, n)
    return [HF + f"reels2812/roh/{x}.mp4" for x in r] if isinstance(r, list) else HF + f"reels2812/roh/{r}.mp4"
def jobs(namen=None):
    T = json.load(open(HIER + "/tr2812r_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": roh(n), "voice": None, "text": T[n]["sprecher"], "ziel": "reels2812",
             "fassungen": {x: {"teile": t, "hook": HOOK[n], "art": f"{ERST[n][x]} zuerst · Frage oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__": print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
