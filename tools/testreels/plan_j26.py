# -*- coding: utf-8 -*-
# Schnittpläne J26 (Fr 29.1.2027). Aufbau wie plan_j25.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_j26.py)
ECKE = [0.0, 0.18, 0.82, 1.0]      # Fingerspitzen oben rechts wegschneiden
LINKS = [0.14, 0.14, 1.0, 1.0]     # Fingerspitzen am linken Rand wegschneiden
UNTEN = [0.08, 0.20, 0.88, 1.0]     # Löffel/Finger am oberen Rand wegschneiden
Z = {"SpaghettiHackAuflauf": 10.75, "ZitronenHaehnchenReis": 9.65, "CashewHaehnchen": 9.75, "KrokettenAuflauf": 9.2, "OmasNudelsalat": 10.5, "HaehnchenTacos": 10.3, "YogurettenBowl": 9.85, "ApfelstrudelBowl": 9.6, "SchokoPancakes": 10.0, "HimbeerJoghurtKuchen": 9.3}
P = {
 "SpaghettiHackAuflauf": {"D": [s(0.05, 1.7, 2), s(15.8, 17.05, 5), s(2.7, 3.9, 8), s(0.6, 1.9, 12, crop=NAH), s(5.3, 6.5, 14), s(9.25, 9.9, 15), s(13.1, 14.7, 18), s(17.3, 18.4, zeit=Z["SpaghettiHackAuflauf"]), s(21.6, 24.5, ENDE)]},
 "ZitronenHaehnchenReis": {"D": [s(0.05, 2.0, 3), s(11.3, 12.2, 4), s(3.0, 4.5, 8), s(0.6, 1.9, 12, crop=NAH), s(5.6, 7.0, 14), s(8.3, 9.4, 17), s(12.95, 14.3, zeit=Z["ZitronenHaehnchenReis"]), s(22.0, 24.7, ENDE)]},
 "CashewHaehnchen": {"D": [s(0.05, 1.7, 3), s(15.3, 16.6, 6), s(3.0, 4.4, 9), s(5.8, 7.1, 13), s(0.5, 1.7, 15, crop=NAH), s(8.2, 9.7, 17), s(13.8, 14.8, zeit=Z["CashewHaehnchen"]), s(19.6, 22.4, ENDE)]},
 "KrokettenAuflauf": {"D": [s(1.1, 2.3, 2), s(15.3, 16.3, 6), s(3.3, 4.8, 11), s(5.5, 6.2, 12), s(1.4, 2.2, 13, crop=NAH), s(8.3, 9.5, 15), s(11.0, 12.2, 17), s(13.0, 14.2, zeit=Z["KrokettenAuflauf"]), s(21.5, 24.3, ENDE)]},
 "OmasNudelsalat": {"D": [s(0.05, 2.0, 3), s(17.05, 18.1, 5), s(2.7, 4.3, 9), s(0.6, 1.9, 10, crop=NAH), s(5.5, 6.2, 11), s(7.85, 8.45, 13), s(10.3, 11.2, 15), s(12.8, 14.3, 18), s(18.2, 19.2, zeit=Z["OmasNudelsalat"]), s(21.7, 24.5, ENDE)]},
 "HaehnchenTacos": {"D": [s(0.05, 1.2, 1), s(15.2, 16.4, 4), s(2.9, 4.2, 6), s(5.2, 6.3, 8), s(0.4, 1.7, 10, crop=NAH), s(36.0, 37.1, 13), s(12.9, 14.3, 15), s(17.2, 18.8, zeit=Z["HaehnchenTacos"]), s(20.4, 23.2, ENDE)]},
 "YogurettenBowl": {"D": [s(0.3, 1.8, 3), s(15.3, 16.5, 6), s(2.9, 4.4, 10), s(5.5, 6.7, 14), s(0.6, 1.7, 16, crop=NAH), s(11.5, 12.3, 18), s(13.0, 13.9, 19), s(17.4, 18.7, zeit=Z["YogurettenBowl"]), s(20.2, 23.0, ENDE)]},
 "ApfelstrudelBowl": {"D": [s(0.05, 1.6, 3), s(21.4, 22.6, 6), s(3.0, 3.9, 9), s(5.6, 6.25, 10), s(8.0, 9.4, 14), s(0.6, 1.7, 17, crop=NAH), s(11.0, 12.2, 19), s(13.2, 14.4, zeit=Z["ApfelstrudelBowl"]), s(22.3, 24.7, ENDE)]},
 "SchokoPancakes": {"D": [s(0.05, 1.9, 4), s(17.0, 18.2, 7), s(7.7, 9.0, 11), s(3.0, 4.3, 15), s(0.9, 2.1, 17, crop=NAH), s(10.7, 12.2, 20), s(15.4, 16.7, zeit=Z["SchokoPancakes"]), s(19.8, 22.6, ENDE)]},
 "HimbeerJoghurtKuchen": {"D": [s(0.05, 1.5, 1), s(15.35, 16.5, 4), s(2.7, 3.9, 8), s(5.6, 6.7, 10), s(9.1, 9.8, 11), s(0.6, 1.7, 14, crop=NAH), s(12.9, 14.4, 17), s(21.7, 22.7, zeit=Z["HimbeerJoghurtKuchen"]), s(17.2, 19.8, ENDE)]},
}
ERST = {"SpaghettiHackAuflauf": {"D": "Hacksoße fließt auf die Spaghetti"}, "ZitronenHaehnchenReis": {"D": "Zitronensoße fließt auf das Hähnchen"}, "CashewHaehnchen": {"D": "Dunkle Soße fließt auf Hähnchen und Paprika"}, "KrokettenAuflauf": {"D": "Käsesoße fließt auf die Kroketten"}, "OmasNudelsalat": {"D": "Joghurtsoße fließt auf die Nudeln"}, "HaehnchenTacos": {"D": "Joghurtsoße fließt auf die Tacos"}, "YogurettenBowl": {"D": "Erdbeersoße fließt auf die Creme"}, "ApfelstrudelBowl": {"D": "Zimtäpfel fließen auf die Vanillecreme"}, "SchokoPancakes": {"D": "Schokosoße fließt auf den Stapel"}, "HimbeerJoghurtKuchen": {"D": "Rosa Guss fließt auf den Kuchen"}}
ROH2 = {n: f"trjan/roh/{n}_N1.mp4" for n in P}
ROH2.update({n: f"trjan/roh/{n}_N2.mp4" for n in ("YogurettenBowl", "HaehnchenTacos", "SchokoPancakes", "CashewHaehnchen")})
ROH3 = {"HaehnchenTacos": "trjan/roh/HaehnchenTacos_N1.mp4"}      # drittes Rohvideo, Zeiten + 30,0
def jobs(namen=None):
    T = json.load(open(HIER + "/trj26_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []) if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j26",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj26_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
