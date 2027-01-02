# -*- coding: utf-8 -*-
# Schnittpläne J19 (Fr 22.1.2027). Aufbau wie plan_j18.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_j19.py)
Z = {"SuesskartoffelPommes": 10.2, "SloppyJoes": 9.6, "HackKaeseTaschen": 9.8, "ChickenAlfredo": 9.6, "HaehnchenBauernsalat": 9.75, "NussNougatSchnitten": 9.25, "MangoJoghurtSchnitten": 9.5, "BeerenClafoutis": 10.3, "ErdbeerTiramisu": 10.5, "MuesliRiegel": 9.5}
P = {
 "SuesskartoffelPommes": {"D": [s(0.05, 2.1, 2), s(2.8, 4.2, 5), s(5.3, 6.7, 7), s(7.55, 9.05, 9), s(10.3, 11.7, 12), s(0.6, 1.7, 14, crop=NAH), s(12.9, 14.3, 16, crop=NAH), s(15.8, 17.0, zeit=Z["SuesskartoffelPommes"]), s(21.0, 23.6, ENDE)]},
 "SloppyJoes": {"D": [s(2.8, 4.3, 2), s(15.3, 16.7, 6), s(3.3, 4.8, 8, crop=NAH), s(5.35, 6.5, 10), s(0.05, 0.85, 13), s(7.8, 8.9, 15), s(10.55, 11.8, 17), s(20.6, 21.8, zeit=Z["SloppyJoes"]), s(17.3, 19.9, ENDE)]},
 "HackKaeseTaschen": {"D": [s(0.05, 1.6, 3), s(15.4, 16.9, 5), s(2.8, 4.2, 8), s(5.5, 6.9, 12), s(7.8, 9.0, 14), s(10.35, 12.0, 17), s(1.3, 2.25, 19, crop=NAH), s(17.3, 18.5, zeit=Z["HackKaeseTaschen"]), s(21.6, 24.2, ENDE)]},
 "ChickenAlfredo": {"D": [s(0.05, 2.0, 2), s(10.5, 11.9, 5), s(2.8, 4.4, 8), s(5.3, 6.45, 12), s(0.5, 2.0, 14, crop=NAH), s(8.8, 10.05, 16, crop=NAH), s(12.6, 13.9, zeit=Z["ChickenAlfredo"]), s(21.0, 23.6, ENDE)]},
 "HaehnchenBauernsalat": {"D": [s(0.05, 2.0, 2), s(13.5, 14.8, 5, crop=NAH), s(5.3, 6.7, 9), s(2.8, 3.95, 13, crop=NAH), s(8.4, 9.1, 15), s(10.35, 11.7, 17, crop=NAH), s(0.4, 1.4, 19, crop=NAH), s(1.4, 2.35, zeit=Z["HaehnchenBauernsalat"]), s(12.55, 14.85, ENDE)]},
 "NussNougatSchnitten": {"D": [s(0.05, 2.0, 3), s(15.6, 17.1, 6), s(2.8, 4.3, 10), s(0.5, 1.9, 14, crop=NAH), s(5.3, 6.8, 16), s(7.8, 9.4, 19), s(10.5, 11.6, zeit=Z["NussNougatSchnitten"]), s(17.3, 19.9, ENDE)]},
 "MangoJoghurtSchnitten": {"D": [s(0.05, 2.0, 2), s(10.7, 12.0, 5), s(2.8, 4.1, 9), s(6.2, 7.1, 10), s(7.8, 9.2, 12), s(0.3, 2.3, 17, crop=NAH), s(10.9, 12.1, zeit=Z["MangoJoghurtSchnitten"], crop=NAH), s(12.75, 14.85, ENDE)]},
 "BeerenClafoutis": {"D": [s(0.05, 1.9, 4), s(15.5, 16.8, 6), s(2.8, 4.4, 10), s(5.3, 6.7, 14), s(0.9, 2.2, 15, crop=NAH), s(8.9, 9.9, 17), s(12.8, 14.0, 19), s(10.5, 11.8, zeit=Z["BeerenClafoutis"]), s(21.6, 24.2, ENDE)]},
 "ErdbeerTiramisu": {"D": [s(0.25, 2.2, 3), s(15.6, 17.2, 6), s(2.8, 4.3, 10), s(5.3, 6.7, 12), s(0.5, 1.7, 15, crop=NAH), s(9.05, 10.25, 18), s(10.55, 11.9, zeit=Z["ErdbeerTiramisu"]), s(12.7, 14.85, ENDE)]},
 "MuesliRiegel": {"D": [s(0.05, 1.7, 3), s(15.6, 16.9, 5), s(2.8, 4.6, 11), s(5.5, 6.35, 15, crop=NAH), s(7.9, 8.8, 17), s(0.5, 1.9, 19, crop=NAH), s(10.6, 12.0, zeit=Z["MuesliRiegel"]), s(12.7, 14.85, ENDE)]},
}
ERST = {"SuesskartoffelPommes": {"D": "Joghurt-Dip fließt auf die Pommes"}, "SloppyJoes": {"D": "Tomatensoße fließt auf das Hack"}, "HackKaeseTaschen": {"D": "Taschen gehen im Ofen auf"}, "ChickenAlfredo": {"D": "Käsesoße fließt auf die Nudeln"}, "HaehnchenBauernsalat": {"D": "Dressing fließt auf den Salat"},
        "NussNougatSchnitten": {"D": "Nougat-Creme fließt auf den Boden"}, "MangoJoghurtSchnitten": {"D": "Mango fließt auf die Creme"}, "BeerenClafoutis": {"D": "Teig fließt auf die Beeren"}, "ErdbeerTiramisu": {"D": "Erdbeersoße fließt auf die Creme"}, "MuesliRiegel": {"D": "Schokolade fließt auf die Hafer-Masse"}}
ROH2 = {n: f"trjan/roh/{n}_N1.mp4" for n in P}
ROH3 = {}      # drittes Rohvideo, Zeiten + 30,0
def jobs(namen=None):
    T = json.load(open(HIER + "/trj19_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []) if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j19",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj19_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
