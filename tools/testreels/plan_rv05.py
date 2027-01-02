# -*- coding: utf-8 -*-
# Schnittpläne neue Januar-Reels V05 = Mi 20.1.–So 24.1. (Facebook + fitmitkevclips). Aufbau wie plan_j28.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0, im dritten + 30,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_v05.py)
LU = [0.10, 0.10, 1.0, 1.0]        # linken und oberen Rand wegschneiden
O25 = [0.13, 0.26, 0.87, 1.0]      # oberes Viertel wegschneiden
RE = [0.0, 0.06, 0.88, 0.94]        # rechten Rand wegschneiden (Finger)
O35 = [0.17, 0.34, 0.83, 1.0]      # oberes Drittel wegschneiden
Z = {'HaehnchenBrokkoliKartoffel': 11.1, 'BrownieKaesekuchen': 10.5, 'SchinkenKaeseNudeln': 12.2, 'Laugenbrezeln': 11.1, 'SchokokussTorte': 11.1, 'GebrNudelnHack': 11.2, 'PfannkuchenHack': 10.6, 'FladenbrotZwei': 10.8, 'KaeseSchinkenWaffeln': 11.1, 'GyrosBowl': 10.9}
# Wort-Nummern siehe Sprechertexte in rt_v05_texte.json
P = {
 "HaehnchenBrokkoliKartoffel": {"D": [s(15.05, 17.3, 5), s(3.5, 4.25, 7), s(5.5, 7.2, 11), s(7.8, 9.5, 14), s(0.5, 2.1, 15), s(10.9, 12.15, 17), s(13.0, 14.7, 20), s(17.5, 19.7, zeit=Z["HaehnchenBrokkoliKartoffel"]), s(22.55, 24.8, ENDE)]},
 "BrownieKaesekuchen": {"D": [s(15.05, 17.05, 5), s(3.2, 4.35, 7), s(5.6, 7.2, 11), s(8.2, 9.65, 14), s(0.3, 1.7, 16), s(10.6, 12.5, 18), s(13.2, 14.7, 20), s(17.3, 19.5, zeit=Z["BrownieKaesekuchen"]), s(22.3, 24.8, ENDE)]},
 "SchinkenKaeseNudeln": {"D": [s(15.05, 16.9, 3), s(20.1, 21.3, 5), s(2.6, 4.6, 9), s(5.3, 6.8, 11), s(7.7, 9.25, 13), s(10.2, 12.2, 15), s(0.05, 1.5, 18), s(12.6, 14.3, 20), s(17.3, 19.5, zeit=Z["SchinkenKaeseNudeln"]), s(21.4, 24.6, ENDE)]},
 "Laugenbrezeln": {"D": [s(0.05, 2.5, 4), s(2.9, 5.0, 10), s(5.5, 7.1, 14), s(8.0, 9.55, 15), s(10.5, 11.9, 17), s(1.0, 2.45, 19, crop=NAH), s(12.9, 14.6, zeit=Z["Laugenbrezeln"]), s(21.9, 24.8, ENDE)]},
 "SchokokussTorte": {"D": [s(0.05, 2.3, 4), s(3.1, 4.95, 8), s(5.6, 7.5, 10), s(8.3, 9.7, 13), s(10.6, 12.2, 17), s(0.2, 2.0, 20, crop=NAH), s(12.85, 14.65, zeit=Z["SchokokussTorte"]), s(16.1, 19.8, ENDE)]},
 "GebrNudelnHack": {"D": [s(0.3, 2.3, 5), s(3.05, 4.9, 8), s(5.6, 7.2, 12), s(8.05, 9.5, 14), s(0.4, 1.9, 16, crop=NAH), s(11.05, 12.5, 19), s(12.6, 14.7, zeit=Z["GebrNudelnHack"]), s(20.7, 24.6, ENDE)]},
 "PfannkuchenHack": {"D": [s(0.05, 2.3, 4), s(2.8, 4.5, 8), s(5.4, 7.2, 11), s(8.05, 9.05, 12, crop=O35), s(0.4, 1.3, 14, crop=NAH), s(10.6, 12.1, 16), s(13.3, 14.7, 18), s(17.1, 19.7, zeit=Z["PfannkuchenHack"]), s(20.7, 24.6, ENDE)]},
 "FladenbrotZwei": {"D": [s(0.05, 2.2, 4), s(3.2, 4.1, 6), s(5.6, 7.2, 9), s(7.8, 10.2, 12), s(10.7, 12.25, 16), s(12.8, 14.85, 20), s(15.05, 17.3, zeit=Z["FladenbrotZwei"]), s(17.3, 20.8, ENDE, crop=NAH)]},
 "KaeseSchinkenWaffeln": {"D": [s(15.05, 16.85, 3), s(2.8, 4.4, 7), s(5.5, 6.35, 9), s(7.7, 9.35, 11), s(0.1, 2.0, 14), s(10.3, 12.3, 16), s(12.8, 14.7, 20), s(17.3, 19.5, zeit=Z["KaeseSchinkenWaffeln"]), s(20.5, 24.6, ENDE)]},
 "GyrosBowl": {"D": [s(0.05, 2.05, 4), s(2.8, 4.3, 6), s(5.7, 7.2, 10, crop=O25), s(8.05, 9.8, 14, crop=O25), s(10.8, 12.3, 16), s(0.3, 1.6, 18, crop=NAH), s(13.05, 14.85, 20), s(15.05, 17.2, zeit=Z["GyrosBowl"]), s(17.2, 20.8, ENDE, crop=NAH)]},
}
ERST = {"HaehnchenBrokkoliKartoffel": {"D": "Ein Stück Auflauf mit Käsefäden auf dem Heber"}, "BrownieKaesekuchen": {"D": "Ein Stück mit Brownieboden wird angehoben"}, "SchinkenKaeseNudeln": {"D": "Ein Löffel cremige Nudeln mit Käsefäden"}, "Laugenbrezeln": {"D": "Brezeln werden im Ofen dunkelbraun"}, "SchokokussTorte": {"D": "Schokolade fließt über die Torte"}, "GebrNudelnHack": {"D": "Sojasoße läuft über die Nudeln in der Pfanne"}, "PfannkuchenHack": {"D": "Tomatensoße fließt über die Pfannkuchen"}, "FladenbrotZwei": {"D": "Das Fladenbrot wirft in der Pfanne Blasen"}, "KaeseSchinkenWaffeln": {"D": "Eine knusprige Waffel wird angehoben"}, "GyrosBowl": {"D": "Tzatziki kommt auf das Fleisch"}}
ROH2 = {n: f"rjan/roh/{n}_N1.mp4" for n in P}
ROH2["SchokokussTorte"] = "rjan/roh/SchokokussTorte_N2.mp4"
ROH2["FladenbrotZwei"] = "rjan/roh/FladenbrotZwei_N2.mp4"; ROH2["GyrosBowl"] = "rjan/roh/GyrosBowl_N2.mp4"
ROH3 = {}
def jobs(namen=None):
    T = json.load(open(HIER + "/rt_v05_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": [HF + f"rjan/roh/{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []), "voice": None, "text": T[n]["sprecher"], "ziel": "rjan/v05",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/rt_v05_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
