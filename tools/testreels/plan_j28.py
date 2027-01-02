# -*- coding: utf-8 -*-
# Schnittpläne J28 (So 31.1.2027). Aufbau wie plan_j27.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_j28.py)
ECKE = [0.0, 0.18, 0.82, 1.0]      # Fingerspitzen oben rechts wegschneiden
LINKS = [0.14, 0.14, 1.0, 1.0]     # Fingerspitzen am linken Rand wegschneiden
UNTEN = [0.08, 0.20, 0.88, 1.0]     # Löffel/Finger am oberen Rand wegschneiden
Z = {"HotHonigHaehnchen": 9.1, "PfirsichHaehnchenCurry": 10.4, "SchinkenSahneSpaetzle": 10.1, "GnocchiHackAuflauf": 9.9, "HaehnchenZucchiniPfanne": 10.1, "PaprikaHackReisAuflauf": 10.1, "PutenGulasch": 9.6, "MilchreisBowlPflaumen": 9.2, "SchokoBananenBowl": 9.5, "HeisseLiebeBowl": 9.4}
P = {
 "HotHonigHaehnchen": {"D": [s(0.3, 2.0, 3), s(15.2, 16.6, 5), s(6.0, 7.2, 9), s(3.0, 4.5, 13), s(7.9, 9.4, 14), s(10.9, 12.4, 17), s(16.9, 18.6, zeit=Z["HotHonigHaehnchen"]), s(22.9, 24.85, ENDE)]},
 "PfirsichHaehnchenCurry": {"D": [s(0.05, 1.5, 3), s(15.5, 16.8, 6), s(3.0, 4.6, 9), s(5.4, 6.9, 13), s(7.6, 10.2, 18), s(12.8, 14.5, 20, crop=LINKS), s(17.0, 18.2, zeit=Z["PfirsichHaehnchenCurry"]), s(21.8, 24.7, ENDE)]},
 "SchinkenSahneSpaetzle": {"D": [s(0.05, 1.6, 1), s(15.1, 16.3, 4), s(3.2, 4.6, 6), s(5.5, 7.0, 10), s(7.55, 9.9, 14), s(12.9, 14.6, 17, crop=ECKE), s(17.3, 18.5, zeit=Z["SchinkenSahneSpaetzle"]), s(21.5, 24.5, ENDE)]},
 "GnocchiHackAuflauf": {"D": [s(0.05, 1.5, 1, crop=[0.05, 0.0, 0.95, 0.90]), s(15.1, 16.4, 3), s(3.2, 4.7, 8), s(0.6, 2.1, 10, crop=NAH), s(5.6, 7.0, 12), s(8.7, 9.7, 14), s(13.2, 14.6, 16), s(16.6, 17.9, zeit=Z["GnocchiHackAuflauf"]), s(21.9, 24.7, ENDE)]},
 "HaehnchenZucchiniPfanne": {"D": [s(0.05, 1.5, 3), s(15.2, 16.5, 6), s(3.0, 4.4, 8), s(5.3, 6.8, 12), s(0.9, 2.2, 13, crop=NAH), s(7.8, 9.0, 15, crop=ECKE), s(13.0, 14.6, 17), s(16.8, 18.0, zeit=Z["HaehnchenZucchiniPfanne"]), s(21.8, 24.5, ENDE)]},
 "PaprikaHackReisAuflauf": {"D": [s(0.05, 1.5, 2), s(15.2, 16.5, 5), s(3.1, 4.5, 8), s(0.8, 2.2, 12, crop=NAH), s(5.6, 6.9, 14), s(9.0, 10.0, 16), s(13.0, 14.5, 18), s(16.8, 18.0, zeit=Z["PaprikaHackReisAuflauf"]), s(21.9, 24.7, ENDE)]},
 "PutenGulasch": {"D": [s(0.05, 1.3, 2), s(15.2, 16.3, 4), s(2.7, 3.9, 7), s(5.4, 6.9, 11), s(0.9, 2.2, 12, crop=NAH), s(10.2, 11.6, 16), s(12.9, 14.5, 19, crop=LINKS), s(21.3, 24.8, ENDE)]},
 "MilchreisBowlPflaumen": {"D": [s(0.05, 1.3, 2), s(15.1, 16.5, 4), s(5.5, 7.0, 8), s(3.1, 4.6, 12), s(0.6, 2.0, 14, crop=NAH), s(11.5, 12.3, 16), s(12.9, 14.4, 18), s(16.8, 18.4, zeit=Z["MilchreisBowlPflaumen"]), s(21.5, 24.4, ENDE)]},
 "SchokoBananenBowl": {"D": [s(0.3, 1.8, 3), s(15.1, 16.5, 6), s(2.9, 4.4, 10), s(5.6, 7.0, 14), s(8.1, 9.1, 15), s(0.9, 2.2, 17, crop=NAH), s(10.3, 11.8, 19), s(16.8, 18.2, zeit=Z["SchokoBananenBowl"]), s(21.5, 24.5, ENDE)]},
 "HeisseLiebeBowl": {"D": [s(0.05, 1.5, 2), s(20.6, 21.8, 5), s(2.8, 4.3, 9), s(5.75, 7.2, 13), s(0.7, 2.2, 16, crop=NAH), s(11.0, 12.3, 19), s(13.0, 14.6, zeit=Z["HeisseLiebeBowl"]), s(22.2, 24.7, ENDE)]},
}
ERST = {"HotHonigHaehnchen": {"D": "Honigsoße fließt auf das knusprige Hähnchen"}, "PfirsichHaehnchenCurry": {"D": "Currysoße fließt auf das Hähnchen"}, "SchinkenSahneSpaetzle": {"D": "Helle Soße fließt auf die Spätzle"}, "GnocchiHackAuflauf": {"D": "Hacksoße fließt auf die Gnocchi"}, "HaehnchenZucchiniPfanne": {"D": "Helle Soße fließt auf Hähnchen und Zucchini"}, "PaprikaHackReisAuflauf": {"D": "Hacksoße fließt auf Reis und Paprika"}, "PutenGulasch": {"D": "Paprikasoße fließt auf das Fleisch"}, "MilchreisBowlPflaumen": {"D": "Heiße Pflaumen fließen auf den Milchreis"}, "SchokoBananenBowl": {"D": "Schokosoße fließt auf die Bananen"}, "HeisseLiebeBowl": {"D": "Heiße Himbeeren fließen auf die Creme"}}
ROH2 = {n: f"trjan/roh/{n}_N1.mp4" for n in P}
ROH2.update({n: f"trjan/roh/{n}_N2.mp4" for n in ("HotHonigHaehnchen", "MilchreisBowlPflaumen", "SchokoBananenBowl", "SchinkenSahneSpaetzle")})
ROH3 = {}      # drittes Rohvideo, Zeiten + 30,0
def jobs(namen=None):
    T = json.load(open(HIER + "/trj28_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []) if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j28",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj28_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
