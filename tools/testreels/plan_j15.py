# -*- coding: utf-8 -*-
# Schnittpläne J15 (Mo 18.1.2027). Aufbau wie plan_j14.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_j15.py)
Z = {"ZucchiniHackAuflauf": 9.5, "SchnitzelToast": 10.2, "Cannelloni": 10.7, "FajitaPfanne": 11.2, "UeberbackenesGyros": 10.2, "ZitronenQuarkSchnitten": 10.2, "GestuerzterApfelkuchen": 10.5, "KokosCremeSchnitten": 10.7, "HeisseSchokolade": 9.7, "Knuspermuesli": 11.1}
P = {
 "ZucchiniHackAuflauf": {"D": [s(0.05, 1.5, 2), s(12.6, 13.9, 6), s(3.0, 4.3, 10), s(0.5, 2.1, 12, crop=NAH), s(5.35, 6.2, 15), s(7.7, 8.6, 17), s(10.3, 11.1, 18), s(17.1, 18.4, zeit=Z["ZucchiniHackAuflauf"]), s(21.1, 23.7, ENDE)]},
 "SchnitzelToast": {"D": [s(0.05, 1.8, 3), s(17.0, 19.1, 7), s(2.65, 4.05, 11), s(0.7, 2.25, 15, crop=NAH), s(6.3, 7.25, 17), s(8.1, 9.3, 19), s(12.6, 13.95, zeit=Z["SchnitzelToast"]), s(21.4, 24.0, ENDE)]},
 "Cannelloni": {"D": [s(0.05, 2.1, 3), s(12.6, 13.7, 5), s(17.3, 18.3, 8), s(2.9, 4.5, 12), s(0.5, 2.2, 15, crop=NAH), s(5.2, 6.2, 17), s(8.3, 9.3, 19), s(12.7, 14.2, zeit=Z["Cannelloni"], crop=NAH), s(21.2, 23.8, ENDE)]},
 "FajitaPfanne": {"D": [s(20.6, 21.9, 1), s(16.4, 18.1, 5), s(0.2, 1.7, 8), s(3.0, 4.2, 10), s(5.2, 6.8, 13), s(8.7, 9.3, 16), s(10.4, 11.75, 19), s(12.05, 13.28, zeit=Z["FajitaPfanne"]), s(21.9, 24.5, ENDE)]},
 "UeberbackenesGyros": {"D": [s(0.05, 2.1, 3), s(5.5, 6.7, 7), s(2.7, 4.4, 11), s(0.6, 2.2, 15, crop=NAH), s(7.7, 8.7, 17, crop=NAH), s(10.5, 11.8, 19), s(12.6, 14.0, zeit=Z["UeberbackenesGyros"]), s(21.2, 23.8, ENDE)]},
 "ZitronenQuarkSchnitten": {"D": [s(0.05, 2.2, 4), s(17.1, 18.3, 7), s(3.0, 4.5, 12), s(5.7, 6.5, 13), s(7.7, 8.7, 15), s(8.9, 10.0, 18, crop=NAH), s(0.3, 2.2, 20, crop=NAH), s(10.4, 11.3, zeit=Z["ZitronenQuarkSchnitten"]), s(21.5, 24.1, ENDE)]},
 "GestuerzterApfelkuchen": {"D": [s(7.8, 9.0, 2), s(11.55, 12.5, 3), s(0.05, 1.0, 6), s(1.05, 2.25, 8, crop=NAH), s(2.6, 3.9, 10), s(5.9, 7.0, 11), s(9.0, 9.8, 13), s(7.9, 9.4, 17, crop=NAH), s(11.55, 12.5, zeit=Z["GestuerzterApfelkuchen"], crop=NAH), s(12.8, 14.8, ENDE)]},
 "KokosCremeSchnitten": {"D": [s(0.05, 2.25, 4), s(17.4, 18.5, 7), s(5.5, 6.6, 9), s(2.85, 4.4, 12), s(0.6, 2.0, 14, crop=NAH), s(7.8, 9.8, 19), s(15.85, 16.85, zeit=Z["KokosCremeSchnitten"]), s(21.5, 24.1, ENDE)]},
 "HeisseSchokolade": {"D": [s(0.3, 2.0, 2), s(22.5, 23.7, 5), s(3.1, 4.4, 9), s(5.35, 5.95, 10), s(7.8, 8.8, 11), s(0.6, 2.0, 15, crop=NAH), s(10.9, 11.7, 17), s(12.9, 14.2, 19), s(15.3, 16.6, zeit=Z["HeisseSchokolade"]), s(16.6, 19.2, ENDE)]},
 "Knuspermuesli": {"D": [s(10.3, 12.3, 4), s(17.0, 18.3, 7), s(0.05, 1.7, 11), s(2.9, 4.0, 13), s(5.4, 6.4, 16), s(15.6, 16.5, 18), s(7.9, 9.4, 20), s(12.9, 14.5, zeit=Z["Knuspermuesli"]), s(21.5, 24.1, ENDE)]},
}
ERST = {"ZucchiniHackAuflauf": {"D": "Hack-Soße fließt auf die Zucchini"}, "SchnitzelToast": {"D": "Champignon-Rahm fließt auf die Schnitzel"}, "Cannelloni": {"D": "Weiße Soße fließt auf die Cannelloni"}, "FajitaPfanne": {"D": "Joghurt läuft auf die Fajitas"}, "UeberbackenesGyros": {"D": "Orange Soße fließt auf das Gyros"},
        "ZitronenQuarkSchnitten": {"D": "Zitronen-Guss läuft auf die Creme"}, "GestuerzterApfelkuchen": {"D": "Karamell läuft auf den Apfelkuchen"}, "KokosCremeSchnitten": {"D": "Kokos-Creme fließt auf den Boden"}, "HeisseSchokolade": {"D": "Heiße Schokolade fließt in die Tasse"}, "Knuspermuesli": {"D": "Müsli fällt auf den Joghurt"}}
ROH2 = {n: f"trjan/roh/{n}_{'N2' if n == 'UeberbackenesGyros' else 'N1'}.mp4" for n in P}
def jobs(namen=None):
    T = json.load(open(HIER + "/trj15_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j15",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj15_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
