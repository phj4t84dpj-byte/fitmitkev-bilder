# -*- coding: utf-8 -*-
# Schnittpläne neue Februar-Reels V10 = Di 9.2.–Fr 12.2. (Facebook + fitmitkevclips). Aufbau wie plan_j28.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0, im dritten + 30,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_v10.py)
LU = [0.10, 0.10, 1.0, 1.0]        # linken und oberen Rand wegschneiden
O25 = [0.13, 0.26, 0.87, 1.0]      # oberes Viertel wegschneiden
RE = [0.0, 0.06, 0.88, 0.94]        # rechten Rand wegschneiden (Finger)
O35 = [0.17, 0.34, 0.83, 1.0]      # oberes Drittel wegschneiden
Z = {'HaselnussBowl': 11.1, 'KaeseSahneTorte': 10.8, 'KaesespaetzleMuffins': 9.2, 'PhillyAuflauf': 12.1, 'StreuselkuchenBowl': 10.8, 'ReisPizza': 11.1, 'ZitronenOhneMehl': 9.6, 'HonigTorte': 10.3, 'CroissantAuflauf': 9.9, 'ChiliAuflauf': 10.6, 'RedVelvetKuchen': 10.1, 'SchinkenKaeseStangen': 10.6}
# Wort-Nummern siehe Sprechertexte in rt_v10_texte.json
P = {
 "HaselnussBowl": {"D": [s(0.05, 2.1, 3), s(7.9, 9.6, 6), s(2.6, 4.6, 10), s(5.6, 7.0, 12), s(0.3, 1.8, 14, crop=NAH), s(10.55, 12.0, zeit=8.92), s(13.05, 14.87, zeit=10.85, crop=O25), s(15.05, 17.5, ENDE)]},
 "KaeseSahneTorte": {"D": [s(15.05, 17.3, 4), s(3.1, 4.7, 7), s(5.66, 6.71, 8), s(7.6, 8.95, 11, crop=RE), s(9.9, 11.7, 13, crop=NAH), s(12.2, 14.6, 17), s(17.3, 19.5, zeit=Z["KaeseSahneTorte"]), s(21.3, 24.6, ENDE)]},
 "KaesespaetzleMuffins": {"D": [s(15.05, 17.3, 4), s(5.35, 6.45, 8), s(3.1, 4.6, 10), s(6.6, 7.4, zeit=5.42), s(0.75, 1.65, zeit=6.1), s(8.2, 9.3, 14), s(10.51, 11.81, 16), s(12.7, 14.7, zeit=Z["KaesespaetzleMuffins"]), s(20.1, 23.4, ENDE)]},
 "PhillyAuflauf": {"D": [s(15.05, 17.3, 4), s(2.8, 4.7, 6), s(5.6, 7.3, 10), s(8.1, 9.8, 13), s(0.17, 1.67, 15), s(10.67, 11.97, 17), s(12.96, 14.3, 19), s(17.3, 19.5, zeit=Z["PhillyAuflauf"]), s(20.59, 23.83, ENDE)]},
 "StreuselkuchenBowl": {"D": [s(0.05, 2.3, 4), s(2.8, 4.6, 7), s(5.35, 7.2, 11), s(7.91, 9.3, 13), s(0.3, 1.8, 15, crop=NAH), s(10.85, 12.3, 17), s(12.7, 14.7, zeit=Z["StreuselkuchenBowl"]), s(17.35, 19.85, ENDE)]},
 "ReisPizza": {"D": [s(15.3, 17.5, 5), s(2.65, 4.35, 9), s(0.3, 2.1, 11), s(5.62, 6.48, 12), s(8.17, 9.19, 14), s(10.53, 11.75, 16), s(12.85, 14.31, 18), s(17.5, 19.6, zeit=Z["ReisPizza"]), s(20.6, 23.81, ENDE)]},
 "ZitronenOhneMehl": {"D": [s(15.05, 17.3, 4), s(2.96, 4.68, 8), s(5.6, 7.1, 10), s(8.02, 9.58, 14), s(10.77, 11.6, 15), s(0.3, 2.2, 18), s(12.86, 14.4, zeit=Z["ZitronenOhneMehl"]), s(22.3, 24.75, ENDE)]},
 "HonigTorte": {"D": [s(0.05, 2.35, 4), s(2.8, 4.41, 6), s(5.4, 7.1, 9), s(8.13, 9.35, 11), s(0.5, 2.0, 13, crop=NAH), s(10.77, 12.08, 15), s(13.1, 14.8, 17), s(15.2, 17.02, zeit=Z["HonigTorte"]), s(21.0, 24.4, ENDE)]},
 "CroissantAuflauf": {"D": [s(15.05, 17.3, 6), s(2.91, 4.4, 10), s(5.54, 7.12, 12), s(0.1, 1.8, 14), s(8.27, 9.66, 16), s(10.4, 11.9, 18), s(12.6, 14.7, zeit=Z["CroissantAuflauf"]), s(21.1, 24.5, ENDE)]},
 "ChiliAuflauf": {"D": [s(15.05, 17.3, 3), s(2.8, 4.6, 6), s(5.6, 7.01, 8), s(8.06, 9.48, 10), s(0.1, 1.9, 14), s(10.27, 11.58, 16), s(12.84, 14.34, 18), s(17.3, 19.5, zeit=Z["ChiliAuflauf"]), s(21.0, 24.22, ENDE)]},
 "RedVelvetKuchen": {"D": [s(0.05, 2.1, 2), s(7.9, 9.8, 5), s(2.9, 4.0, 8), s(5.4, 7.2, 10), s(10.61, 11.53, 11), s(0.4, 1.9, 14, crop=NAH), s(13.1, 14.8, 16), s(15.67, 17.28, zeit=Z["RedVelvetKuchen"]), s(17.4, 19.9, ENDE)]},
 "SchinkenKaeseStangen": {"D": [s(20.05, 22.2, 3), s(3.78, 4.98, 6), s(5.6, 7.3, 10), s(8.4, 10.1, 13), s(10.78, 11.86, 15), s(0.46, 1.9, 17), s(12.9, 14.7, zeit=Z["SchinkenKaeseStangen"]), s(22.2, 24.9, ENDE)]},
}
ERST = {"HaselnussBowl": {"D": "Haselnussmus läuft in den Schokobrei"}, "KaeseSahneTorte": {"D": "Ein Stück Käse-Sahne-Torte wird angehoben"}, "KaesespaetzleMuffins": {"D": "Ein Käsespätzle-Muffin wird angehoben"}, "PhillyAuflauf": {"D": "Steak-Auflauf mit langen Käsefäden"}, "StreuselkuchenBowl": {"D": "Heiße Kirschen laufen auf die Quarkcreme"}, "ReisPizza": {"D": "Ein Stück Reis-Pizza mit Käsefäden"}, "ZitronenOhneMehl": {"D": "Ein Stück Zitronenkuchen wird angehoben"}, "HonigTorte": {"D": "Helle Creme fließt auf den Honigboden"}, "CroissantAuflauf": {"D": "Croissant-Auflauf mit Käsefäden wird angehoben"}, "ChiliAuflauf": {"D": "Chili-Auflauf mit langen Käsefäden"}, "RedVelvetKuchen": {"D": "Dicke helle Creme fließt auf den roten Kuchen"}, "SchinkenKaeseStangen": {"D": "Geschmolzener Käse in der aufgeschnittenen Stange"}}
ORD = lambda n: "rjan/roh/" if n in ("ZitronenOhneMehl",) else "rfeb/roh/"
ROH2 = {n: f"{ORD(n)}{n}_N1.mp4" for n in P}
ROH3 = {}
def jobs(namen=None):
    T = json.load(open(HIER + "/rt_v10_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": [HF + f"{ORD(n)}{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []), "voice": None, "text": T[n]["sprecher"], "ziel": "rjan/v10",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/rt_v10_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
