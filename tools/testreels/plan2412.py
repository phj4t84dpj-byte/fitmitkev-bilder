# -*- coding: utf-8 -*-
# Schnittplan der Probe-Reels Do 24.12.2026 (T051–T070): 5 Gerichte × 4 Fassungen für tools/testreels/fassungen.py, dazu das Reel 14:00 (Spekulatius-Käsekuchen, eine Fassung).
# Neu: je Gericht ZWEI Rohvideos (12 Szenen). Zeiten im zweiten Video stehen als z(…) = 15 s später. So haben die vier Fassungen andere erste Szenen UND überwiegend anderes Material.
# Was getestet wird, wie am 22.12. (damit sich die Zahlen zusammenrechnen lassen):
#   A fertiges Gericht zuerst, Stimme · B Hitze zuerst (Ofen, Pfanne; beim Kalten Hund die Schokolade), Stimme · C Nahaufnahme zuerst, nur Geräusche, ohne Text · D Zubereitung zuerst, Text oben + Stimme
# „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt. Stimm-Links stehen in einer privaten Datei (nicht im Repo).
#   python3 plan2412.py > plan_2412.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
import json, sys, os
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
HIER = os.path.dirname(os.path.abspath(__file__))
def s(a, b, bis=None, halt=None, crop=None, d=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("d", d), ("halt", halt), ("crop", crop)):
        if v is not None: p[k] = v
    return p
