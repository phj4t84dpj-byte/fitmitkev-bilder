# -*- coding: utf-8 -*-
# Schnittplan der Probe-Reels Mi 23.12.2026 (T031–T050): 5 Rohvideos × 4 Fassungen für tools/testreels/fassungen.py.
# Was heute getestet wird: Am 22.12. war die erste Szene je Fassung anders. Heute ist die erste Szene bei A, B und C GLEICH (Ofen, beim
#   Glücksschweinchen das Basteln), nur der Text oben ist verschieden. D ist eine Kurzfassung (rund 8 s).
#   A ohne Text-Hook · B Text-Hook mit Zahl (Kalorien) · C Text-Hook mit Frage oder Gefühl · D Kurzfassung: Ofen → Ergebnis, nur Geräusche, Text die ganze Zeit
# „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt. Stimm-Links stehen in einer privaten Datei (nicht im Repo):
#   python3 plan2312.py <stimmen.json> [Name,Name]   →   JOBS für fassungen.py
import json, sys, os
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
HIER = os.path.dirname(os.path.abspath(__file__))
def s(a, b, bis=None, halt=None, crop=None, d=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("d", d), ("halt", halt), ("crop", crop)):
        if v is not None: p[k] = v
    return p
G = "ganz"
KB = [0.08, 0.16, 0.92, 1.0]     # Berliner S2: Messergriff und Fingerspitzen oben (bis 15 % der Höhe)
BL = [0.05, 0.10, 0.95, 1.0]     # Käsekuchen S4: Fingerspitzen oben (Blaubeeren fallen)
ZT = [0.03, 0.06, 0.97, 1.0]     # Zupfbrot S6: Fingerspitze oben an der Zange (12,2–13,1 s)
QS = [0.0, 0.05, 0.95, 1.0]      # Käsekuchen S2: Fingerspitze oben rechts am Schneebesen
NAH = [0.10, 0.16, 0.90, 0.96]   # zweite Verwendung einer Szene, näher heran
# Sprecher (Wort-Nummern):
#   Berliner   0 Berliner aus dem Ofen statt aus dem Fett. 8 Hefeteig teilen, 10 Kugeln formen 12 und goldbraun backen. 15 Mit Marmelade füllen, 18 Puder drauf. 20 Ein Berliner hat nur 24 160 Kalorien.
#   Puffs      0 Käse-Puffs aus vier Zutaten, 4 der Snack für Silvester. 8 Körnigen Frischkäse, Eier, Käse und Mehl verrühren, 15 ab ins Muffinblech 18 und backen. 20 Ein Stück hat nur 24 80 Kalorien.
#   Zupfbrot   0 Zupfbrot ohne Hefe, 3 perfekt zum Raclette. 6 Kugeln in die Form, 10 Kräuterbutter 11 und Käse drauf, 14 goldbraun backen. 16 Jeder zupft sich sein Stück. 21 Ein Stück hat nur 25 155 Kalorien.
#   Schweinchen 0 Glücksschweinchen für Silvester, 3 ganz ohne Hefe. 6 Teig ausstechen, 8 Nase und Ohren drauf, 12 Rosinen als Augen 15 und ab in den Ofen. 20 Ein Schweinchen hat nur 24 150 Kalorien.
#   Käsekuchen 0 Ein ganzer Käsekuchen nur für dich. 6 Quark, Ei und Puddingpulver verrühren, 11 Blaubeeren rein 13 und goldbraun backen. 16 Der ganze Kuchen hat nur 21 340 Kalorien 23 und 38 Gramm Eiweiß.
LANG = {
 "BerlinerOfen": [s(0.05, 2.45, 8), s(3.0, 4.9, 10, G, KB), s(5.05, 7.2, 13, G), s(1.3, 2.45, 15, G, NAH), s(7.6, 9.4, 18, G), s(9.7, 12.1, 21, G), s(12.3, 14.95, "ende", G)],
 "KaesePuffs": [s(0.05, 2.45, 4), s(9.6, 11.4, 8), s(2.6, 4.9, 13, G), s(5.1, 7.3, 18, G), s(7.7, 9.4, 20, G), s(11.6, 14.95, "ende", G)],
 "Zupfbrot": [s(0.05, 3.35, 6), s(3.6, 5.35, 10, G), s(5.6, 7.7, 12, G), s(8.3, 9.85, 14, G), s(2.2, 3.35, 16, G, NAH), s(12.95, 14.95, 21, G, ZT), s(10.0, 11.85, d=1.75), s(13.1, 14.95, "ende", G)],
 "Gluecksschweinchen": [s(5.3, 8.15, 6, G), s(2.6, 4.9, 8, G), s(5.3, 6.95, 12, G, NAH), s(7.1, 8.15, 15, G, NAH), s(0.05, 1.2, 20), s(10.55, 12.4, 25, G), s(13.05, 14.95, "ende", G)],
 "KaesekuchenFuerDich": [s(0.05, 2.45, 6), s(2.6, 4.9, 9, G, QS), s(5.5, 7.4, 11, G), s(7.7, 9.3, 13, G, BL), s(1.3, 2.45, 16, G, NAH), s(9.6, 11.65, d=2.2), s(11.8, 14.95, "ende", G)]}
