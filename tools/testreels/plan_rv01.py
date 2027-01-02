# -*- coding: utf-8 -*-
# Schnittpläne neue Januar-Reels R01 (Facebook + fitmitkevclips). Aufbau wie plan_j28.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0, im dritten + 30,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_v01.py)
Z = {"CurrywurstAuflauf": 10.9, "GyrosLasagne": 9.9, "CheeseburgerAuflauf": 9.9, "PizzaKartoffeln": 9.4, "SmashBurgerWrap": 9.0, "ZitronenkuchenBowl": 9.9, "NusseckenBowl": 9.9, "Franzbroetchen": 9.9, "SchwarzwaelderKuchen": 11.2, "Puddingbrezeln": 9.9}
P = {
 "CurrywurstAuflauf": {"D": [s(15.05, 17.2, 3), s(2.9, 4.7, 7), s(5.3, 6.55, 11, crop=OBEN), s(0.05, 1.25, 12), s(8.3, 9.7, 14), s(10.9, 12.1, 16), s(12.7, 14.4, 18, crop=OBEN), s(17.5, 19.3, zeit=Z["CurrywurstAuflauf"]), s(22.5, 24.8, ENDE)]},
 "GyrosLasagne": {"D": [s(15.05, 17.6, 6), s(2.9, 4.6, 9), s(5.6, 7.2, 13), s(0.4, 1.7, 16), s(8.1, 9.5, 18), s(11.0, 12.2, 19), s(12.9, 14.0, 22), s(17.8, 19.0, zeit=Z["GyrosLasagne"]), s(22.5, 24.8, ENDE)]},
 "CheeseburgerAuflauf": {"D": [s(15.05, 17.1, 3), s(2.9, 4.5, 6), s(5.4, 7.2, 10), s(0.4, 1.8, 12), s(7.8, 9.2, 14), s(11.0, 12.0, 15), s(12.5, 14.5, 18), s(17.4, 18.8, zeit=Z["CheeseburgerAuflauf"]), s(22.0, 24.8, ENDE)]},
 "PizzaKartoffeln": {"D": [s(15.05, 16.9, 4), s(0.6, 1.7, 5), s(3.1, 4.2, 7), s(5.2, 7.0, 11), s(8.4, 10.0, 16), s(12.6, 14.7, 19), s(17.1, 18.9, zeit=Z["PizzaKartoffeln"]), s(22.0, 24.8, ENDE)]},
 "SmashBurgerWrap": {"D": [s(16.2, 17.9, 4), s(2.6, 4.4, 7), s(5.3, 7.3, 13), s(8.3, 9.2, 14), s(10.4, 11.2, 15), s(18.0, 19.55, 21), s(12.55, 14.8, ENDE)]},
 "ZitronenkuchenBowl": {"D": [s(15.05, 17.2, 4), s(2.9, 4.0, 7), s(5.4, 6.6, 10), s(8.4, 9.8, 14), s(11.0, 12.0, 16), s(0.05, 2.2, 18), s(12.6, 14.8, zeit=Z["ZitronenkuchenBowl"]), s(22.3, 24.8, ENDE)]},
 "NusseckenBowl": {"D": [s(15.05, 17.2, 4), s(2.9, 4.5, 8), s(5.5, 7.0, 12), s(8.8, 9.8, 13), s(10.5, 11.9, 14), s(12.7, 13.8, 16), s(0.05, 2.0, 18), s(17.6, 19.4, zeit=Z["NusseckenBowl"]), s(22.0, 24.8, ENDE)]},
 "Franzbroetchen": {"D": [s(15.05, 17.2, 4), s(5.5, 7.1, 8), s(0.05, 2.0, 11), s(3.0, 4.5, 13), s(7.6, 9.8, 16), s(10.9, 12.3, 18), s(17.6, 18.8, zeit=Z["Franzbroetchen"]), s(21.5, 24.8, ENDE)]},
 "SchwarzwaelderKuchen": {"D": [s(15.05, 17.0, 4), s(2.9, 4.6, 8), s(5.5, 6.9, 10), s(8.7, 9.8, 11), s(10.5, 12.0, 13), s(0.3, 1.8, 14), s(12.8, 14.8, 17), s(17.1, 18.25, zeit=Z["SchwarzwaelderKuchen"]), s(18.25, 19.8, ENDE, crop=NAH)]},
 "Puddingbrezeln": {"D": [s(15.05, 17.0, 4), s(2.9, 4.4, 8), s(5.3, 6.6, 10), s(0.2, 1.9, 14), s(33.0, 34.3, 16), s(35.3, 37.0, 18), s(17.1, 18.9, zeit=Z["Puddingbrezeln"]), s(22.0, 24.8, ENDE)]},
}
ERST = {"CurrywurstAuflauf": {"D": "Ein Stück Auflauf kommt heraus, der Käse zieht Fäden"}, "GyrosLasagne": {"D": "Ein Stück Lasagne kommt heraus"}, "CheeseburgerAuflauf": {"D": "Ein Stück Auflauf kommt heraus"}, "PizzaKartoffeln": {"D": "Eine überbackene Kartoffelhälfte wird angehoben"}, "SmashBurgerWrap": {"D": "Burgersoße fließt in den Wrap"}, "ZitronenkuchenBowl": {"D": "Ein Stück Zitronenkuchen kommt heraus"}, "NusseckenBowl": {"D": "Ein Stück mit Schokolade kommt heraus"}, "Franzbroetchen": {"D": "Ein warmes Franzbrötchen wird angehoben"}, "SchwarzwaelderKuchen": {"D": "Ein Stück mit Kirschen kommt heraus"}, "Puddingbrezeln": {"D": "Eine fertige Puddingbrezel wird angehoben"}}
ROH2 = {n: f"rjan/roh/{n}_N1.mp4" for n in P}
ROH3 = {"Puddingbrezeln": "rjan/roh/Puddingbrezeln_N2.mp4"}      # drittes Rohvideo, Zeiten + 30,0
def jobs(namen=None):
    T = json.load(open(HIER + "/rt_r01_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": [HF + f"rjan/roh/{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []), "voice": None, "text": T[n]["sprecher"], "ziel": "rjan/v01",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/rt_r01_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