def z(a, b, *x, **k): return s(15 + a, 15 + b, *x, **k)      # Szene aus dem zweiten Rohvideo
G, E, ENDE = "ganz", "ende", "ende"
NAH = [0.10, 0.16, 0.90, 0.96]   # zweite Verwendung einer Szene, näher heran
LF = [0.03, 0.06, 0.97, 1.0]     # Quarkbällchen, Teig am Löffel: Fingerspitzen am oberen Rand (bis 5 % der Höhe)
CF = [0.05, 0.10, 0.95, 1.0]     # Cordon bleu, Hähnchen und Schinken fallen: Fingerspitzen oben (bis 6,25 s, danach nur zur Sicherheit)
# Sprecher (Wort-Nummern):
#   Quark      0 Quarkbällchen wie von der Kirmes, 5 nur aus dem Ofen. 9 Quark, Ei und Mehl verrühren, 14 Bällchen formen, 16 backen 17 und in Zimt wälzen. 21 Ein Bällchen hat 24 nur 65 Kalorien.
#   Kalter H.  0 Kalter Hund mit Kokos, 4 ganz ohne Backen. 7 Kekse, 8 Schokocreme und 10 Kokoscreme 11 abwechselnd in die Form schichten, 16 kalt stellen, fertig. 19 Eine Scheibe hat 22 nur 150 Kalorien.
#   Butter     0 Butter Chicken wie vom Inder, 5 nur leichter. 7 Hähnchen anbraten, 9 Tomatensoße 10 köcheln, 11 Skyr und Kochcreme 14 rein. 15 Eine Portion mit Reis hat nur 21 445 Kalorien 23 und 48 Gramm Eiweiß.
#   Donauw.    0 Donauwelle nur für dich. 4 Heller und dunkler Teig, 8 Kirschen drauf 10 und backen. 12 Vanillecreme darüber, 14 dann flüssige Schokolade. 17 Die ganze Form hat 21 nur 450 Kalorien.
#   Cordon     0 Cordon bleu als Auflauf, 4 ohne Fritteuse. 6 Kartoffeln in die Form, 10 Hähnchen und 12 Schinken drauf, 14 cremige Soße 16 und viel Käse. 19 Eine Portion hat 22 nur 435 24 Kalorien.
#   Spekulat.  0 Spekulatius-Käsekuchen nur für dich. 4 Spekulatius zerbröseln, 6 Skyr, Ei und 9 Puddingpulver verrühren 11 und backen. 13 Brösel drüber, fertig. 16 Der ganze Kuchen hat nur 450 Kalorien.
P = {
 "Quarkbaellchen": {
  "A": [z(0.05, 2.45, 5), s(0.9, 2.65, 9, E), s(2.85, 5.2, 14, G), s(5.4, 7.4, 16, G), z(10.1, 12.3, 18), s(7.8, 10.2, 21, G), s(10.4, 12.5, 24), s(12.72, 14.95, ENDE, G)],
  "B": [s(0.05, 2.65, 5, G), z(10.1, 12.3, 9), s(2.85, 5.2, 14, G), z(7.6, 9.3, 16, G), s(1.6, 2.65, 18, E, NAH), s(7.8, 10.2, 21, G), z(2.6, 4.9, 24, G), z(12.5, 14.95, ENDE, G)],
  "C": [s(7.75, 10.15, d=2.4), z(5.6, 7.4, d=1.8), s(5.5, 7.1, d=1.6), s(0.25, 2.65, None, G, d=2.0), z(2.6, 4.4, d=1.7), s(12.75, 14.95, d=2.3)],
  "D": [z(5.05, 7.4, 5, G, LF), s(0.9, 2.65, 9, E), s(2.85, 5.2, 14, G), z(7.6, 9.3, 16, G), z(10.1, 12.3, 18), s(7.8, 10.2, 21, G), s(10.4, 12.5, 24), z(0.05, 2.45, ENDE, G)]},
 "KalterHundKokos": {
  "A": [s(0.05, 2.75, 7), s(7.4, 8.6, 8, G), s(5.3, 7.1, 10, G), s(9.85, 11.5, 11, G), z(5.1, 7.4, 16, G), s(11.9, 14.9, 19, G), z(0.1, 2.3, 22), z(12.5, 14.95, ENDE, G)],
  "B": [z(3.1, 4.9, 4, G), z(0.1, 2.3, 7, G), s(7.4, 8.6, 8, G), s(2.95, 5.1, 10, G), z(7.6, 10.2, 11, G), s(9.85, 11.5, 16, G), s(11.9, 14.9, 19, G), z(10.6, 12.3, 22), s(0.3, 2.75, ENDE, G)],
  "C": [z(12.5, 14.95, None, G, d=2.3), s(2.95, 5.1, None, G, d=1.9), s(5.3, 7.2, d=1.8), s(7.4, 9.5, None, G, d=1.7), s(9.85, 11.5, d=1.6), s(12.4, 14.4, d=1.8), z(0.2, 2.3, d=1.9)],
  "D": [z(5.1, 7.42, 7, G), s(7.4, 8.6, 8, G), s(2.95, 5.1, 10, G), z(7.6, 10.2, 11, G), s(9.85, 11.5, 16, G), s(11.9, 14.9, 19, G), z(10.6, 12.3, 22), z(12.5, 14.95, ENDE, G)]},
 "ButterChicken": {
  "A": [s(0.05, 2.4, 5, G), z(2.6, 4.9, 7), z(0.1, 2.4, 9), s(7.65, 9.4, 11, G), s(9.55, 10.85, 14, G), s(11.0, 12.1, 15), s(12.5, 14.9, 21, G), z(10.1, 12.4, 23), z(12.6, 14.95, ENDE, G)],
  "B": [z(0.05, 2.4, 5, G), z(2.6, 4.9, 7), s(5.1, 7.4, 9, G), s(7.65, 9.4, 10, G), z(3.6, 4.9, 11), s(9.55, 10.85, 14, G), s(11.0, 12.1, 15), s(12.5, 14.9, 21, G), z(10.1, 12.4, 23), z(12.6, 14.95, ENDE, G)],
  "C": [z(2.6, 4.9, d=2.2), z(0.1, 2.3, d=2.0), z(7.6, 9.9, None, G, d=1.8), s(7.65, 9.4, d=1.7), s(9.55, 10.85, d=1.3), s(12.5, 14.9, d=2.2), z(12.6, 14.9, d=2.1)],
  "D": [s(2.6, 4.9, 5, G), s(0.3, 2.4, 7), s(5.1, 7.4, 9, G), s(7.65, 9.4, 11, G), s(9.55, 10.85, 14, G), s(11.0, 12.1, 15), z(10.1, 12.4, 21, G), s(12.5, 14.9, 23, G), z(12.6, 14.95, ENDE, G)]},
 "DonauwelleFuerDich": {
  "A": [s(12.5, 14.95, 4, G), s(3.7, 6.0, 8, G), s(6.35, 8.05, 10, G), s(2.0, 3.45, 12, E), s(8.2, 10.35, 14, G), s(10.5, 12.3, 17, G), z(10.6, 12.3, 21), z(3.05, 5.45, ENDE, G)],
  "B": [s(0.05, 3.45, 4, G), z(8.1, 10.3, 8, G), s(6.35, 8.05, 10, G), s(2.3, 3.45, 12, E, NAH), z(5.6, 7.95, 14, G), s(10.5, 12.3, 17, G), z(0.1, 2.9, 21), s(12.5, 14.95, ENDE, G)],
  "C": [z(12.5, 14.95, None, G, d=2.3), s(3.7, 5.6, d=1.7), s(6.35, 8.05, None, G, d=1.5), s(0.05, 3.45, None, G, d=2.2), s(8.3, 10.3, d=1.8), s(10.5, 12.3, d=1.7), z(3.1, 5.3, d=2.0)],
  "D": [z(0.05, 2.9, 4, G), z(8.1, 10.3, 8, G), s(6.35, 8.05, 10, G), s(2.0, 3.45, 12, E), s(8.2, 10.35, 14, G), s(10.5, 12.3, 17, G), z(10.6, 12.3, 21), z(12.5, 14.95, ENDE, G)]},
 "CordonBleuAuflauf": {
  "A": [z(0.05, 2.45, 4, G), z(10.4, 12.4, 6), s(2.55, 4.9, 10, G), s(6.35, 7.45, 14, G, CF), s(7.65, 9.7, 16, G), s(9.85, 11.7, 19, G), s(1.3, 2.45, 22, E), s(12.2, 14.95, ENDE, G)],
  "B": [s(0.05, 2.45, 4, G), z(12.55, 14.0, 6), s(2.55, 4.9, 10, G), z(2.6, 5.2, 12), s(6.35, 7.45, 14, G, CF), s(7.65, 9.7, 16, G), s(9.85, 11.7, 19, G), z(10.4, 12.4, 22), s(12.2, 14.95, ENDE, G)],
  "C": [z(12.55, 14.9, d=2.2), z(2.6, 4.8, d=2.1), s(7.65, 9.6, d=1.8), s(9.9, 11.6, d=1.6), s(0.1, 2.45, d=2.1), z(0.1, 2.45, d=2.2)],
  "D": [s(7.65, 9.7, 4, G), s(0.6, 2.45, 6, E), s(2.55, 4.9, 10, G), z(2.6, 5.2, 12), s(6.35, 7.45, 14, G, CF), z(5.4, 7.4, 16, G), s(9.85, 11.7, 19, G), z(12.55, 14.9, 22), z(10.4, 12.4, 24), z(0.1, 2.45, ENDE, G)]},
 "SpekKaeseReel": {
  "A": [s(0.05, 2.95, 4), s(3.05, 5.45, 6, G), s(5.6, 7.4, 9, G), s(7.55, 9.3, 11, G), s(1.9, 2.95, 13, E, NAH), s(9.55, 10.95, 16, G), s(11.9, 14.95, ENDE, G)]}}
