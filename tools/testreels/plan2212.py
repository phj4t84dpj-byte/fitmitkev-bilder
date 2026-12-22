# -*- coding: utf-8 -*-
# Schnittplan der Probe-Reels Di 22.12.2026 (T011–T030): 5 Rohvideos × 4 Fassungen für tools/testreels/fassungen.py.
# „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt; Kommentar = was die Stimme dazu sagt.
# Die Stimm-Links stehen in einer privaten Datei (nicht im Repo): python3 plan2212.py <stimmen.json> [Name,Name]
#   mit {"Zimtschnecken": "https://…mp3", …}. Ausgabe = JOBS für fassungen.py.
# Jede Fassung beginnt mit einer anderen Szene: A fertiges Gericht · B Hitze · C andere Nahaufnahme, nur Geräusche · D Zubereitung + Text-Hook.
import json, sys, os
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
HIER = os.path.dirname(os.path.abspath(__file__))
def s(a, b, bis=None, halt=None, crop=None, d=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("d", d), ("halt", halt), ("crop", crop)):
        if v is not None: p[k] = v
    return p
G = "ganz"
# Ausschnitte: Finger/Schrift am Rand weg (mit tools/testreels/lupe.py gefunden), NAH = zweite Verwendung einer Szene näher heran
KR = [0.035, 0.07, 0.965, 1.0]   # Käsespätzle S5: Fingerspitzen oben (Röstzwiebeln streuen)
SK = [0.0, 0.05, 0.9, 0.95]      # Schoko S1: rötlicher Fleck am Gabelstiel rechts
SM = [0.04, 0.02, 0.96, 0.94]    # Schoko S4: Schokostück in der Mitte
SR = [0.02, 0.04, 0.98, 1.0]     # Schoko S2: Fingerspitze oben am Schneebesen
BR = [0.0, 0.06, 0.94, 1.0]      # Bratapfel S5: roter Fleck oben rechts
KT = [0.06, 0.12, 0.94, 1.0]     # Kloß S2: Fingerspitze oben
KD = [0.13, 0.13, 1.0, 1.0]      # Kloß S3: Hand links am Griff
KQ = [0.08, 0.16, 0.92, 1.0]     # Kloß S5: Fingerspitzen oben
NAH = [0.10, 0.16, 0.90, 0.96]
# Schnelle Bewegungen (Löffel, Schneebesen, fallende Schokolade) nie dehnen: die Zwischenbilder werden durchsichtig. Nur ruhige Szenen dehnen.
stueck = [s(7.5, 8.04, d=0.54), s(8.3, 9.5, 20, crop=SM)]     # Schokostück fällt (nur der erste Fall), dann nah
kloss_mitte = [s(4.6, 6.2, 12, G, KT), s(6.5, 7.6, 14, G, KD), s(7.6, 8.74, 17, crop=KD), s(11.25, 13.27, crop=KQ, d=2.05), s(13.33, 14.95, d=1.65)]
P = {
 "KaesespaetzlePfaennchen": {
  # 5 Spätzle rein · 7 Käse drüber · 9 und fünf Minuten unter den Grill · 15 Röstzwiebeln und Schnittlauch drauf · 19 Ein Pfännchen …
  "A": {"teile": [s(0.05, 2.45, 5), s(3.0, 4.3, 7, G), s(5.9, 7.1, 9, G), s(7.45, 9.72, 15, G), s(10.25, 12.12, 19, G, KR), s(12.25, 14.95, d=2.7), s(1.35, 2.45, "ende")]},
  "B": {"teile": [s(7.4, 9.72, 5), s(3.0, 4.3, 7, G), s(5.9, 7.1, 9, G), s(8.2, 9.72, 15, crop=NAH), s(10.25, 12.12, 19, G, KR), s(12.25, 14.3, None, G, d=1.8), s(0.4, 2.45, "ende")]},
  "C": {"asmr": True, "teile": [s(10.25, 12.12, crop=KR), s(2.75, 5.2), s(5.8, 7.25), s(7.4, 9.72), s(12.25, 14.6), s(0.3, 2.45)]},
  "D": {"hook": "Wieso macht das|nicht jeder beim Raclette?", "teile": [s(2.75, 5.25, 5), s(5.35, 5.95, 7, crop=NAH), s(5.95, 7.1, 9, G), s(7.45, 9.72, 15, G), s(10.25, 12.12, 19, G, KR), s(12.25, 14.3, None, G, d=1.8), s(0.4, 2.45, "ende")]}},
 "SchokoKuechlein": {
  # 4 das Dessert für Heiligabend · 8 Teig rühren · 10 ab in die Förmchen · 14 ein Stück Schokolade in die Mitte · 20 und backen · 22 Ein Küchlein …
  "A": {"teile": [s(0.3, 2.45, 4, crop=SK), s(12.2, 13.9, 8), s(3.3, 4.95, 10, G, SR), s(5.3, 7.0, 14, G)] + stueck + [s(10.6, 12.1, 22, G), s(13.0, 14.95, d=1.95), s(0.5, 2.45, "ende", crop=SK)]},
  "B": {"teile": [s(9.6, 12.12, 4, G), s(12.2, 13.9, 8), s(3.3, 4.95, 10, G, SR), s(5.3, 7.0, 14, G)] + stueck + [s(10.4, 11.6, 22, G, NAH), s(13.9, 14.95, d=1.05), s(0.05, 2.45, "ende", crop=SK)]},
  "C": {"asmr": True, "teile": [s(2.55, 4.95, crop=SR), s(5.05, 7.45), s(7.5, 8.04), s(8.3, 9.3, crop=SM), s(9.6, 12.12), s(12.2, 14.4), s(0.05, 2.45, crop=SK)]},
  "D": {"hook": "Wenn du für Heiligabend|noch kein Dessert hast", "teile": [s(5.05, 7.45, d=2.92), s(2.55, 4.95, 10, G, SR), s(5.4, 7.0, 14, G, NAH)] + stueck + [s(10.4, 11.9, 22, G), s(12.3, 14.6, None, G, d=1.9), s(0.3, 2.45, "ende", crop=SK)]}},
 "Bratapfel": {
  # 4 Mit Rosinen, Mandeln und Zimt füllen · 10 und dreißig Minuten backen · 14 Dazu warme Vanillesoße · 17 Ein Apfel mit Soße …
  "A": {"teile": [s(0.05, 2.3, 4), s(2.55, 4.95, 10, G), s(8.5, 10.12, 14), s(10.25, 12.4, 17, G, BR), s(12.55, 14.95, d=2.4), s(0.35, 2.45, "ende")]},
  "B": {"teile": [s(8.4, 10.12, 4), s(2.55, 4.95, 10, G), s(5.4, 7.4, 14, G), s(10.25, 12.4, 17, G, BR), s(12.55, 14.95, d=2.4), s(0.05, 2.45, "ende", G)]},
  "C": {"asmr": True, "teile": [s(12.55, 14.9), s(2.55, 4.95), s(5.3, 7.4), s(8.5, 10.1), s(10.25, 12.3, crop=BR), s(0.05, 2.45)]},
  "D": {"hook": "So roch es früher|bei Oma in der Küche", "teile": [s(5.15, 7.4, 4), s(2.55, 4.95, 10, G), s(8.5, 10.12, 14), s(10.25, 12.4, 17, G, BR), s(12.55, 14.95, d=2.4), s(0.05, 2.45, "ende", G)]}},
 "KlossWaffeln": {
  # 7 richtig knusprig werden? · 10 Kloß rein · 12 Deckel zu · 14 acht Minuten warten · 17 Dazu Kräuterquark und Rotkohl · 21 Ein Teller …
  "A": {"teile": [s(0.16, 3.02, 7), s(9.4, 11.12, 10)] + kloss_mitte + [s(1.0, 3.45, "ende", G)]},
  "B": {"teile": [s(9.4, 9.95, d=0.55), s(9.95, 11.12, 6), s(0.55, 3.0, 10, G)] + kloss_mitte + [s(1.1, 3.45, "ende", G)]},
  "C": {"asmr": True, "teile": [s(6.4, 8.72, crop=KD), s(9.4, 11.12), s(11.25, 13.2, crop=KQ), s(13.35, 14.95), s(0.3, 3.45)]},
  "D": {"hook": "Klöße übrig?|Ab ins Waffeleisen!", "teile": [s(3.54, 6.28, 7, crop=KT), s(9.4, 11.12, 10), s(6.32, 7.6, crop=KD, d=1.34), s(7.6, 8.74, 17, crop=KD)] + kloss_mitte[3:] + [s(1.0, 3.45, "ende", G)]}},
 "Zimtschnecken": {
  # 3 nur 140 Kalorien · 6 Teig ausrollen · 8 Butter und Zimt drauf · 12 aufrollen und schneiden · 15 Goldbraun backen · 17 Guss drüber · 19 Eine vom Bäcker hat rund 350
  "A": {"teile": [s(1.3, 3.3, 3, G), s(13.0, 14.95, 6, G), s(3.55, 5.95, 12, G), s(6.5, 8.45, 15, G), s(10.2, 11.95, 17, G), s(12.05, 13.0, 19, G), s(0.05, 3.45, "ende", G)]},
  "B": {"teile": [s(10.0, 11.95, 3, G), s(1.5, 3.45, 6, G), s(3.55, 5.95, 12, G), s(6.5, 8.45, 15, G), s(10.8, 11.95, 17, G, NAH), s(12.1, 14.95, d=2.9), s(0.7, 2.5, "ende", G)]},
  "C": {"asmr": True, "teile": [s(12.1, 14.9), s(3.6, 5.95), s(6.4, 8.45), s(8.6, 9.9), s(10.0, 11.95), s(0.5, 3.45)]},
  "D": {"hook": "Für die Freundin, die sagt,|sie kann nicht backen", "teile": [s(6.05, 8.45, d=2.5), s(8.6, 9.9, 6), s(3.55, 5.95, 12, G), s(6.9, 8.45, 15, G, NAH), s(10.2, 11.95, 17, G), s(12.1, 14.95, d=2.9), s(1.7, 3.45, "ende", G)]}}}
