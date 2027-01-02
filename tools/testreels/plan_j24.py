# -*- coding: utf-8 -*-
# Schnittpläne J24 (Mi 27.1.2027). Aufbau wie plan_j23.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_j24.py)
ECKE = [0.0, 0.18, 0.82, 1.0]      # Fingerspitzen oben rechts wegschneiden
LINKS = [0.14, 0.14, 1.0, 1.0]     # Fingerspitzen am linken Rand wegschneiden
UNTEN = [0.08, 0.20, 0.88, 1.0]     # Löffel/Finger am oberen Rand wegschneiden
Z = {"OrangenHaehnchen": 10.2, "FetaPasta": 9.5, "GyrosReisPfanne": 10.55, "HackbaellchenSenfsosse": 9.35, "KartoffelsalatJoghurt": 10.3, "AjvarNudeln": 9.5, "ZupfkuchenBowl": 9.5, "SnickersBowl": 10.5, "ZitronenMohnKuchen": 9.5, "RoteGruetzeSchnitten": 9.1}
P = {
 "OrangenHaehnchen": {"D": [s(0.05, 2.0, 3), s(15.1, 16.3, 6), s(5.35, 6.7, 9), s(2.7, 4.7, 13), s(0.5, 1.6, 14, crop=NAH), s(7.7, 9.4, 18, crop=UNTEN), s(10.4, 11.7, zeit=Z["OrangenHaehnchen"]), s(21.6, 24.5, ENDE)]},
 "FetaPasta": {"D": [s(0.05, 1.3, 1), s(15.3, 16.9, 6), s(2.7, 4.2, 10), s(5.4, 6.4, 12), s(7.6, 8.5, 13), s(10.4, 11.5, 15), s(12.9, 14.5, 18), s(17.0, 18.1, zeit=Z["FetaPasta"]), s(21.3, 24.2, ENDE)]},
 "GyrosReisPfanne": {"D": [s(0.05, 2.35, 6), s(3.85, 5.05, 9, crop=UNTEN), s(6.1, 7.2, 11, crop=UNTEN), s(8.1, 9.4, 15, crop=[0.14, 0.28, 0.86, 1.0]), s(0.7, 2.0, 17, crop=NAH), s(13.1, 14.8, 19), s(32.5, 33.8, zeit=Z["GyrosReisPfanne"]), s(34.4, 37.2, ENDE)]},
 "HackbaellchenSenfsosse": {"D": [s(0.05, 1.9, 3), s(15.6, 16.7, 6), s(3.7, 4.85, 9, crop=UNTEN), s(5.2, 6.5, 13), s(0.6, 1.6, 14, crop=NAH), s(10.7, 12.2, 18), s(12.7, 13.9, zeit=Z["HackbaellchenSenfsosse"]), s(21.5, 24.3, ENDE)]},
 "KartoffelsalatJoghurt": {"D": [s(0.3, 2.2, 3), s(15.35, 16.4, 5), s(5.6, 6.95, 9), s(0.6, 1.8, 10, crop=NAH), s(9.05, 9.65, 12, crop=UNTEN), s(10.3, 11.6, 14, crop=UNTEN), s(12.5, 14.1, 18), s(16.7, 17.8, zeit=Z["KartoffelsalatJoghurt"]), s(21.6, 24.3, ENDE)]},
 "AjvarNudeln": {"D": [s(0.05, 1.6, 3), s(15.35, 16.5, 4), s(2.65, 3.9, 8), s(5.85, 7.2, 11, crop=[0.28, 0.28, 1.0, 1.0]), s(0.5, 1.6, 13, crop=NAH), s(7.75, 8.5, zeit=7.2, crop=UNTEN), s(12.9, 14.3, 17), s(16.8, 17.8, zeit=Z["AjvarNudeln"]), s(21.8, 24.6, ENDE)]},
 "ZupfkuchenBowl": {"D": [s(0.05, 1.7, 2), s(20.3, 21.6, 6), s(2.7, 4.1, 10), s(5.4, 6.7, 14), s(0.5, 1.6, 15, crop=NAH), s(15.95, 17.6, 19, crop=UNTEN), s(17.7, 18.5, zeit=Z["ZupfkuchenBowl"], crop=NAH), s(21.7, 24.6, ENDE)]},
 "SnickersBowl": {"D": [s(0.05, 1.8, 3), s(20.4, 21.6, 6), s(2.7, 4.3, 10), s(5.4, 6.6, 14), s(0.6, 1.7, 16, crop=NAH), s(7.8, 8.7, 18), s(12.75, 14.0, 20), s(21.6, 22.6, zeit=Z["SnickersBowl"]), s(22.6, 24.8, ENDE)]},
 "ZitronenMohnKuchen": {"D": [s(0.05, 1.7, 1), s(10.55, 11.75, 4), s(5.5, 6.7, 8), s(2.75, 3.8, 12), s(8.7, 9.6, 13), s(0.6, 1.8, 15, crop=NAH), s(12.9, 14.5, 18), s(21.75, 22.7, zeit=Z["ZitronenMohnKuchen"]), s(17.0, 19.7, ENDE)]},
 "RoteGruetzeSchnitten": {"D": [s(0.05, 1.35, 2), s(15.6, 16.9, 5), s(2.7, 3.9, 9), s(5.8, 6.7, 10), s(7.7, 9.1, 12), s(10.0, 11.2, 15), s(0.6, 1.9, 16, crop=NAH), s(21.4, 22.4, zeit=Z["RoteGruetzeSchnitten"]), s(17.3, 19.8, ENDE)]},
}
ERST = {"OrangenHaehnchen": {"D": "Orangensoße fließt auf das Hähnchen"}, "FetaPasta": {"D": "Tomaten-Feta-Soße fließt auf die Penne"}, "GyrosReisPfanne": {"D": "Tzatziki fließt auf Gyros und Reis"}, "HackbaellchenSenfsosse": {"D": "Senfsoße fließt auf die Hackbällchen"}, "KartoffelsalatJoghurt": {"D": "Joghurtsoße fließt auf die Kartoffeln"},
        "AjvarNudeln": {"D": "Paprikasoße fließt auf die Nudeln"}, "ZupfkuchenBowl": {"D": "Vanillecreme fließt auf die Streusel"}, "SnickersBowl": {"D": "Karamell mit Erdnüssen fließt auf die Creme"}, "ZitronenMohnKuchen": {"D": "Zitronenguss fließt auf den Kuchen"}, "RoteGruetzeSchnitten": {"D": "Rote Grütze fließt auf die Creme"}}
ROH2 = {n: f"trjan/roh/{n}_N1.mp4" for n in P}
ROH3 = {"GyrosReisPfanne": "trjan/roh/GyrosReisPfanne_N2.mp4"}      # drittes Rohvideo, Zeiten + 30,0
def jobs(namen=None):
    T = json.load(open(HIER + "/trj24_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []) if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j24",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj24_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