# Fassung E (Kev Di 22.12., 20:36: „Untertitel und stimme + direkt aus dem Ofen bzw diese zeitraffer funktioniert wahrscheinlich am besten“) ersetzt C (nur Geräusche):
#   Ofen oder Zeitraffer zuerst, Stimme + Untertitel, dazu oben eine kurze Frage mit Antwort (wie „Klöße übrig? Ab ins Waffeleisen!“). Ton kommt aus der fertigen Fassung A.
#   python3 plan2412.py E > plan_2412e.json
E_TEILE = {
 "Quarkbaellchen": [s(0.05, 2.65, 5, G, NAH), z(0.9, 2.45, 9), s(2.85, 5.2, 14, G), s(5.4, 7.4, 16, G), z(10.1, 12.3, 18), s(7.8, 10.2, 21, G), z(2.6, 4.9, 24, G), s(12.72, 14.95, ENDE, G)],
 "KalterHundKokos": [s(7.35, 9.7, 4, G), z(0.1, 2.3, 7, G), s(5.3, 7.1, 8, G), s(2.95, 5.1, 10, G), z(7.6, 10.2, 11, G), z(5.1, 7.4, 16, G), s(11.9, 14.9, 19, G), z(10.6, 12.3, 22), s(0.3, 2.75, ENDE, G)],
 "ButterChicken": [z(2.6, 4.9, 5, G), s(0.3, 2.4, 7), z(0.1, 2.4, 9), s(7.65, 9.4, 11, G), s(9.55, 10.85, 14, G), s(11.0, 12.1, 15), z(10.1, 12.4, 21, G), s(12.5, 14.9, 23, G), z(12.6, 14.95, ENDE, G)],
 "DonauwelleFuerDich": [s(0.05, 3.45, 4, G, NAH), s(3.7, 6.0, 8, G), s(6.35, 8.05, 10, G), s(2.0, 3.45, 12, E), s(8.2, 10.35, 14, G), s(10.5, 12.3, 17, G), z(10.6, 12.3, 21), z(12.5, 14.95, ENDE, G)],
 "CordonBleuAuflauf": [s(0.05, 2.45, 4, G, NAH), z(10.4, 12.4, 6), s(2.55, 4.9, 10, G), s(6.35, 7.45, 14, G, CF), s(7.65, 9.7, 16, G), s(9.85, 11.7, 19, G), z(12.55, 14.9, 22), z(0.1, 2.45, 24, G), s(12.2, 14.95, ENDE, G)]}
