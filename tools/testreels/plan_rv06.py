# -*- coding: utf-8 -*-
# Schnittpläne neue Januar-Reels V06 = Mo 25.1.–Do 28.1. (Facebook + fitmitkevclips). Aufbau wie plan_j28.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0, im dritten + 30,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_v06.py)
LU = [0.10, 0.10, 1.0, 1.0]        # linken und oberen Rand wegschneiden
O25 = [0.13, 0.26, 0.87, 1.0]      # oberes Viertel wegschneiden
RE = [0.0, 0.06, 0.88, 0.94]        # rechten Rand wegschneiden (Finger)
O35 = [0.17, 0.34, 0.83, 1.0]      # oberes Drittel wegschneiden
Z = {'Eiweissbrot': 10.2, 'TiramisuBowl': 10.6, 'PizzaMuffins': 11.3, 'SchokoOhneMehl': 11.1, 'BerlinerBowl': 11.2, 'KokosWoelkchen': 11.3, 'Cremeschnitten': 10.6, 'SalamiPizza': 11.8, 'JapanKaesekuchen': 11.3, 'GedeckterApfel': 10.6, 'Schichtsalat': 10.6}
# Wort-Nummern siehe Sprechertexte in rt_v06_texte.json
P = {
 "Eiweissbrot": {"D": [s(15.05, 17.1, 4), s(2.9, 4.7, 8), s(5.2, 6.8, 10), s(8.05, 9.5, 14), s(0.2, 1.5, 16), s(10.8, 12.1, 18), s(17.1, 19.2, zeit=Z["Eiweissbrot"]), s(17.9, 19.8, ENDE, crop=NAH)]},
 "TiramisuBowl": {"D": [s(0.05, 2.3, 4), s(2.6, 4.1, 8), s(7.7, 9.7, 12), s(0.2, 2.2, 16, crop=NAH), s(10.6, 12.1, 18), s(12.6, 14.7, zeit=Z["TiramisuBowl"]), s(20.6, 23.5, ENDE)]},
 "PizzaMuffins": {"D": [s(0.05, 2.3, 4), s(2.9, 4.5, 8), s(5.7, 7.2, 12, crop=O25), s(7.9, 9.5, 14), s(10.3, 11.3, 16), s(1.1, 2.2, 18, crop=NAH), s(12.9, 14.85, 20), s(15.05, 17.1, zeit=Z["PizzaMuffins"]), s(17.1, 20.4, ENDE, crop=NAH)]},
 "SchokoOhneMehl": {"D": [s(15.05, 17.3, 4), s(2.8, 4.4, 8), s(5.35, 6.95, 10), s(7.9, 9.5, 12), s(10.6, 11.9, 16), s(13.6, 14.7, 18), s(0.05, 1.55, 20), s(17.4, 19.7, zeit=Z["SchokoOhneMehl"]), s(22.3, 24.8, ENDE)]},
 "BerlinerBowl": {"D": [s(15.05, 17.2, 5), s(2.9, 4.6, 9), s(5.6, 6.9, 11), s(0.1, 1.9, 13), s(7.9, 9.4, 15), s(11.2, 12.2, 17), s(12.8, 14.7, 20), s(17.3, 19.8, zeit=Z["BerlinerBowl"]), s(20.6, 23.5, ENDE)]},
 "KokosWoelkchen": {"D": [s(0.05, 2.35, 5), s(2.7, 4.7, 8), s(5.5, 6.9, 10), s(8.0, 9.6, 12), s(10.6, 12.5, 17), s(0.6, 2.3, 20, crop=NAH), s(12.85, 14.75, zeit=Z["KokosWoelkchen"]), s(20.6, 23.0, ENDE)]},
 "Cremeschnitten": {"D": [s(15.05, 17.2, 4), s(2.9, 4.5, 6), s(5.4, 6.8, 8), s(8.0, 9.4, 10), s(0.3, 2.2, 14), s(10.3, 12.3, 19), s(12.6, 14.7, zeit=Z["Cremeschnitten"]), s(17.0, 19.7, ENDE)]},
 "SalamiPizza": {"D": [s(15.05, 17.4, 4), s(2.8, 4.8, 9), s(5.3, 7.0, 10), s(0.3, 1.1, 12), s(7.9, 9.3, 14), s(10.05, 11.05, 16), s(12.6, 14.5, 18), s(17.5, 19.8, zeit=Z["SalamiPizza"]), s(36.5, 39.5, ENDE)]},
 "JapanKaesekuchen": {"D": [s(0.05, 2.3, zeit=2.1), s(15.05, 16.6, 5), s(2.8, 4.7, 9), s(5.5, 7.1, 11), s(8.55, 9.8, 13), s(10.6, 11.7, 16), s(0.5, 2.2, 20, crop=NAH), s(12.85, 14.75, zeit=Z["JapanKaesekuchen"]), s(16.8, 19.6, ENDE)]},
 "GedeckterApfel": {"D": [s(0.05, 2.3, 5), s(3.0, 4.6, 9), s(5.4, 7.2, 13), s(8.3, 9.5, 14), s(10.5, 12.05, 18), s(0.3, 1.8, 20, crop=NAH), s(12.6, 14.6, zeit=Z["GedeckterApfel"]), s(16.9, 19.8, ENDE)]},
 "Schichtsalat": {"D": [s(0.05, 2.3, 4), s(2.8, 4.6, 8), s(5.5, 6.7, 9), s(8.0, 8.9, 11), s(11.05, 12.3, 13), s(0.3, 1.25, 15, crop=NAH), s(13.6, 14.8, 17), s(20.4, 21.4, 19), s(15.3, 17.4, zeit=Z["Schichtsalat"]), s(21.6, 24.7, ENDE)]},
}
ERST = {"Eiweissbrot": {"D": "Eine Scheibe Brot wird angehoben"}, "TiramisuBowl": {"D": "Helle Creme fließt auf die Löffelbiskuits"}, "PizzaMuffins": {"D": "Pizza-Muffins werden im Ofen goldbraun"}, "SchokoOhneMehl": {"D": "Ein saftiges Stück Schokokuchen wird angehoben"}, "BerlinerBowl": {"D": "Ein Löffel mit rotem Kern wird herausgehoben"}, "KokosWoelkchen": {"D": "Kokos-Wölkchen werden im Ofen goldbraun"}, "Cremeschnitten": {"D": "Eine dicke Cremeschnitte wird angehoben"}, "SalamiPizza": {"D": "Ein Stück Salami-Pizza mit Käsefäden"}, "JapanKaesekuchen": {"D": "Der Käsekuchen geht im Ofen hoch auf"}, "GedeckterApfel": {"D": "Heller Guss läuft über den Apfelkuchen"}, "Schichtsalat": {"D": "Dressing fließt auf den bunten Schichtsalat"}}
ROH2 = {n: f"rjan/roh/{n}_N1.mp4" for n in P}
ROH2["SalamiPizza"] = "rjan/roh/SalamiPizza_N2.mp4"
ROH2["PizzaMuffins"] = "rjan/roh/PizzaMuffins_N2.mp4"
ROH3 = {"SalamiPizza": "rjan/roh/SalamiPizza_N1.mp4"}
def jobs(namen=None):
    T = json.load(open(HIER + "/rt_v06_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": [HF + f"rjan/roh/{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []), "voice": None, "text": T[n]["sprecher"], "ziel": "rjan/v06",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/rt_v06_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
