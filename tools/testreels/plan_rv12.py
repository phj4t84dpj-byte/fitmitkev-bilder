# -*- coding: utf-8 -*-
# Schnittpläne neue Februar-Reels V12 = Mi 17.2.–Sa 20.2. (Facebook + fitmitkevclips). Aufbau wie plan_j28.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0, im dritten + 30,0.
import json, sys, os
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
HIER = os.path.dirname(os.path.abspath(__file__))
def s(a, b, bis=None, halt="ganz", crop=None, d=None, zeit=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("d", d), ("zeit", zeit), ("halt", halt), ("crop", crop)):
        if v is not None: p[k] = v
    return p
ENDE = "ende"
NAH = [0.10, 0.16, 0.90, 0.96]      # zweite Verwendung einer Szene, näher heran
OBEN = [0.09, 0.18, 0.91, 1.0]      # oberen Rand wegschneiden
# Sekunde, in der die vorletzte Szene endet (aus zeiten_v12.py)
LU = [0.10, 0.10, 1.0, 1.0]        # linken und oberen Rand wegschneiden
O25 = [0.13, 0.26, 0.87, 1.0]      # oberes Viertel wegschneiden
RE = [0.0, 0.06, 0.88, 0.94]        # rechten Rand wegschneiden (Finger)
O35 = [0.17, 0.34, 0.83, 1.0]      # oberes Drittel wegschneiden
Z = {'KartoffelEiAuflauf': 11.4, 'SchokoHoernchen': 10.2, 'DoenerReisPfanne': 10.7, 'TacoPizza': 10.3, 'ZimtKnoten': 10.4, 'KaesespaetzleHack': 10.8, 'BratwurstAuflauf': 10.6, 'TiramisuBlech': 11.0, 'BiftekiAuflauf': 11.0, 'GriessAuflaufHimbeer': 10.2, 'KirschTaschen': 10.2, 'PfannkuchenTorteHack': 10.7}
# Wort-Nummern siehe Sprechertexte in rt_v12_texte.json
P = {
 "KartoffelEiAuflauf": {"D": [s(15.05, 17.3, 5), s(2.8, 4.72, 9), s(5.25, 6.92, 11), s(7.77, 9.49, 15), s(0.05, 1.5, 16), s(10.39, 11.67, 18), s(12.92, 14.22, 20), s(17.4, 19.9, zeit=Z["KartoffelEiAuflauf"]), s(20.77, 24.03, ENDE)]},
 "SchokoHoernchen": {"D": [s(20.05, 22.3, 3), s(3.07, 4.68, 6), s(5.5, 7.5, 10), s(7.8, 10.0, 13), s(0.74, 1.58, 14), s(12.8, 14.9, zeit=Z["SchokoHoernchen"]), s(22.4, 24.9, ENDE)]},
 "DoenerReisPfanne": {"D": [s(0.05, 2.2, 6), s(2.94, 4.54, 9), s(5.55, 6.94, 11), s(8.31, 9.23, 12), s(10.5, 12.5, 16), s(0.3, 1.9, 18, crop=NAH), s(15.8, 18.2, zeit=Z["DoenerReisPfanne"]), s(21.4, 24.71, ENDE)]},
 "TacoPizza": {"D": [s(0.05, 2.0, 4), s(2.91, 4.44, 7), s(5.64, 7.06, 10), s(8.13, 8.91, 12), s(10.37, 11.8, 14), s(13.1, 13.96, 15), s(0.1, 2.0, 19, crop=NAH), s(15.31, 17.52, zeit=Z["TacoPizza"]), s(20.93, 24.19, ENDE)]},
 "ZimtKnoten": {"D": [s(0.05, 2.3, 3), s(3.0, 4.8, 6), s(5.22, 7.08, 10), s(7.88, 9.29, 12), s(10.05, 12.5, 16), s(0.3, 2.2, 19, crop=NAH), s(12.8, 14.9, zeit=Z["ZimtKnoten"]), s(21.1, 24.35, ENDE)]},
 "KaesespaetzleHack": {"D": [s(15.05, 17.3, 3), s(2.9, 4.7, 7), s(5.75, 7.14, 9), s(0.6, 2.1, 11), s(8.24, 9.94, 13), s(10.92, 11.81, 14), s(12.9, 14.9, 17), s(17.4, 19.9, zeit=Z["KaesespaetzleHack"]), s(21.07, 24.39, ENDE)]},
 "BratwurstAuflauf": {"D": [s(15.3, 17.5, 5), s(5.21, 7.11, 9), s(2.95, 4.6, 13, crop=O35), s(0.33, 1.78, 15), s(8.06, 9.42, 17), s(10.38, 11.69, 19), s(13.3, 14.9, zeit=Z["BratwurstAuflauf"]), s(21.12, 24.31, ENDE)]},
 "TiramisuBlech": {"D": [s(15.05, 17.3, 4), s(2.96, 4.51, 7), s(5.13, 6.05, 8), s(0.05, 1.0, 10), s(7.8, 9.9, 13), s(10.31, 11.62, 15), s(12.63, 14.74, 18), s(17.57, 19.69, zeit=Z["TiramisuBlech"]), s(21.41, 24.7, ENDE)]},
 "BiftekiAuflauf": {"D": [s(0.05, 2.3, 4), s(3.1, 4.46, 7), s(5.5, 7.3, 11), s(7.7, 9.9, 15), s(10.77, 11.52, 16), s(13.1, 14.9, 19), s(15.29, 17.56, zeit=Z["BiftekiAuflauf"]), s(21.4, 24.71, ENDE)]},
 "GriessAuflaufHimbeer": {"D": [s(15.05, 17.3, 3), s(3.05, 4.5, 7), s(5.61, 6.89, 9), s(8.14, 9.74, 13), s(0.6, 2.1, 15), s(10.91, 11.74, 16), s(12.6, 14.9, zeit=Z["GriessAuflaufHimbeer"]), s(21.26, 24.52, ENDE)]},
 "KirschTaschen": {"D": [s(20.05, 22.3, 4), s(3.1, 4.6, 7), s(5.55, 6.8, 11), s(7.55, 9.4, 14), s(0.58, 1.41, 15), s(9.94, 11.83, 18), s(12.55, 14.9, zeit=Z["KirschTaschen"]), s(22.4, 24.9, ENDE)]},
 "PfannkuchenTorteHack": {"D": [s(15.05, 17.3, 3), s(2.82, 4.4, 7), s(8.13, 9.36, 8), s(5.4, 7.01, 11), s(0.05, 2.2, 14), s(10.36, 11.72, 16), s(12.83, 14.38, 18), s(17.68, 19.47, zeit=Z["PfannkuchenTorteHack"]), s(21.1, 24.35, ENDE)]},
}
ERST = {"KartoffelEiAuflauf": {"D": "Kartoffel-Ei-Auflauf wird angehoben"}, "SchokoHoernchen": {"D": "Aufgeschnittenes Hörnchen mit flüssiger Schokolade"}, "DoenerReisPfanne": {"D": "Joghurt läuft über die Döner-Pfanne"}, "TacoPizza": {"D": "Joghurt läuft über Salat und Pizza"}, "ZimtKnoten": {"D": "Weißer Guss läuft über die Zimtknoten"}, "KaesespaetzleHack": {"D": "Käsespätzle mit langen Käsefäden"}, "BratwurstAuflauf": {"D": "Bratwurst-Auflauf wird angehoben"}, "TiramisuBlech": {"D": "Ein Stück Tiramisu-Kuchen wird angehoben"}, "BiftekiAuflauf": {"D": "Tomatensoße läuft über die Bifteki"}, "GriessAuflaufHimbeer": {"D": "Grießauflauf mit Himbeeren wird angehoben"}, "KirschTaschen": {"D": "Aufgeschnittene Kirschtasche"}, "PfannkuchenTorteHack": {"D": "Ein Stück Pfannkuchen-Torte wird angehoben"}}
ORD = lambda n: "rfeb/roh/"
ROH2 = {n: f"{ORD(n)}{n}_N1.mp4" for n in P}
ROH3 = {}
def jobs(namen=None):
    T = json.load(open(HIER + "/rt_v12_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": [HF + f"{ORD(n)}{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []), "voice": None, "text": T[n]["sprecher"], "ziel": "rjan/v12",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/rt_v12_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
