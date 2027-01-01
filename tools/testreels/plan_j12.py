# -*- coding: utf-8 -*-
# Schnittpläne J12 (Fr 15.1.2027). Aufbau wie plan_j11.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0.
#   PizzaSchnitzel nur mit N2 (N1 zeigt Panade, das Rezept hat keine) · HaehnchenSpiesse N2 · PutenRoellchen Löffel erst ab 0,85 (dunkle Stelle davor)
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_j12.py)
Z = {"Koettbullar": 10.8, "PutenRoellchen": 10.7, "PizzaSchnitzel": 10.4, "BlumenkohlHackAuflauf": 10.2, "HaehnchenSpiesse": 10.8, "KaramellFlan": 10.8, "BananenSchokoKuchen": 10.0, "Himbeertraum": 11.3, "Papageienkuchen": 10.6, "Rotweinkuchen": 10.5}
P = {
 "Koettbullar": {"D": [s(15.05, 16.8, 4), s(20.8, 21.9, 7), s(3.05, 4.05, 10), s(5.05, 6.2, 12), s(7.8, 9.05, 16), s(15.1, 16.75, 18, crop=NAH), s(21.5, 23.2, zeit=Z["Koettbullar"], crop=NAH), s(22.0, 24.0, ENDE)]},
 "PutenRoellchen": {"D": [s(15.85, 17.45, 3), s(17.5, 19.1, 8, crop=NAH), s(2.8, 4.55, 10), s(5.3, 6.3, 12), s(7.8, 8.6, 14), s(12.8, 14.3, 16, crop=NAH), s(18.1, 19.75, zeit=Z["PutenRoellchen"]), s(21.4, 23.8, ENDE)]},
 "PizzaSchnitzel": {"D": [s(15.3, 16.6, 3), s(17.0, 18.7, 7), s(3.3, 4.0, 8), s(5.3, 6.2, 11, crop=NAH), s(7.8, 8.85, 13), s(9.8, 10.55, 15), s(12.6, 14.05, 18, crop=NAH), s(17.8, 19.7, zeit=Z["PizzaSchnitzel"], crop=NAH), s(20.6, 22.9, ENDE)]},
 "BlumenkohlHackAuflauf": {"D": [s(0.05, 1.9, 3), s(2.9, 3.9, 7), s(5.3, 6.8, 10), s(0.4, 2.1, 13, crop=NAH), s(7.8, 9.0, 16), s(10.05, 11.0, 18), s(15.35, 17.3, zeit=Z["BlumenkohlHackAuflauf"]), s(20.9, 22.9, ENDE)]},
 "HaehnchenSpiesse": {"D": [s(15.05, 17.3, 4), s(2.55, 3.3, 7), s(5.05, 6.1, 11), s(7.55, 9.3, 14), s(15.4, 16.2, 16, crop=NAH), s(10.15, 11.65, 18, crop=NAH), s(21.3, 23.0, zeit=Z["HaehnchenSpiesse"]), s(22.0, 24.0, ENDE, crop=NAH)]},
 "KaramellFlan": {"D": [s(0.05, 2.2, 4), s(15.3, 16.4, 7), s(2.8, 4.0, 9), s(5.05, 6.4, 13), s(7.55, 8.85, 17), s(10.3, 11.1, 19), s(0.4, 1.4, 20, crop=NAH), s(16.5, 18.4, zeit=Z["KaramellFlan"]), s(20.6, 22.6, ENDE)]},
 "BananenSchokoKuchen": {"D": [s(20.3, 21.9, 3), s(15.05, 16.05, 7), s(2.6, 4.05, 10), s(5.3, 6.65, 15), s(8.3, 9.1, 16), s(15.05, 16.05, 18, crop=NAH), s(22.1, 24.0, zeit=Z["BananenSchokoKuchen"]), s(12.8, 14.2, ENDE)]},
 "Himbeertraum": {"D": [s(0.05, 1.9, 3), s(15.35, 16.95, 6), s(2.8, 4.2, 10), s(5.3, 6.6, 14), s(0.6, 1.7, 15, crop=NAH), s(7.8, 9.2, 18), s(10.05, 11.15, 20), s(17.6, 19.2, zeit=Z["Himbeertraum"]), s(20.6, 22.6, ENDE)]},
 "Papageienkuchen": {"D": [s(0.05, 2.2, 4), s(15.4, 16.55, 7), s(2.8, 3.65, 9), s(0.4, 1.2, 11, crop=NAH), s(5.55, 7.15, 16), s(7.8, 8.5, 17), s(10.05, 11.15, 19), s(17.1, 18.85, zeit=Z["Papageienkuchen"]), s(21.3, 23.2, ENDE)]},
 "Rotweinkuchen": {"D": [s(0.05, 1.4, 2), s(16.85, 18.1, 6), s(0.4, 2.25, 11, crop=NAH), s(2.8, 4.25, 13), s(5.3, 6.2, 16), s(8.3, 9.1, 17), s(10.3, 11.8, 20), s(18.15, 19.7, zeit=Z["Rotweinkuchen"]), s(20.3, 22.0, ENDE)]},
}
ERST = {"Koettbullar": {"D": "Rahmsoße läuft über die Köttbullar"}, "PutenRoellchen": {"D": "Löffel hebt ein Röllchen aus der Soße"}, "PizzaSchnitzel": {"D": "Heber hebt ein Schnitzel vom Blech"}, "BlumenkohlHackAuflauf": {"D": "Käsesoße fließt auf den Auflauf"}, "HaehnchenSpiesse": {"D": "Erdnusssoße läuft über die Spieße"},
        "KaramellFlan": {"D": "Karamell läuft über den Pudding"}, "BananenSchokoKuchen": {"D": "Heber hebt ein Stück Bananenkuchen"}, "Himbeertraum": {"D": "Creme fließt auf die Himbeeren"}, "Papageienkuchen": {"D": "Rosa Teig fließt in die Form"}, "Rotweinkuchen": {"D": "Rotwein fließt in den Teig"}}
ROH2 = {n: f"trjan/roh/{n}_{'N2' if n in ('PizzaSchnitzel', 'HaehnchenSpiesse', 'KaramellFlan') else 'N1'}.mp4" for n in P}
def jobs(namen=None):
    T = json.load(open(HIER + "/trj12_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j12",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj12_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