ROH = {"KlossWaffeln": "KlossWaffeln_rein"}   # Schriftzug auf dem Waffeleisen entfernt (schrift_weg.py)
ART = {"KaesespaetzlePfaennchen": {"A": "Käsefäden zuerst", "B": "Grill zuerst", "C": "Röstzwiebeln zuerst", "D": "Spätzle ins Pfännchen zuerst"},
 "SchokoKuechlein": {"A": "flüssiger Kern zuerst", "B": "Ofen zuerst", "C": "Rühren zuerst", "D": "Teig gießen zuerst"},
 "Bratapfel": {"A": "Löffel im Apfel zuerst", "B": "Ofen zuerst", "C": "Soße gießen zuerst", "D": "Äpfel in der Form zuerst"},
 "KlossWaffeln": {"A": "knusprige Waffel zuerst", "B": "Waffeleisen geht auf zuerst", "C": "Deckel zudrücken zuerst", "D": "Klöße zuerst"},
 "Zimtschnecken": {"A": "fertige Schnecke zuerst", "B": "Ofen zuerst", "C": "Guss zuerst", "D": "Schneiden zuerst"}}
TON = {"A": "Stimme + Untertitel", "B": "Stimme + Untertitel", "C": "nur Geräusche, ohne Text", "D": "Text-Hook + Stimme"}
def jobs(stimmen, namen=None):
    T = json.load(open(HIER + "/tr2212_texte.json")); out = []
    for n, f in P.items():
        if namen and n not in namen: continue
        for x, v in f.items(): v["art"] = f"{ART[n][x]} · {TON[x]}"
        out.append({"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": HF + f"testreels2212/roh/{ROH.get(n, n)}.mp4", "voice": stimmen.get(n), "text": T[n]["sprecher"], "ziel": "testreels2212", "fassungen": f})
    return out
if __name__ == "__main__":
    print(json.dumps(jobs(json.load(open(sys.argv[1])), sys.argv[2].split(",") if len(sys.argv) > 2 else None), ensure_ascii=False))
