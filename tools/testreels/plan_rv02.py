# -*- coding: utf-8 -*-
# Schnittpläne neue Januar-Reels V02 = Mi 6.1.–Sa 9.1. (Facebook + fitmitkevclips). Aufbau wie plan_j28.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0, im dritten + 30,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_v02.py)
LU = [0.10, 0.10, 1.0, 1.0]        # linken und oberen Rand wegschneiden
O25 = [0.13, 0.26, 0.87, 1.0]      # oberes Viertel wegschneiden
Z = {"ChickenNuggets": 9.4, "DoenerPizza": 9.9, "PommesSpezial": 9.9, "BurgerSalat": 9.9, "Wuerzfleisch": 10.4, "CheeseburgerLasagne": 9.9, "CurrywurstNudeln": 9.9, "BaumkuchenBowl": 9.9, "MilchcremeTorte": 9.9, "KirschStreuselBowl": 10.1, "QuarkWoelkchen": 9.4, "Herrencreme": 9.9}
# Wort-Nummern siehe Sprechertexte in rt_v02_texte.json
P = {
 "ChickenNuggets": {"D": [s(15.3, 17.5, 6), s(2.9, 4.2, 9), s(5.4, 7.3, 12), s(7.9, 9.5, 14), s(0.6, 1.9, 16), s(10.6, 12.2, 19), s(13.2, 14.7, zeit=Z["ChickenNuggets"]), s(20.1, 23.5, ENDE)]},
 "DoenerPizza": {"D": [s(15.05, 16.8, 3), s(2.9, 4.4, 7), s(5.6, 6.8, 8), s(7.8, 8.8, 9), s(10.3, 12.0, 13), s(13.5, 14.6, 15), s(0.05, 2.2, 17), s(17.6, 19.1, zeit=Z["DoenerPizza"]), s(22.0, 24.8, ENDE)]},
 "PommesSpezial": {"D": [s(15.3, 17.3, 5), s(5.4, 7.1, 8), s(7.9, 9.7, 12), s(10.4, 12.0, 14), s(13.4, 14.6, 16), s(0.05, 2.2, 19), s(17.4, 19.4, zeit=Z["PommesSpezial"]), s(21.5, 24.8, ENDE)]},
 "BurgerSalat": {"D": [s(15.55, 17.4, 4), s(3.1, 4.5, 6), s(5.3, 7.0, 10), s(7.8, 9.0, 13), s(10.6, 12.0, 15), s(12.9, 14.7, 19), s(0.3, 2.2, zeit=Z["BurgerSalat"]), s(21.5, 24.8, ENDE)]},
 "Wuerzfleisch": {"D": [s(15.3, 17.2, 4), s(3.2, 4.7, 7, crop=O25), s(5.5, 6.35, 9), s(7.9, 9.3, 11, crop=LU), s(0.05, 2.0, 14), s(10.4, 11.8, 16), s(13.1, 14.7, 18), s(17.3, 19.3, zeit=Z["Wuerzfleisch"]), s(20.3, 23.8, ENDE)]},
 "CheeseburgerLasagne": {"D": [s(15.05, 17.1, 3), s(2.9, 4.6, 6), s(5.4, 7.2, 10), s(0.4, 1.8, 12), s(7.9, 9.5, 14), s(11.1, 12.1, 15), s(12.9, 14.7, 18), s(17.4, 19.2, zeit=Z["CheeseburgerLasagne"]), s(22.3, 24.8, ENDE)]},
 "CurrywurstNudeln": {"D": [s(15.05, 17.55, 6), s(2.9, 4.6, 10), s(5.5, 7.1, 14), s(0.4, 2.1, 15), s(7.9, 9.2, 17), s(10.5, 12.0, 19), s(12.7, 14.4, zeit=Z["CurrywurstNudeln"]), s(22.5, 24.8, ENDE)]},
 "BaumkuchenBowl": {"D": [s(17.05, 19.0, 4), s(5.4, 7.2, 8), s(7.9, 9.6, 12), s(10.7, 11.9, 13), s(12.8, 14.4, 16), s(0.05, 2.2, 19), s(19.05, 20.0, 22), s(20.4, 24.2, ENDE)]},
 "MilchcremeTorte": {"D": [s(15.05, 17.1, 4), s(2.9, 4.6, 8), s(5.4, 7.0, 12), s(10.3, 12.3, 17), s(0.05, 2.2, 20), s(17.5, 19.5, zeit=Z["MilchcremeTorte"]), s(21.3, 24.8, ENDE)]},
 "KirschStreuselBowl": {"D": [s(15.05, 17.1, 4), s(0.05, 2.1, 8), s(7.9, 9.6, 10), s(10.5, 12.2, 13), s(12.8, 14.8, 16), s(17.1, 19.3, zeit=Z["KirschStreuselBowl"]), s(22.05, 24.8, ENDE)]},
 "QuarkWoelkchen": {"D": [s(15.05, 17.0, 4), s(2.9, 4.2, 7), s(5.5, 7.0, 10), s(7.7, 9.3, 12), s(11.0, 12.6, 15), s(0.05, 2.2, 19), s(13.05, 14.8, zeit=Z["QuarkWoelkchen"]), s(22.5, 24.8, ENDE)]},
 "Herrencreme": {"D": [s(0.05, 2.3, 4), s(2.9, 4.8, 6), s(7.6, 9.5, 10), s(10.3, 12.0, 14), s(1.0, 2.3, 16, crop=NAH), s(20.3, 24.8, ENDE)]},
}
ERST = {"ChickenNuggets": {"D": "Dip fließt über die knusprigen Nuggets"}, "DoenerPizza": {"D": "Ein Stück Döner-Pizza kommt heraus, der Käse zieht Fäden"}, "PommesSpezial": {"D": "Ein Löffel Pommes mit Käsefäden"}, "BurgerSalat": {"D": "Ein großer Löffel Burger-Salat"}, "Wuerzfleisch": {"D": "Ein Löffel Würzfleisch mit Käsefäden"}, "CheeseburgerLasagne": {"D": "Ein Stück Lasagne kommt heraus, der Käse zieht Fäden"}, "CurrywurstNudeln": {"D": "Ein Stück Nudelauflauf mit Käsefäden"}, "BaumkuchenBowl": {"D": "Der Anschnitt mit den vielen Schichten"}, "MilchcremeTorte": {"D": "Ein Stück Torte kommt heraus"}, "KirschStreuselBowl": {"D": "Ein Löffel Kirschen mit Streuseln"}, "QuarkWoelkchen": {"D": "Drei Quark-Wölkchen werden angehoben"}, "Herrencreme": {"D": "Schokostücke fallen auf die Vanillecreme"}}
ROH2 = {n: f"rjan/roh/{n}_N1.mp4" for n in P}
ROH2["BurgerSalat"] = "rjan/roh/BurgerSalat_N2.mp4"
ROH3 = {}
def jobs(namen=None):
    T = json.load(open(HIER + "/rt_v02_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": [HF + f"rjan/roh/{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []), "voice": None, "text": T[n]["sprecher"], "ziel": "rjan/v02",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/rt_v02_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
