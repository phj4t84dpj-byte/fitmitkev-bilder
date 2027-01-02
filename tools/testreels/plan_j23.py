# -*- coding: utf-8 -*-
# Schnittpläne J23 (Di 26.1.2027). Aufbau wie plan_j22.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_j23.py)
ECKE = [0.0, 0.18, 0.82, 1.0]      # Fingerspitzen oben rechts wegschneiden
LINKS = [0.14, 0.14, 1.0, 1.0]     # Fingerspitzen am linken Rand wegschneiden
Z = {"CurryNudeln": 9.7, "MarryMeChicken": 10.0, "SchnelleManti": 10.1, "LoadedNachos": 10.5, "TortillaPizza": 9.5, "BBQHaehnchenKartoffeln": 11.3, "JaffaSchnitten": 9.25, "BienenstichBowl": 9.85, "DubaiSchokoDessert": 10.9, "ToffifeeSchnitten": 9.85}
P = {
 "CurryNudeln": {"D": [s(0.05, 2.0, 3), s(15.6, 16.7, 4), s(3.55, 4.8, 7, crop=[0.08, 0.20, 0.88, 1.0]), s(5.35, 6.75, 11, crop=LINKS), s(7.8, 9.1, 15), s(0.5, 2.0, 18, crop=NAH), s(12.9, 14.3, zeit=Z["CurryNudeln"]), s(21.1, 24.0, ENDE)]},
 "MarryMeChicken": {"D": [s(0.05, 2.3, 3), s(21.1, 22.3, 6), s(2.8, 3.95, 10), s(0.5, 1.7, 12, crop=NAH), s(5.6, 6.8, 14), s(8.0, 9.5, 17), s(10.4, 11.7, zeit=Z["MarryMeChicken"]), s(22.1, 24.75, ENDE)]},
 "SchnelleManti": {"D": [s(7.85, 9.3, 2), s(15.5, 16.8, 4), s(5.3, 6.9, 8), s(8.3, 9.6, 10, crop=NAH), s(2.85, 4.0, 12), s(10.4, 11.7, 16, crop=NAH), s(17.0, 18.4, 18), s(12.9, 14.2, zeit=Z["SchnelleManti"], crop=NAH), s(22.1, 24.8, ENDE)]},
 "LoadedNachos": {"D": [s(0.3, 2.1, 3), s(21.05, 22.3, 5), s(2.9, 4.1, 8), s(5.2, 5.9, zeit=4.98), s(7.9, 8.8, 12), s(10.5, 11.3, 13), s(12.6, 13.7, 15), s(15.1, 16.9, 19), s(17.1, 18.4, zeit=Z["LoadedNachos"], crop=NAH), s(22.5, 24.8, ENDE)]},
 "TortillaPizza": {"D": [s(15.3, 16.8, 3), s(0.3, 1.25, 6), s(1.25, 2.3, 8, crop=NAH), s(2.9, 4.0, 10), s(5.3, 6.5, 12), s(7.9, 8.9, 16), s(12.9, 14.5, 19), s(10.4, 11.6, zeit=Z["TortillaPizza"]), s(22.1, 24.75, ENDE)]},
 "BBQHaehnchenKartoffeln": {"D": [s(0.05, 1.7, 2), s(15.5, 17.3, 6), s(2.85, 4.7, 9), s(5.4, 6.6, 11), s(0.6, 1.7, 12, crop=NAH), s(7.9, 9.3, 15), s(11.1, 12.2, 17), s(12.9, 14.2, zeit=Z["BBQHaehnchenKartoffeln"]), s(22.3, 24.8, ENDE)]},
 "JaffaSchnitten": {"D": [s(0.05, 1.9, 3), s(15.4, 16.7, 6), s(2.9, 4.1, 10), s(5.6, 6.6, 11), s(8.1, 9.5, 13), s(0.5, 2.25, 16, crop=NAH), s(21.9, 22.9, zeit=Z["JaffaSchnitten"]), s(17.0, 19.7, ENDE)]},
 "BienenstichBowl": {"D": [s(0.05, 1.7, 2), s(21.05, 22.4, 6), s(2.9, 4.2, 10), s(5.4, 6.8, 12), s(7.9, 9.2, 16), s(16.5, 17.9, 18), s(12.9, 14.1, zeit=Z["BienenstichBowl"]), s(22.4, 24.85, ENDE)]},
 "DubaiSchokoDessert": {"D": [s(0.3, 1.8, 1), s(15.4, 16.7, 4), s(3.3, 4.85, 9), s(5.4, 6.9, 11), s(0.6, 1.9, 13, crop=NAH), s(7.9, 9.2, 15), s(10.4, 11.8, 18), s(21.9, 22.9, zeit=Z["DubaiSchokoDessert"]), s(17.0, 19.7, ENDE)]},
 "ToffifeeSchnitten": {"D": [s(0.05, 1.95, 3), s(15.05, 16.3, 6), s(2.9, 4.3, 10), s(5.4, 6.8, 12), s(7.9, 8.8, 14), s(0.4, 1.6, 16, crop=NAH), s(10.2, 11.6, 18), s(21.1, 22.1, zeit=Z["ToffifeeSchnitten"]), s(16.8, 19.5, ENDE)]},
}
ERST = {"CurryNudeln": {"D": "Currysoße fließt auf die Nudeln"}, "MarryMeChicken": {"D": "Tomaten-Sahne-Soße fließt auf das Hähnchen"}, "SchnelleManti": {"D": "Joghurt fließt auf die Tortellini"}, "LoadedNachos": {"D": "Käsesoße fließt auf die Nachos"}, "TortillaPizza": {"D": "Heber zieht ein Stück mit Käsefäden"},
        "BBQHaehnchenKartoffeln": {"D": "Barbecue-Soße fließt auf Hähnchen und Kartoffeln"}, "JaffaSchnitten": {"D": "Schokolade fließt auf die Orangenschicht"}, "BienenstichBowl": {"D": "Honigmandeln fließen auf die Creme"}, "DubaiSchokoDessert": {"D": "Schokolade fließt auf die Pistaziencreme"}, "ToffifeeSchnitten": {"D": "Karamell fließt auf die Haselnüsse"}}
ROH2 = {n: f"trjan/roh/{n}_N1.mp4" for n in P}
ROH3 = {}      # drittes Rohvideo, Zeiten + 30,0
def jobs(namen=None):
    T = json.load(open(HIER + "/trj23_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []) if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j23",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj23_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
