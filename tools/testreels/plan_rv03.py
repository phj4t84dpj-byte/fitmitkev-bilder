# -*- coding: utf-8 -*-
# Schnittpläne neue Januar-Reels V03 = So 10.1.–Do 14.1. (Facebook + fitmitkevclips). Aufbau wie plan_j28.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0, im dritten + 30,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_v03.py)
LU = [0.10, 0.10, 1.0, 1.0]        # linken und oberen Rand wegschneiden
O25 = [0.13, 0.26, 0.87, 1.0]      # oberes Viertel wegschneiden
Z = {'PizzaHawaii': 10.2, 'DoenerKuchen': 10.6, 'HotDogAuflauf': 10.2, 'KalterHund': 9.9, 'GyrosKartoffelAuflauf': 10.6, 'FlammkuchenKartoffeln': 11.0, 'SchokoMousse': 9.9, 'Kaesespaetzle': 10.6, 'PizzaZupfbrot': 10.7, 'BlaubeerBowl': 10.2, 'Pastitsio': 10.7, 'Quarkbroetchen': 10.2, 'Schneekuchen': 10.1}
# Wort-Nummern siehe Sprechertexte in rt_v03_texte.json
P = {
 "PizzaHawaii": {"D": [s(15.05, 17.05, 5), s(2.9, 4.4, 9), s(5.5, 7.1, 10), s(7.8, 8.85, 11), s(10.8, 11.9, 13), s(0.1, 1.75, 16), s(12.6, 14.2, 18), s(17.5, 19.6, zeit=Z["PizzaHawaii"]), s(20.5, 24.5, ENDE)]},
 "DoenerKuchen": {"D": [s(15.05, 17.0, 4), s(3.3, 4.8, 7), s(5.6, 7.2, 11), s(7.8, 9.4, 12), s(10.9, 12.3, 14), s(13.3, 14.6, 16), s(0.05, 2.2, 18), s(17.3, 18.9, zeit=Z["DoenerKuchen"]), s(22.0, 24.8, ENDE)]},
 "HotDogAuflauf": {"D": [s(15.05, 17.0, 7), s(2.9, 4.6, 11), s(5.6, 7.2, 13), s(7.9, 8.9, 14), s(10.7, 11.75, 15), s(13.4, 14.6, 17), s(0.05, 1.9, 19), s(17.3, 19.5, zeit=Z["HotDogAuflauf"]), s(20.5, 24.5, ENDE)]},
 "KalterHund": {"D": [s(12.8, 14.7, 5), s(2.9, 3.7, 6), s(5.5, 6.45, 8), s(7.9, 9.7, 12), s(0.05, 1.9, 15), s(12.9, 14.7, 19, crop=NAH), s(10.55, 12.05, zeit=Z["KalterHund"]), s(22.1, 24.8, ENDE)]},
 "GyrosKartoffelAuflauf": {"D": [s(15.05, 17.5, 6), s(2.9, 4.6, 8), s(5.6, 7.0, 11), s(7.7, 9.6, 15), s(0.3, 1.6, 16), s(11.1, 12.2, 18), s(13.3, 14.7, 20), s(17.9, 19.7, zeit=Z["GyrosKartoffelAuflauf"]), s(22.2, 24.8, ENDE)]},
 "FlammkuchenKartoffeln": {"D": [s(15.05, 17.3, 4), s(2.8, 4.55, 9), s(0.4, 1.85, 11), s(5.1, 6.7, 14), s(7.8, 9.2, 16), s(10.1, 11.8, 19), s(12.6, 14.5, zeit=Z["FlammkuchenKartoffeln"]), s(20.6, 24.6, ENDE)]},
 "SchokoMousse": {"D": [s(15.55, 17.85, 5), s(2.6, 4.3, 7), s(0.05, 2.05, 11), s(6.5, 7.4, 13), s(7.9, 9.5, 16), s(10.8, 12.4, 18), s(13.05, 14.8, zeit=Z["SchokoMousse"]), s(22.3, 24.8, ENDE)]},
 "Kaesespaetzle": {"D": [s(15.05, 17.4, 5), s(3.0, 3.7, 7), s(5.6, 7.1, 9), s(0.3, 2.2, 13), s(11.1, 12.3, 16), s(12.8, 14.7, 20), s(17.7, 19.6, zeit=Z["Kaesespaetzle"]), s(20.5, 24.5, ENDE)]},
 "PizzaZupfbrot": {"D": [s(15.05, 17.2, 4), s(2.9, 4.5, 8), s(5.1, 6.3, 10), s(7.9, 9.4, 11), s(10.6, 11.5, 13), s(0.1, 1.8, 16), s(13.0, 14.7, 18), s(17.6, 19.6, zeit=Z["PizzaZupfbrot"]), s(20.6, 24.6, ENDE)]},
 "BlaubeerBowl": {"D": [s(15.05, 17.2, 4), s(2.8, 3.6, 6), s(6.0, 7.1, 8), s(8.1, 9.3, 10), s(10.6, 12.0, 12), s(13.3, 14.6, 14), s(0.05, 2.2, 17), s(17.2, 19.3, zeit=Z["BlaubeerBowl"]), s(21.2, 24.6, ENDE)]},
 "Pastitsio": {"D": [s(15.3, 17.5, 4), s(2.8, 4.4, 7), s(5.3, 7.1, 11), s(7.7, 9.3, 15), s(0.05, 1.9, 17), s(10.3, 11.35, 19), s(13.3, 14.7, 21), s(17.6, 19.6, zeit=Z["Pastitsio"]), s(20.5, 24.6, ENDE)]},
 "Quarkbroetchen": {"D": [s(15.05, 17.0, 4), s(3.4, 4.2, 6), s(5.6, 7.1, 9), s(7.9, 9.6, 11), s(10.3, 11.7, 13), s(0.05, 2.8, 19), s(12.3, 14.0, zeit=Z["Quarkbroetchen"]), s(22.0, 24.8, ENDE)]},
 "Schneekuchen": {"D": [s(15.05, 17.2, 4), s(2.9, 4.6, 8), s(5.6, 7.2, 11), s(9.0, 9.95, 12), s(10.6, 11.9, 14), s(0.05, 2.2, 19), s(17.3, 19.3, zeit=Z["Schneekuchen"]), s(22.0, 24.8, ENDE)]},
}
ERST = {"PizzaHawaii": {"D": "Ein Stück Pizza Hawaii wird angehoben"}, "DoenerKuchen": {"D": "Ein Stück Döner-Kuchen kommt heraus"}, "HotDogAuflauf": {"D": "Ein Stück Hot-Dog-Auflauf mit Käsefäden"}, "KalterHund": {"D": "Schokolade fließt über den Kalten Hund"}, "GyrosKartoffelAuflauf": {"D": "Ein Löffel Gyros-Auflauf mit Kartoffeln"}, "FlammkuchenKartoffeln": {"D": "Kartoffeln mit Käsefäden auf dem Heber"}, "SchokoMousse": {"D": "Ein Löffel luftige Schokomousse"}, "Kaesespaetzle": {"D": "Ein Löffel Käsespätzle mit langen Käsefäden"}, "PizzaZupfbrot": {"D": "Ein Stück Zupfbrot wird herausgehoben, der Käse zieht Fäden"}, "BlaubeerBowl": {"D": "Ein Löffel Käsekuchen mit Blaubeersoße"}, "Pastitsio": {"D": "Ein Stück mit allen Schichten kommt heraus"}, "Quarkbroetchen": {"D": "Goldbraune Brötchen werden vom Blech gehoben"}, "Schneekuchen": {"D": "Ein Stück Schneekuchen kommt vom Blech"}}
ROH2 = {n: f"rjan/roh/{n}_N1.mp4" for n in P}
ROH3 = {}
def jobs(namen=None):
    T = json.load(open(HIER + "/rt_v03_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": [HF + f"rjan/roh/{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []), "voice": None, "text": T[n]["sprecher"], "ziel": "rjan/v03",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/rt_v03_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