KURZ = {
 "BerlinerOfen": [s(0.05, 2.45, d=2.4), s(7.7, 9.3, d=1.6), s(9.9, 11.3, d=1.4), s(12.3, 14.9, d=2.6)],
 "KaesePuffs": [s(0.05, 2.45, d=2.4), s(9.9, 11.2, d=1.3), s(12.4, 14.95, d=2.55), s(2.7, 4.4, d=1.7)],
 "Zupfbrot": [s(0.6, 3.35, d=2.75), s(10.1, 11.5, d=1.4), s(12.95, 14.95, d=2.0, crop=ZT), s(6.9, 8.1, d=1.2)],
 "Gluecksschweinchen": [s(5.3, 8.15, d=2.85), s(0.05, 1.2, d=1.15), s(10.55, 12.1, d=1.55), s(13.05, 14.9, d=1.85)],
 "KaesekuchenFuerDich": [s(0.05, 2.45, d=2.4), s(9.8, 11.4, d=1.6), s(12.6, 14.95, d=2.35), s(5.6, 6.9, d=1.3)]}
KURZ["KaesePuffs"] = [KURZ["KaesePuffs"][i] for i in (0, 3, 1, 2)]; KURZ["Zupfbrot"] = [KURZ["Zupfbrot"][i] for i in (0, 3, 1, 2)]; KURZ["KaesekuchenFuerDich"] = [KURZ["KaesekuchenFuerDich"][i] for i in (0, 3, 1, 2)]
TEXTE = {   # B Zahl, C Frage/Gefühl, D Kurzfassung (steht die ganze Zeit)
 "BerlinerOfen": ("160 statt 300 Kalorien", "160", "Berliner oder Krapfen:|Wie heißen die bei euch?", "Berliner aus dem Ofen|160 Kalorien pro Stück", "160"),
 "KaesePuffs": ("Nur 80 Kalorien pro Stück", "80", "Auf jeder Party|als Erstes weg", "Käse-Puffs aus 4 Zutaten|80 Kalorien pro Stück", "80"),
 "Zupfbrot": ("155 statt 240 Kalorien", "155", "Stell das auf den Tisch|und schau, was passiert", "Zupfbrot ohne Hefe|155 Kalorien pro Stück", "155"),
 "Gluecksschweinchen": ("150 statt 260 Kalorien", "150", "Für jemanden, dem du|Glück wünschst", "Glücksschweinchen ohne Hefe|150 Kalorien pro Stück", "150"),
 "KaesekuchenFuerDich": ("Der ganze Kuchen:|nur 340 Kalorien", "340", "Für alle, die ungern|Kuchen teilen", "Käsekuchen nur für dich|340 Kalorien, 38 g Eiweiß", "340")}
P = {}
for n in LANG:
    b, bg, c, d, dg = TEXTE[n]
    P[n] = {"A": {"teile": LANG[n]}, "B": {"hook": b, "hook_gelb": bg, "hook_dauer": 3.0, "teile": LANG[n]}, "C": {"hook": c, "hook_dauer": 3.0, "teile": LANG[n]},
            "D": {"asmr": True, "hook": d, "hook_gelb": dg, "hook_dauer": 60, "teile": KURZ[n]}}
ERST = {n: ("Basteln zuerst" if n == "Gluecksschweinchen" else "Ofen zuerst") for n in LANG}
TON = {"A": "ohne Text oben", "B": "Text mit Zahl", "C": "Text mit Frage/Gefühl", "D": "Kurzfassung, nur Geräusche"}
def jobs(stimmen, namen=None):
    T = json.load(open(HIER + "/tr2312_texte.json")); out = []
    for n, f in P.items():
        if namen and n not in namen: continue
        for x, v in f.items(): v["art"] = f"{ERST[n]} · {TON[x]}"
        out.append({"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": HF + f"testreels2312/roh/{n}.mp4", "voice": stimmen.get(n), "text": T[n]["sprecher"], "ziel": "testreels2312", "fassungen": f})
    return out
if __name__ == "__main__":
    print(json.dumps(jobs(json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}, sys.argv[2].split(",") if len(sys.argv) > 2 else None), ensure_ascii=False))