E_HOOK = {"Quarkbaellchen": "Lust auf Kirmes?|Ab in den Ofen!", "KalterHundKokos": "Keine Lust zu backen?|Einfach schichten!", "ButterChicken": "Lieferdienst hat zu?|Dann koch das hier!",
          "DonauwelleFuerDich": "Ganzes Blech zu viel?|Back nur eine Form!", "CordonBleuAuflauf": "Keine Lust zu panieren?|Ab in die Form!"}
E_ERST = {"Quarkbaellchen": "Ofen-Zeitraffer", "KalterHundKokos": "Kekse-Zeitraffer", "ButterChicken": "Soße blubbert", "DonauwelleFuerDich": "Ofen-Zeitraffer", "CordonBleuAuflauf": "Ofen-Zeitraffer"}
HOOK = {"Quarkbaellchen": ("Kirmes für zu Hause:|nur 65 Kalorien", "65"), "KalterHundKokos": ("Kindergeburtstag 1985,|nur mit Kokos", "Kokos"), "ButterChicken": ("Statt 720 Kalorien|nur 445", "445"),
        "DonauwelleFuerDich": ("Omas Donauwelle,|aber alles für mich", None), "CordonBleuAuflauf": ("Cordon bleu ohne|Fettspritzer am Herd", None)}
ERST = {"Quarkbaellchen": ("Bällchen aufbrechen", "Ofen zuerst", "in Zimt wälzen", "Teig am Löffel"), "KalterHundKokos": ("Anschnitt", "Schokolade gießen", "Gabelbissen", "Schichten wachsen"),
        "ButterChicken": ("volle Pfanne", "Anbraten zuerst", "Soße blubbert", "Gewürze fallen"), "DonauwelleFuerDich": ("Löffelbissen", "Ofen zuerst", "Schokolade knackt", "Wellen ziehen"),
        "CordonBleuAuflauf": ("Käsefäden auf der Gabel", "Ofen zuerst", "Kruste aufbrechen", "Soße gießen"), "SpekKaeseReel": ("Ofen zuerst", "", "", "")}
TON = {"A": "Stimme", "B": "Stimme", "C": "nur Geräusche, ohne Text", "D": "Text oben + Stimme"}
def fassungen(n):
    f = {}
    for i, x in enumerate("ABCD"):
        if x not in P[n]: continue
        v = {"teile": P[n][x]}
        if x == "C": v["asmr"] = True
        if x == "D": v["hook"], g = HOOK[n]; v.update({"hook_gelb": g} if g else {})
        v["art"] = f"{ERST[n][i]} · {TON[x]}"; f[x] = v
    return f
def jobs(namen=None):
    T = json.load(open(HIER + "/tr2412_texte.json", encoding="utf-8")); out = []
    for n in P:
        if namen and n not in namen: continue
        roh = [HF + f"testreels2412/roh/{n}_{i}.mp4" for i in (1, 2)] if n != "SpekKaeseReel" else HF + "testreels2412/roh/SpekKaeseReel.mp4"
        out.append({"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": roh, "voice": None, "text": T[n]["sprecher"], "ziel": "testreels2412", "fassungen": fassungen(n)})
    return out
def jobs_e():
    T = json.load(open(HIER + "/tr2412_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": [HF + f"testreels2412/roh/{n}_{i}.mp4" for i in (1, 2)], "ton_aus": HF + f"testreels2412/{n}_A.mp4", "text": T[n]["sprecher"],
             "ziel": "testreels2412", "bogen_name": n + "_E", "fassungen": {"E": {"teile": t, "hook": E_HOOK[n], "art": f"{E_ERST[n]} zuerst · Frage oben + Stimme"}}} for n, t in E_TEILE.items()]
if __name__ == "__main__" and sys.argv[1:] == ["E"]: print(json.dumps(jobs_e(), ensure_ascii=False))
elif __name__ == "__main__": print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
