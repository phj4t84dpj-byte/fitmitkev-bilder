# -*- coding: utf-8 -*-
# Schnittplan für die zwei neuen öffentlichen Reels am Di 29.12.2026 (Facebook + Instagram), geschnitten mit tools/testreels/fassungen.py:
#   16:50 Knusper-Tortellini aus dem Ofen (D: Ofen-Zeitraffer zuerst, ein 15-s-Rohvideo) · 19:00 Fächerkartoffeln mit Käse vom Blech (D: Ofen-Zeitraffer zuerst;
#   zweites der vier Reels mit 20–22 s, zwei Rohvideos: FaecherKartoffeln + FaecherKartoffelnB = Verlängerung, das zweite beginnt bei 15,0 s).
# Beide mit kurzer Frage oben, Stimme und Untertiteln. „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt.
#   python3 plan2912r.py > plan_2912r.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
# Rohvideos (60er-Bogen, Rand-Lupen, sprung_pruefen.py vom 26.12.) – was ich weglasse („Keine KI-Fehler“):
#   KnusperTortellini  Öl nur 4,5–5,25 (das Kännchen gießt lange; im Rezept stehen 2 EL). Paprika nur bis 5,97: bei 6,08 verschwindet das Schälchen von einem Bild zum nächsten.
#                      Parmesan 6,27–7,05 mit RE12: bei 6,38–6,62 ist am rechten Rand eine Fingerkuppe. Öl, Paprika, Parmesan und Löffel bekommen denselben Ausschnitt (gleiches Bild).
#                      Unterheben nur 7,32–7,85: bei 7,92 und 8,55 ist am rechten Rand ein Finger. Dip nur 9,78–10,8 (bei 10,88 Finger rechts oben) und 11,32–12,25 (Löffel ruht).
#   FaecherKartoffeln  Messer-Szene 5,29–7,5 bleibt ganz draußen: Das Messer schneidet längs durch die Mitte statt quer. Die Szene davor (Kartoffel liegt eingeschnitten
#                      zwischen zwei Kochlöffeln) zeigt den Trick ohne Messer; sie läuft zweimal, beim zweiten Mal näher. Pinsel 7,55–10,3 und Käse-Löffel 10,42–12,3: am rechten Rand kein Finger.
#   FaecherKartoffelnB = Verlängerung von FaecherKartoffeln (Muse „video_extend“): 0–2,9 ruhiges Bild der fertigen Kartoffel, Dip 3,05–4,45 und 5,6–6,5 (bei 4,54 springt das Bild
#                      auf den fertig gerührten Dip, näher), Platte 6,85–10,3, Teller 10,55–14,95. Kein Finger am Löffelstiel, keine Sprünge.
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
RE12 = [0.0, 0.06, 0.88, 0.94]   # ohne die rechten 12 % (Fingerkuppe am Rand)
# Sprecher (Wort-Nummern):
#   Tortellini  0 Tortellini als Silvester-Snack, 3 knusprig aus dem Ofen. 7 Mit Öl, 9 Paprika 10 und Parmesan 12 mischen 13 und backen. 15 Dazu ein Kräuter-Dip 18 aus Quark.
#               20 Eine Portion hat nur 24 240 25 Kalorien.
#   Fächer      0 Fächerkartoffeln für Silvester. 3 Der Trick: 5 zwischen zwei Kochlöffeln einschneiden, 9 so bleibt die Kartoffel unten ganz. 15 Mit Knoblauchöl bestreichen und backen.
#               20 Dann Käse in die Schlitze 25 und noch mal kurz 29 in den Ofen. 32 Dazu ein schneller 35 Kräuterquark. 36 Eine Kartoffel hat nur 40 155 41 Kalorien.
ROH = {"FaecherKartoffeln": ["FaecherKartoffeln", "FaecherKartoffelnB"]}
P = {
 "KnusperTortellini": {   # D: Ofen-Zeitraffer · fertige Schüssel (näher) · Öl · Paprika · Parmesan · unterheben · Ofen näher · Dip rühren · Dip fertig · Schüssel näher · Schlussbild
  "D": [s(0.05, 2.95, None, "ganz", None, 2.9), s(13.6, 14.95, 7, AN, NAH), s(4.5, 5.25, 9, "ganz", RE12), s(5.38, 5.97, 10, "ganz", RE12), s(6.27, 7.05, 12, "ganz", RE12),
        s(7.32, 7.85, 13, "ganz", RE12), s(1.9, 2.95, 15, "ende", NAH), s(9.78, 10.8, 18), s(11.32, 12.25, 20), s(12.33, 13.45, 24, "ganz", NAH), s(12.33, 14.95, ENDE, AN)]},
 "FaecherKartoffeln": {   # D: Ofen-Zeitraffer · Kartoffel zwischen zwei Kochlöffeln · dieselbe näher · Pinsel · Käse vom Löffel · Ofen näher · fertige Kartoffel ganz nah · Dip rühren · Dip fertig · Platte · Schlussbild
  "D": [s(0.05, 2.9, 5), s(3.02, 5.22, 9), s(3.6, 5.22, 15, "ganz", NAH), s(7.55, 10.3, 20, AN), s(10.42, 12.3, 25, "ende"), s(1.3, 2.9, 29, "ende", NAH),
        s(12.55, 14.95, 32, AN), s(B + 3.05, B + 4.45, 35, AN), s(B + 5.6, B + 6.5, 36), s(B + 6.85, B + 10.3, 41, AN), s(B + 10.55, B + 14.95, ENDE, AN)]}}
HOOK = {"KnusperTortellini": "Tortellini als Snack?|Knusprig aus dem Ofen!", "FaecherKartoffeln": "Fächerkartoffeln?|Der Kochlöffel-Trick!"}
# Gewählte Stimm-Fassungen (stimmen_pruefen.py, Ähnlichkeit zu Kevs Probe): KnusperTortellini a 0,901 (11,66 s) · FaecherKartoffeln a 0,907 (17,12 s; Nachlauf 2,2 s → rund 19,3 s).
ERST = {"KnusperTortellini": {"D": "Ofen-Zeitraffer"}, "FaecherKartoffeln": {"D": "Ofen-Zeitraffer"}}
def roh(n):
    r = ROH.get(n, n)
    return [HF + f"reels2912/roh/{x}.mp4" for x in r] if isinstance(r, list) else HF + f"reels2912/roh/{r}.mp4"
def jobs(namen=None):
    T = json.load(open(HIER + "/tr2912r_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": roh(n), "voice": None, "text": T[n]["sprecher"], "ziel": "reels2912",
             "fassungen": {x: {"teile": t, "hook": HOOK[n], "art": f"{ERST[n][x]} zuerst · Frage oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__": print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
