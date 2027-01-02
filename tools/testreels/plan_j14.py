# -*- coding: utf-8 -*-
# Schnittpläne J14 (So 17.1.2027). Aufbau wie plan_j13.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_j14.py)
Z = {"ApfelZimtWaffeln": 9.1, "JoghurtBombe": 10.0, "SchokoHaselnussCreme": 9.8, "RavioliLasagne": 10.8, "TeriyakiHaehnchen": 10.8, "HaehnchenPastete": 11.3, "RiesenCookie": 8.7, "QuarkZopf": 9.9, "PulledChickenBroetchen": 10.7, "PfefferRahmMedaillons": 11.2}
P = {
 "ApfelZimtWaffeln": {"D": [s(10.55, 11.75, 2), s(0.4, 1.8, 5), s(3.1, 4.75, 11), s(5.4, 6.1, 12), s(7.8, 9.0, 14), s(11.0, 12.25, 16, crop=NAH), s(17.1, 18.4, zeit=Z["ApfelZimtWaffeln"]), s(20.9, 23.5, ENDE)]},
 "JoghurtBombe": {"D": [s(0.05, 2.25, 4), s(2.8, 3.95, 7), s(5.4, 7.25, 13), s(0.05, 0.75, 14, crop=NAH), s(7.8, 8.7, 16), s(1.0, 2.2, 17, crop=NAH), s(15.7, 16.9, zeit=Z["JoghurtBombe"]), s(20.6, 23.2, ENDE)]},
 "SchokoHaselnussCreme": {"D": [s(0.05, 1.9, 1), s(10.3, 11.4, 4), s(2.8, 4.2, 8), s(5.55, 7.2, 11), s(7.7, 8.6, 14), s(17.2, 18.6, 17), s(12.9, 14.2, zeit=Z["SchokoHaselnussCreme"]), s(21.2, 23.8, ENDE)]},
 "RavioliLasagne": {"D": [s(0.05, 2.2, 3), s(12.6, 13.7, 5), s(2.85, 3.8, 9), s(0.9, 2.3, 11, crop=NAH), s(5.6, 6.6, 13), s(8.5, 9.2, 14), s(10.2, 11.8, 17), s(12.9, 14.2, zeit=Z["RavioliLasagne"], crop=NAH), s(21.2, 23.8, ENDE)]},
 "TeriyakiHaehnchen": {"D": [s(0.05, 1.3, 2), s(15.3, 16.9, 6), s(8.9, 10.0, 8), s(2.85, 4.6, 12), s(5.5, 6.5, 13), s(0.1, 1.3, 14, crop=NAH), s(10.4, 11.8, 17), s(17.0, 18.3, zeit=Z["TeriyakiHaehnchen"]), s(21.3, 23.9, ENDE)]},
 "HaehnchenPastete": {"D": [s(10.35, 11.7, 4), s(17.1, 18.5, 6), s(3.15, 4.2, 8), s(5.4, 6.5, 10), s(8.0, 9.3, 12), s(0.05, 1.0, 14), s(1.0, 2.25, 17, crop=NAH), s(15.5, 16.9, zeit=Z["HaehnchenPastete"]), s(20.4, 23.0, ENDE)]},
 "RiesenCookie": {"D": [s(7.55, 9.75, 7), s(3.7, 4.85, 11), s(5.9, 6.85, 15), s(1.2, 1.8, 16), s(8.6, 10.0, 19, crop=NAH), s(10.4, 11.5, zeit=Z["RiesenCookie"]), s(15.7, 18.3, ENDE)]},
 "QuarkZopf": {"D": [s(0.05, 2.25, 5), s(2.8, 3.9, 8), s(5.35, 6.2, 10), s(0.05, 0.75, 11, crop=NAH), s(1.5, 2.1, 12), s(7.55, 8.3, 14), s(10.2, 11.8, 17), s(13.1, 14.1, zeit=Z["QuarkZopf"]), s(20.9, 23.5, ENDE)]},
 "PulledChickenBroetchen": {"D": [s(12.6, 13.8, 2), s(17.0, 18.2, 4), s(2.7, 4.2, 8), s(0.05, 0.95, 9), s(1.35, 2.3, 11, crop=NAH), s(5.6, 6.8, 15), s(7.9, 8.75, 17), s(10.2, 11.4, 19), s(15.6, 16.9, zeit=Z["PulledChickenBroetchen"]), s(21.4, 24.0, ENDE)]},
 "PfefferRahmMedaillons": {"D": [s(0.05, 2.25, 3), s(15.4, 16.6, 6), s(2.8, 4.3, 11), s(5.4, 6.8, 14), s(0.1, 1.4, 18, crop=NAH), s(10.7, 12.0, 20, crop=NAH), s(17.0, 18.4, zeit=Z["PfefferRahmMedaillons"]), s(21.6, 24.2, ENDE)]},
}
ERST = {"ApfelZimtWaffeln": {"D": "Zimt-Äpfel fallen auf die Waffeln"}, "JoghurtBombe": {"D": "Beerensoße läuft über die Joghurt-Bombe"}, "SchokoHaselnussCreme": {"D": "Schoko-Creme fließt in die Schale"}, "RavioliLasagne": {"D": "Hack-Soße fließt auf die Ravioli"}, "TeriyakiHaehnchen": {"D": "Teriyaki-Soße fließt auf das Hähnchen"},
        "HaehnchenPastete": {"D": "Löffel bricht die Blätterteig-Kruste auf"}, "RiesenCookie": {"D": "Schokolade läuft auf den Cookie"}, "QuarkZopf": {"D": "Zopf geht im Ofen auf"}, "PulledChickenBroetchen": {"D": "Brötchen mit langen Käsefäden"}, "PfefferRahmMedaillons": {"D": "Pfeffer-Rahmsoße fließt auf die Medaillons"}}
ROH2 = {n: f"trjan/roh/{n}_N1.mp4" for n in P}
def jobs(namen=None):
    T = json.load(open(HIER + "/trj14_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j14",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj14_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
