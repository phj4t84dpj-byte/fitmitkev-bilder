# -*- coding: utf-8 -*-
# Schnittpläne J10 (Mi 13.1.2027). Aufbau wie plan_j09.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0.
#   HaehnchenCaprese, FleischPizza, PfirsichGussKuchen: fertiges Gericht aus N1 · SchnitzelHawaii: aus N2 (N1 zeigt paniertes Fleisch)
#   FleischPizza  Gabel N1 nur bis 6,55 (danach teilt sich der Bissen) · Soße nur bis 3,8 (danach springt die Schüssel) · Ofen nur ab 11,05
#   SchnitzelHawaii  Gabel N2 erst ab 5,55 (davor ein Finger am Rand)
#   BlechBoerek, MilchSchnitten  Heber und Gabel aus N1 (Roh steht fast still / Finger am Rand) · MilchSchnitten  Kakao nur 3,3–4,55 · PfirsichGussKuchen  Pfirsiche nur aus N1 (im Roh durchsichtig)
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_j10.py)
Z = {"HaehnchenCaprese": 11.4, "LasagneKlassisch": 11.3, "BlechBoerek": 10.6, "SchnitzelHawaii": 12.2, "FleischPizza": 11.1, "Ameisenkuchen": 9.9, "GoetterspeiseSchnitten": 10.7, "MilchSchnitten": 11.0, "PannaCotta": 11.0, "PfirsichGussKuchen": 10.3}
P = {
 "HaehnchenCaprese": {"D": [s(15.3, 17.3, 5), s(20.8, 22.3, 9), s(3.05, 4.3, 10), s(5.3, 7.3, 15), s(9.05, 9.8, 16), s(10.55, 12.05, 18), s(17.3, 19.3, zeit=Z["HaehnchenCaprese"]), s(22.3, 24.3, ENDE)]},
 "LasagneKlassisch": {"D": [s(0.05, 2.3, 4), s(12.3, 13.3, 6), s(3.05, 4.8, 10), s(5.3, 6.3, 12), s(6.05, 7.3, 16, crop=NAH), s(8.05, 9.55, 18), s(11.05, 12.05, 19), s(0.05, 2.05, zeit=Z["LasagneKlassisch"], crop=NAH), s(12.3, 13.55, ENDE)]},
 "BlechBoerek": {"D": [s(15.55, 17.05, 3), s(2.55, 3.8, 6), s(3.3, 4.8, 12, crop=NAH), s(5.05, 6.8, 15), s(8.05, 9.3, 17), s(11.3, 12.3, 18), s(17.05, 19.05, zeit=Z["BlechBoerek"]), s(20.3, 22.3, ENDE)]},
 "SchnitzelHawaii": {"D": [s(15.3, 17.3, 4), s(20.8, 22.3, 8), s(3.05, 4.8, 12), s(5.3, 7.3, 17), s(8.8, 9.8, 18), s(12.8, 14.3, 20), s(17.3, 19.3, zeit=Z["SchnitzelHawaii"]), s(22.3, 24.3, ENDE, crop=NAH)]},
 "FleischPizza": {"D": [s(15.9, 17.4, 3), s(20.05, 21.55, 8), s(2.8, 3.8, 10), s(5.3, 6.8, 13), s(7.8, 9.3, 17), s(11.3, 12.3, 18), s(16.3, 18.3, zeit=Z["FleischPizza"], crop=NAH), s(12.55, 13.8, ENDE)]},
 "Ameisenkuchen": {"D": [s(0.05, 2.05, 4), s(12.55, 13.8, 7), s(2.8, 4.55, 11), s(5.55, 7.05, 15), s(9.3, 10.05, 16), s(0.8, 2.3, 18, crop=NAH), s(10.55, 11.8, zeit=Z["Ameisenkuchen"]), s(12.55, 14.15, ENDE)]},
 "GoetterspeiseSchnitten": {"D": [s(0.05, 2.3, 4), s(12.55, 14.05, 7), s(3.05, 4.55, 11), s(6.3, 7.3, 12), s(7.8, 9.3, 14), s(0.3, 2.05, 18, crop=NAH), s(10.3, 11.55, zeit=Z["GoetterspeiseSchnitten"]), s(12.8, 14.8, ENDE, crop=NAH)]},
 "MilchSchnitten": {"D": [s(0.05, 2.05, 3), s(20.05, 21.55, 6), s(3.3, 4.55, 9), s(5.3, 6.8, 13), s(8.8, 9.8, 14), s(0.3, 1.8, 16, crop=NAH), s(10.05, 11.3, 19), s(15.05, 17.05, zeit=Z["MilchSchnitten"]), s(21.55, 23.3, ENDE)]},
 "PannaCotta": {"D": [s(0.05, 2.3, 4), s(13.3, 14.8, 7), s(2.8, 4.3, 11), s(5.3, 7.05, 16), s(10.05, 11.3, 18), s(0.8, 2.3, 20, crop=NAH), s(12.55, 14.3, zeit=Z["PannaCotta"]), s(0.3, 2.3, ENDE)]},
 "PfirsichGussKuchen": {"D": [s(15.05, 17.05, 3), s(20.8, 22.55, 7), s(3.05, 4.55, 11), s(15.05, 16.1, 13, crop=NAH), s(17.3, 19.05, 16), s(8.8, 9.8, 17), s(12.55, 14.05, zeit=Z["PfirsichGussKuchen"]), s(22.55, 24.55, ENDE)]},
}
ERST = {"HaehnchenCaprese": {"D": "Heber hebt ein Filet, Käse zieht Fäden"}, "LasagneKlassisch": {"D": "Heber hebt ein Stück mit allen Schichten"}, "BlechBoerek": {"D": "Heber hebt ein knuspriges Stück"},
        "SchnitzelHawaii": {"D": "Heber hebt ein Schnitzel, Käse zieht Fäden"}, "FleischPizza": {"D": "Heber hebt ein Stück, Käse zieht Fäden"}, "Ameisenkuchen": {"D": "Schokolade läuft über den Kuchen"},
        "GoetterspeiseSchnitten": {"D": "Grüne Götterspeise läuft auf die Creme"}, "MilchSchnitten": {"D": "Milchcreme fließt auf den dunklen Boden"}, "PannaCotta": {"D": "Himbeersoße läuft über die Panna Cotta"}, "PfirsichGussKuchen": {"D": "Guss läuft über die Pfirsiche"}}
ROH2 = {"HaehnchenCaprese": "trjan/roh/HaehnchenCaprese_N1.mp4", "SchnitzelHawaii": "trjan/roh/SchnitzelHawaii_N2.mp4", "FleischPizza": "trjan/roh/FleischPizza_N1.mp4", "PfirsichGussKuchen": "trjan/roh/PfirsichGussKuchen_N1.mp4", "BlechBoerek": "trjan/roh/BlechBoerek_N1.mp4", "MilchSchnitten": "trjan/roh/MilchSchnitten_N1.mp4"}
def jobs(namen=None):
    T = json.load(open(HIER + "/trj10_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j10",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj10_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
