# -*- coding: utf-8 -*-
# Schnittpläne J16 (Di 19.1.2027). Aufbau wie plan_j15.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_j16.py)
Z = {"Stroganoff": 10.6, "KuerbisHaehnchenBlech": 10.5, "ErdnussHaehnchen": 12.0, "KartoffelTortilla": 10.6, "SpinatHaehnchen": 10.0, "SchokoZucchiniKuchen": 9.9, "JoghurtBark": 10.8, "CappuccinoSchnitten": 9.7, "AprikosenStreuselSchnitten": 10.2, "Blondies": 9.7}
P = {
 "Stroganoff": {"D": [s(0.05, 2.3, 4), s(17.0, 18.1, 7), s(3.05, 4.5, 10), s(5.3, 7.1, 14), s(0.4, 1.6, 18, crop=NAH), s(8.0, 9.1, 20), s(10.8, 12.3, zeit=Z["Stroganoff"]), s(20.6, 23.2, ENDE)]},
 "KuerbisHaehnchenBlech": {"D": [s(0.85, 2.0, 2), s(17.2, 18.8, 6), s(3.5, 4.3, 8), s(5.55, 6.4, 10), s(0.5, 2.3, 13, crop=NAH), s(7.6, 8.8, 16), s(10.1, 11.5, 18), s(15.5, 17.0, zeit=Z["KuerbisHaehnchenBlech"]), s(21.1, 23.7, ENDE)]},
 "ErdnussHaehnchen": {"D": [s(0.55, 2.35, 3), s(17.0, 18.1, 6), s(2.65, 4.45, 9), s(5.4, 6.9, 13), s(0.8, 1.95, 15, crop=NAH), s(7.6, 8.7, 17), s(10.1, 11.95, 20), s(12.6, 14.05, zeit=Z["ErdnussHaehnchen"]), s(21.2, 23.8, ENDE)]},
 "KartoffelTortilla": {"D": [s(0.1, 1.5, 1), s(15.3, 17.9, 7), s(3.05, 3.9, 9), s(6.3, 7.35, 11), s(0.2, 1.4, 13, crop=NAH), s(7.6, 8.6, 15), s(10.25, 11.3, 19), s(18.2, 19.6, zeit=Z["KartoffelTortilla"]), s(21.0, 23.6, ENDE)]},
 "SpinatHaehnchen": {"D": [s(0.05, 1.9, 3), s(15.9, 17.6, 7), s(2.7, 4.0, 10), s(0.5, 1.85, 14, crop=NAH), s(5.8, 6.6, 16), s(7.9, 9.0, 18), s(10.3, 11.3, 19), s(12.95, 14.6, zeit=Z["SpinatHaehnchen"]), s(21.2, 23.8, ENDE)]},
 "SchokoZucchiniKuchen": {"D": [s(0.05, 2.3, 3), s(17.2, 19.2, 8), s(2.9, 4.2, 12, crop=[0.16, 0.2, 0.96, 1.0]), s(5.4, 6.4, 16), s(8.4, 9.6, 18), s(0.4, 1.9, 20, crop=NAH), s(10.3, 11.25, zeit=Z["SchokoZucchiniKuchen"]), s(21.85, 24.45, ENDE)]},
 "JoghurtBark": {"D": [s(0.3, 1.75, 2), s(15.6, 17.9, 7), s(0.9, 2.05, 10, crop=NAH), s(3.1, 4.1, 12), s(5.4, 6.8, 14), s(8.4, 9.9, 17), s(12.6, 14.0, 20, crop=NAH), s(18.0, 19.1, zeit=Z["JoghurtBark"]), s(12.6, 14.85, ENDE)]},
 "CappuccinoSchnitten": {"D": [s(0.3, 2.3, 3), s(10.3, 11.3, 5), s(2.8, 4.0, 9), s(6.0, 7.1, 10), s(7.8, 9.1, 14), s(0.55, 2.3, 19, crop=NAH), s(10.9, 11.65, zeit=Z["CappuccinoSchnitten"], crop=NAH), s(12.8, 14.75, ENDE)]},
 "AprikosenStreuselSchnitten": {"D": [s(0.3, 2.05, 1), s(17.6, 18.8, 4), s(0.5, 1.9, 8, crop=NAH), s(2.7, 3.95, 10), s(5.7, 7.0, 14), s(7.6, 9.6, 18), s(15.9, 16.9, zeit=Z["AprikosenStreuselSchnitten"]), s(21.7, 24.3, ENDE)]},
 "Blondies": {"D": [s(0.3, 1.9, 3), s(15.9, 18.3, 9), s(1.0, 2.2, 13, crop=NAH), s(5.05, 7.3, 17), s(7.7, 9.5, 20), s(10.3, 11.1, zeit=Z["Blondies"]), s(21.8, 24.3, ENDE)]},
}
ERST = {"Stroganoff": {"D": "Paprika-Rahmsoße fließt auf Fleisch und Pilze"}, "KuerbisHaehnchenBlech": {"D": "Marinade fließt auf Kürbis und Hähnchen"}, "ErdnussHaehnchen": {"D": "Erdnusssoße fließt in die Pfanne"}, "KartoffelTortilla": {"D": "Ei fließt auf die Kartoffeln"}, "SpinatHaehnchen": {"D": "Spinat-Soße fließt auf das Hähnchen"},
        "SchokoZucchiniKuchen": {"D": "Schokolade läuft über den Kuchen"}, "JoghurtBark": {"D": "Joghurt fließt auf das Blech"}, "CappuccinoSchnitten": {"D": "Kaffee-Creme fließt auf den Boden"}, "AprikosenStreuselSchnitten": {"D": "Aprikose fließt auf den Teig"}, "Blondies": {"D": "Teig fließt in die Form"}}
ROH2 = {n: f"trjan/roh/{n}_{'N2' if n == 'Stroganoff' else 'N1'}.mp4" for n in P}
def jobs(namen=None):
    T = json.load(open(HIER + "/trj16_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j16",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj16_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
