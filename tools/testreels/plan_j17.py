# -*- coding: utf-8 -*-
# Schnittpläne J17 (Mi 20.1.2027). Aufbau wie plan_j16.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_j17.py)
Z = {"BurritoBowl": 10.3, "PestoNudeln": 10.5, "CouscousPfanne": 9.6, "MangoCurry": 10.6, "CaesarSalat": 10.45, "OfenBananen": 8.95, "ErdnussCups": 10.2, "DreiMilchKuchen": 9.45, "ZitronenMuffins": 9.7, "BiskuitRolle": 9.4}
P = {
 "BurritoBowl": {"D": [s(0.05, 2.1, 3), s(20.4, 22.0, 7), s(3.3, 4.4, 9), s(5.6, 6.6, 12, crop=NAH), s(7.8, 8.4, 14), s(10.3, 11.5, 16), s(0.6, 2.1, 18, crop=NAH), s(12.6, 14.0, zeit=Z["BurritoBowl"]), s(21.6, 24.2, ENDE)]},
 "PestoNudeln": {"D": [s(0.05, 2.2, 3), s(15.6, 16.8, 6), s(2.8, 4.2, 9), s(5.5, 6.8, 13), s(0.9, 2.0, 15, crop=NAH), s(8.4, 9.2, 17), s(10.6, 12.0, 19), s(12.6, 13.8, zeit=Z["PestoNudeln"]), s(16.9, 19.5, ENDE)]},
 "CouscousPfanne": {"D": [s(0.05, 1.2, 2), s(16.3, 17.4, 5), s(0.9, 2.2, 8, crop=NAH), s(2.6, 3.6, 10, crop=[0.06, 0.06, 0.94, 0.94]), s(5.1, 6.3, 13), s(7.55, 8.8, 18), s(10.6, 11.8, 20), s(12.8, 14.0, zeit=Z["CouscousPfanne"]), s(21.2, 23.8, ENDE)]},
 "MangoCurry": {"D": [s(0.05, 1.75, 3), s(15.6, 17.1, 6), s(2.6, 4.4, 9), s(0.4, 1.8, 13, crop=NAH), s(5.4, 6.6, 16), s(7.6, 9.2, 18), s(10.4, 11.8, zeit=Z["MangoCurry"]), s(20.9, 23.5, ENDE)]},
 "CaesarSalat": {"D": [s(0.05, 1.6, 1), s(20.9, 22.0, 4), s(2.8, 4.4, 8), s(5.1, 6.6, 10), s(8.1, 8.9, 12), s(10.4, 11.1, 14), s(12.6, 13.6, 16), s(0.8, 2.2, 18, crop=NAH), s(20.2, 21.6, zeit=Z["CaesarSalat"]), s(21.6, 24.2, ENDE)]},
 "OfenBananen": {"D": [s(30.05, 31.7, 2), s(16.0, 17.1, 6), s(2.85, 4.0, 8), s(5.4, 6.5, 10), s(8.0, 8.8, 12), s(31.8, 34.0, 16, crop=NAH), s(12.6, 14.0, zeit=Z["OfenBananen"]), s(21.4, 24.0, ENDE)]},
 "ErdnussCups": {"D": [s(0.05, 1.9, 3), s(15.35, 16.7, 6), s(5.3, 6.8, 9), s(2.6, 4.2, 13), s(20.6, 22.0, 17), s(8.4, 9.7, 20), s(16.6, 17.8, zeit=Z["ErdnussCups"]), s(10.15, 12.5, ENDE)]},
 "DreiMilchKuchen": {"D": [s(0.05, 1.8, 5), s(15.5, 16.5, 6), s(2.85, 4.0, 10), s(6.2, 7.2, 11), s(0.4, 2.25, 15, crop=NAH), s(7.6, 9.8, 19), s(11.3, 12.3, zeit=Z["DreiMilchKuchen"]), s(21.3, 23.9, ENDE)]},
 "ZitronenMuffins": {"D": [s(0.05, 2.3, 3), s(15.1, 16.4, 6), s(2.6, 4.2, 10), s(5.5, 6.6, 13), s(1.0, 2.2, 15, crop=NAH), s(16.9, 18.5, 17), s(18.55, 19.6, zeit=Z["ZitronenMuffins"], crop=NAH), s(21.4, 23.8, ENDE)]},
 "BiskuitRolle": {"D": [s(0.3, 2.3, 3), s(15.6, 17.2, 7), s(2.8, 3.9, 10), s(6.2, 7.2, 11), s(7.7, 9.0, 15), s(0.6, 1.6, 17, crop=NAH), s(10.4, 11.6, 19), s(17.5, 18.3, zeit=Z["BiskuitRolle"]), s(22.1, 24.6, ENDE)]},
}
ERST = {"BurritoBowl": {"D": "Joghurt-Soße fließt auf die Bowl"}, "PestoNudeln": {"D": "Grüne Pesto-Soße fließt in die Pfanne"}, "CouscousPfanne": {"D": "Heiße Brühe fließt auf den Couscous"}, "MangoCurry": {"D": "Curry-Soße fließt auf das Hähnchen"}, "CaesarSalat": {"D": "Dressing fließt auf den Salat"},
        "OfenBananen": {"D": "Schokolade fließt auf die Bananen"}, "ErdnussCups": {"D": "Schokolade fließt auf die Erdnuss-Creme"}, "DreiMilchKuchen": {"D": "Milch fließt auf den Kuchen"}, "ZitronenMuffins": {"D": "Muffins gehen im Ofen auf"}, "BiskuitRolle": {"D": "Creme fließt auf den Biskuit"}}
ROH2 = {n: f"trjan/roh/{n}_N1.mp4" for n in P}
ROH3 = {"OfenBananen": "trjan/roh/OfenBananen_N2.mp4"}      # drittes Rohvideo, Zeiten + 30,0
def jobs(namen=None):
    T = json.load(open(HIER + "/trj17_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []) if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j17",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj17_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
