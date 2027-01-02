# -*- coding: utf-8 -*-
# Schnittpläne J20 (Sa 23.1.2027). Aufbau wie plan_j19.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_j20.py)
Z = {"BulgurHackPfanne": 9.6, "OfenGemueseFeta": 10.0, "TomatenFrischkaesePenne": 9.6, "HaehnchenSchawarma": 10.2, "ChampignonPfanne": 10.2, "FrankfurterKranzSchnitten": 10.3, "KirschStreuselMuffins": 9.6, "ErdbeerSchokoSchnitten": 9.5, "SchokoPorridge": 10.6, "BirnenQuarkAuflauf": 9.3}
P = {
 "BulgurHackPfanne": {"D": [s(0.05, 1.9, 3), s(15.8, 17.3, 6), s(0.5, 2.1, 10, crop=NAH), s(2.8, 4.1, 12), s(5.3, 6.4, zeit=6.3), s(7.9, 9.1, 17), s(12.8, 14.3, 19), s(17.3, 18.5, zeit=Z["BulgurHackPfanne"]), s(21.5, 24.1, ENDE)]},
 "OfenGemueseFeta": {"D": [s(0.05, 1.7, 2), s(2.8, 4.2, 5), s(5.3, 7.0, 9), s(7.9, 9.5, 13), s(10.4, 11.9, 17, crop=NAH), s(15.5, 17.0, 20), s(17.6, 19.0, zeit=Z["OfenGemueseFeta"]), s(21.9, 24.5, ENDE)]},
 "TomatenFrischkaesePenne": {"D": [s(0.05, 2.0, 2), s(15.9, 17.3, zeit=3.3), s(3.8, 4.8, zeit=4.62), s(5.4, 6.8, 12), s(0.5, 1.6, 14, crop=NAH), s(7.9, 9.3, zeit=8.5, crop=[0.0, 0.18, 0.82, 1.0]), s(12.9, 14.2, zeit=Z["TomatenFrischkaesePenne"]), s(21.2, 23.8, ENDE)]},
 "HaehnchenSchawarma": {"D": [s(0.05, 2.0, 3), s(21.6, 22.8, 6), s(2.9, 4.2, 8), s(5.4, 6.8, 11), s(7.8, 9.0, 14), s(10.6, 12.0, 18), s(15.8, 17.3, 20), s(17.5, 18.8, zeit=Z["HaehnchenSchawarma"]), s(21.9, 24.5, ENDE)]},
 "ChampignonPfanne": {"D": [s(0.05, 2.0, 2), s(2.8, 4.1, 6), s(5.3, 6.6, zeit=4.0), s(11.3, 12.25, 10, crop=NAH), s(9.3, 10.0, 13, crop=NAH), s(12.8, 14.3, 16), s(20.1, 21.3, 19), s(16.4, 17.8, zeit=Z["ChampignonPfanne"]), s(21.6, 24.2, ENDE)]},
 "FrankfurterKranzSchnitten": {"D": [s(0.05, 2.0, 2), s(15.05, 16.3, 5), s(2.8, 4.2, 9), s(5.9, 7.1, 10), s(7.8, 9.3, 13), s(0.5, 1.9, 15, crop=NAH), s(10.4, 12.0, zeit=9.3), s(12.6, 14.0, zeit=Z["FrankfurterKranzSchnitten"]), s(17.0, 19.6, ENDE)]},
 "KirschStreuselMuffins": {"D": [s(0.05, 2.0, 3), s(15.4, 16.7, 7), s(2.8, 4.2, 11), s(5.3, 6.6, 13), s(8.1, 9.5, 16), s(10.4, 11.8, 18), s(1.2, 2.25, 20, crop=NAH), s(15.9, 17.0, zeit=Z["KirschStreuselMuffins"], crop=NAH), s(17.2, 19.8, ENDE)]},
 "ErdbeerSchokoSchnitten": {"D": [s(0.05, 2.0, 3), s(15.4, 16.8, 6), s(3.2, 4.5, 8), s(5.4, 6.8, 12), s(7.9, 9.3, 16), s(0.5, 2.1, 19, crop=NAH), s(12.9, 14.3, zeit=Z["ErdbeerSchokoSchnitten"]), s(21.8, 24.4, ENDE)]},
 "SchokoPorridge": {"D": [s(0.05, 2.0, 3), s(20.3, 21.6, 6), s(2.8, 4.3, 10), s(5.3, 6.5, 12), s(7.8, 8.9, 13), s(10.4, 11.6, zeit=7.15), s(12.9, 14.0, zeit=7.98), s(0.5, 2.0, zeit=9.4, crop=NAH), s(16.0, 17.6, zeit=Z["SchokoPorridge"]), s(21.9, 24.5, ENDE)]},
 "BirnenQuarkAuflauf": {"D": [s(0.05, 1.7, 2), s(15.3, 16.7, 6), s(5.4, 6.9, 10), s(2.9, 4.3, 14), s(0.5, 1.7, zeit=6.3, crop=NAH), s(8.3, 9.6, zeit=7.25), s(11.5, 12.05, zeit=8.0, crop=NAH), s(17.0, 18.6, zeit=Z["BirnenQuarkAuflauf"]), s(21.7, 24.3, ENDE)]},
}
ERST = {"BulgurHackPfanne": {"D": "Tomatensoße fließt auf das Hack"}, "OfenGemueseFeta": {"D": "Dressing fließt auf das Ofengemüse"}, "TomatenFrischkaesePenne": {"D": "Rosa Soße fließt auf die Penne"}, "HaehnchenSchawarma": {"D": "Knoblauchsoße fließt auf das Hähnchen"}, "ChampignonPfanne": {"D": "Dip fließt auf die Champignons"},
        "FrankfurterKranzSchnitten": {"D": "Vanillecreme fließt auf die Konfitüre"}, "KirschStreuselMuffins": {"D": "Muffins gehen im Ofen auf"}, "ErdbeerSchokoSchnitten": {"D": "Schokolade fließt auf die rosa Creme"}, "SchokoPorridge": {"D": "Erdnussmus fließt auf den Porridge"}, "BirnenQuarkAuflauf": {"D": "Quarkmasse fließt auf die Birnen"}}
ROH2 = {n: f"trjan/roh/{n}_N1.mp4" for n in P}
ROH3 = {}      # drittes Rohvideo, Zeiten + 30,0
def jobs(namen=None):
    T = json.load(open(HIER + "/trj20_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []) if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j20",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj20_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
