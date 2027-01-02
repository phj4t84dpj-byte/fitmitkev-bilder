# -*- coding: utf-8 -*-
# Schnittpläne J25 (Do 28.1.2027). Aufbau wie plan_j24.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_j25.py)
ECKE = [0.0, 0.18, 0.82, 1.0]      # Fingerspitzen oben rechts wegschneiden
LINKS = [0.14, 0.14, 1.0, 1.0]     # Fingerspitzen am linken Rand wegschneiden
UNTEN = [0.08, 0.20, 0.88, 1.0]     # Löffel/Finger am oberen Rand wegschneiden
Z = {"TortelliniTomateSahne": 10.95, "KartoffelWuerstchenPfanne": 9.3, "HuettenkaesePizza": 9.15, "BrokkoliKaeseNudeln": 10.05, "KnoblauchParmesanHaehnchen": 9.55, "NudelMuffins": 8.75, "RaffaelloBowl": 10.75, "BuenoBowl": 10.5, "SacherSchnitten": 9.25, "MandelOrangenKuchen": 9.95}
P = {
 "TortelliniTomateSahne": {"D": [s(0.05, 2.2, 3), s(15.35, 16.5, 6), s(2.7, 4.2, 10), s(0.6, 1.7, 12, crop=NAH), s(5.1, 6.4, 14), s(7.7, 8.7, 16, crop=UNTEN), s(12.9, 14.5, 18), s(16.6, 17.8, zeit=Z["TortelliniTomateSahne"]), s(21.3, 24.0, ENDE)]},
 "KartoffelWuerstchenPfanne": {"D": [s(0.05, 1.5, 2), s(15.05, 16.2, 6), s(3.3, 4.4, 8), s(5.35, 6.5, 12), s(0.6, 1.7, 14, crop=NAH), s(7.6, 8.6, 16), s(12.95, 14.4, 18, crop=[0.16, 0.2, 0.96, 1.0]), s(16.9, 18.1, zeit=Z["KartoffelWuerstchenPfanne"]), s(20.7, 23.4, ENDE)]},
 "HuettenkaesePizza": {"D": [s(16.05, 17.3, 2), s(17.55, 18.8, 4), s(2.7, 4.1, 8), s(6.3, 7.2, 9), s(0.6, 1.6, 11), s(7.7, 9.0, 14), s(11.3, 12.3, 16), s(12.6, 13.8, zeit=Z["HuettenkaesePizza"]), s(21.1, 23.8, ENDE)]},
 "BrokkoliKaeseNudeln": {"D": [s(0.05, 1.9, 3), s(21.05, 22.3, 4), s(2.7, 4.2, 8), s(5.4, 6.7, 12), s(0.7, 1.8, 14, crop=NAH), s(7.7, 9.2, 17), s(12.7, 14.2, zeit=Z["BrokkoliKaeseNudeln"], crop=UNTEN), s(22.4, 24.7, ENDE)]},
 "KnoblauchParmesanHaehnchen": {"D": [s(0.05, 1.45, 3), s(16.9, 18.4, 7), s(2.7, 3.8, 9), s(5.2, 6.5, 11), s(0.4, 1.1, 13, crop=NAH), s(8.5, 9.7, 15), s(11.0, 12.1, 17), s(12.7, 13.9, zeit=Z["KnoblauchParmesanHaehnchen"]), s(21.4, 24.1, ENDE)]},
 "NudelMuffins": {"D": [s(0.05, 1.7, 3), s(16.0, 17.2, 7, crop=NAH), s(2.8, 3.9, 9), s(0.6, 2.0, 13, crop=NAH), s(6.0, 7.1, 16), s(9.1, 9.9, 17), s(12.85, 14.3, zeit=Z["NudelMuffins"]), s(21.6, 24.2, ENDE)]},
 "RaffaelloBowl": {"D": [s(0.05, 1.5, 3), s(20.85, 22.1, 6), s(2.7, 4.0, 10), s(5.2, 6.7, 14), s(0.6, 1.7, 15, crop=NAH), s(7.7, 8.7, 17), s(10.2, 11.4, 19), s(12.7, 14.1, zeit=Z["RaffaelloBowl"]), s(22.35, 24.75, ENDE)]},
 "BuenoBowl": {"D": [s(0.05, 1.7, 4), s(21.05, 22.1, 6), s(2.75, 4.0, 10), s(0.6, 2.2, 12, crop=NAH), s(7.9, 8.9, 13), s(11.35, 12.05, 15, crop=ECKE), s(12.65, 14.1, 17), s(19.9, 21.0, zeit=Z["BuenoBowl"]), s(22.45, 24.8, ENDE)]},
 "SacherSchnitten": {"D": [s(0.3, 1.5, 1), s(15.8, 17.0, 4), s(2.7, 4.1, 8), s(6.2, 7.1, 9), s(7.7, 9.4, 13), s(0.5, 2.2, 16, crop=NAH), s(21.6, 22.4, zeit=Z["SacherSchnitten"]), s(17.1, 19.7, ENDE)]},
 "MandelOrangenKuchen": {"D": [s(0.55, 2.25, 1), s(10.4, 11.7, 4), s(2.7, 3.9, 8), s(5.2, 6.5, 10), s(9.0, 9.8, 11), s(0.75, 2.1, 14, crop=NAH), s(12.9, 14.2, 16), s(21.4, 22.4, zeit=Z["MandelOrangenKuchen"]), s(17.0, 19.7, ENDE)]},
}
ERST = {"TortelliniTomateSahne": {"D": "Tomaten-Sahne-Soße fließt auf die Tortellini"}, "KartoffelWuerstchenPfanne": {"D": "Senfsoße fließt auf Kartoffeln und Wurst"}, "HuettenkaesePizza": {"D": "Pizzastück mit Käsefäden"}, "BrokkoliKaeseNudeln": {"D": "Käsesoße fließt auf die Brokkoli-Nudeln"}, "KnoblauchParmesanHaehnchen": {"D": "Helle Soße fließt auf Hähnchen und Kartoffeln"}, "NudelMuffins": {"D": "Eiermilch fließt auf die Nudeln im Muffinblech"}, "RaffaelloBowl": {"D": "Weiße Creme fließt auf die Keksbrösel"}, "BuenoBowl": {"D": "Haselnusssoße fließt auf die Creme"}, "SacherSchnitten": {"D": "Schokolade fließt auf die Aprikosenschicht"}, "MandelOrangenKuchen": {"D": "Orangenguss fließt auf den Kuchen"}}
ROH2 = {n: f"trjan/roh/{n}_N1.mp4" for n in P}
ROH3 = {}      # drittes Rohvideo, Zeiten + 30,0
def jobs(namen=None):
    T = json.load(open(HIER + "/trj25_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []) if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j25",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj25_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
