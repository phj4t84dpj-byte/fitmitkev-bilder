# -*- coding: utf-8 -*-
# Schnittpläne neue Januar-Reels V07 = Fr 29.1.–So 31.1. (Facebook + fitmitkevclips). Aufbau wie plan_j28.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0, im dritten + 30,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_v07.py)
LU = [0.10, 0.10, 1.0, 1.0]        # linken und oberen Rand wegschneiden
O25 = [0.13, 0.26, 0.87, 1.0]      # oberes Viertel wegschneiden
RE = [0.0, 0.06, 0.88, 0.94]        # rechten Rand wegschneiden (Finger)
O35 = [0.17, 0.34, 0.83, 1.0]      # oberes Drittel wegschneiden
Z = {'Selterskuchen': 9.9, 'BrownieBowl': 10.8, 'KaesenudelnKF': 10.8, 'OmasWaffeln': 11.2, 'Rotkaeppchen': 11.3, 'DoenerFladen': 11.3, 'Liebesknochen': 10.8, 'Traenenkuchen': 10.8, 'CroqueAuflauf': 9.6}
# Wort-Nummern siehe Sprechertexte in rt_v07_texte.json
P = {
 "Selterskuchen": {"D": [s(0.05, 2.3, 3), s(2.8, 4.3, 6), s(5.2, 5.9, 8), s(0.6, 1.9, 10, crop=NAH), s(7.9, 9.3, 13), s(11.4, 12.25, 14), s(12.8, 14.7, 17), s(15.1, 17.2, zeit=Z["Selterskuchen"]), s(22.3, 24.8, ENDE)]},
 "BrownieBowl": {"D": [s(0.05, 2.3, 4), s(2.8, 4.5, 8), s(5.3, 6.8, 10), s(7.85, 9.45, 14), s(10.9, 12.1, 16), s(13.9, 14.7, 17), s(0.9, 2.25, 20), s(15.05, 17.3, zeit=Z["BrownieBowl"]), s(17.3, 20.8, ENDE)]},
 "KaesenudelnKF": {"D": [s(0.05, 2.3, 4), s(2.7, 4.7, 8), s(5.3, 6.9, 10), s(8.3, 9.8, 12), s(11.4, 12.3, 14, crop=LU), s(12.8, 14.3, 16), s(15.1, 17.0, zeit=Z["KaesenudelnKF"]), s(17.0, 19.8, ENDE)]},
 "OmasWaffeln": {"D": [s(0.05, 2.3, 4), s(2.55, 3.45, 7), s(5.3, 6.9, 9), s(7.85, 9.6, 12), s(10.4, 12.2, 14), s(12.8, 14.2, 16), s(0.1, 1.6, 18, crop=NAH), s(20.1, 22.0, zeit=Z["OmasWaffeln"]), s(22.0, 24.8, ENDE)]},
 "Rotkaeppchen": {"D": [s(15.05, 17.3, 4), s(2.9, 4.7, 8), s(5.55, 7.1, 10), s(8.6, 9.6, 11), s(10.3, 12.1, 13), s(12.8, 14.5, 15), s(0.05, 1.5, 17, crop=[0.18, 0.09, 0.82, 0.73]), s(17.4, 19.3, zeit=Z["Rotkaeppchen"]), s(21.0, 24.5, ENDE)]},
 "DoenerFladen": {"D": [s(15.1, 17.3, 4), s(2.8, 4.6, 8), s(5.5, 7.2, 10), s(7.75, 9.6, 14), s(10.3, 11.9, 16), s(0.2, 2.2, 19), s(20.6, 22.2, zeit=Z["DoenerFladen"]), s(22.2, 24.8, ENDE)]},
 "Liebesknochen": {"D": [s(15.05, 17.3, 4), s(2.8, 4.4, 6), s(5.3, 6.95, 10), s(7.9, 10.1, 13), s(10.75, 12.2, 16), s(0.05, 2.3, 19), s(12.6, 14.7, zeit=Z["Liebesknochen"]), s(21.9, 24.8, ENDE)]},
 "Traenenkuchen": {"D": [s(15.05, 17.3, 4), s(2.7, 4.5, 8), s(5.4, 6.8, 10), s(7.8, 9.7, 15), s(0.25, 1.6, 17), s(10.3, 12.0, 20), s(12.6, 14.7, zeit=Z["Traenenkuchen"]), s(21.5, 24.3, ENDE)]},
 "CroqueAuflauf": {"D": [s(15.05, 17.2, 6), s(2.8, 4.3, 10), s(0.1, 2.0, 14), s(5.5, 6.9, 16), s(7.6, 9.0, 18), s(10.7, 12.2, 20), s(12.7, 14.7, zeit=Z["CroqueAuflauf"]), s(17.2, 19.8, ENDE)]},
}
ERST = {"Selterskuchen": {"D": "Sprudelwasser schäumt im Teig"}, "BrownieBowl": {"D": "Schokolade läuft über den warmen Brownie"}, "KaesenudelnKF": {"D": "Käsesoße fließt über die Nudeln"}, "OmasWaffeln": {"D": "Heiße Kirschen laufen über die Waffeln"}, "Rotkaeppchen": {"D": "Ein Stück mit rotem Spiegel wird angehoben"}, "DoenerFladen": {"D": "Knoblauchsoße läuft über den Döner"}, "Liebesknochen": {"D": "Ein Liebesknochen mit Creme wird angehoben"}, "Traenenkuchen": {"D": "Ein Stück mit Baiserhaube wird angehoben"}, "CroqueAuflauf": {"D": "Ein Stück Auflauf mit langen Käsefäden"}}
ROH2 = {n: f"rjan/roh/{n}_N1.mp4" for n in P}
ROH2["Selterskuchen"] = "rjan/roh/Selterskuchen_N2.mp4"
ROH2["BrownieBowl"] = "rjan/roh/BrownieBowl_N2.mp4"
ROH3 = {}
def jobs(namen=None):
    T = json.load(open(HIER + "/rt_v07_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": [HF + f"rjan/roh/{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []), "voice": None, "text": T[n]["sprecher"], "ziel": "rjan/v07",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/rt_v07_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
