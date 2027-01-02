# -*- coding: utf-8 -*-
# Schnittpläne J18 (Do 21.1.2027). Aufbau wie plan_j17.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_j18.py)
Z = {"RindBrokkoli": 10.3, "TomatenTarte": 9.5, "ZucchiniPuffer": 8.85, "HaehnchenLauchPfanne": 9.65, "PellkartoffelnQuark": 9.55, "PistazienSchnitten": 10.6, "KnusperSchnitten": 10.25, "HeidelbeerSchnitten": 9.1, "Gugelhupf": 8.6, "AnanasKokosKuchen": 9.85}
P = {
 "RindBrokkoli": {"D": [s(0.05, 2.2, 4), s(15.55, 17.5, 9), s(0.6, 2.0, 13, crop=NAH), s(3.05, 4.3, 15), s(5.5, 6.4, 17), s(10.7, 12.05, 19, crop=NAH), s(8.2, 9.6, zeit=Z["RindBrokkoli"]), s(21.0, 23.6, ENDE)]},
 "TomatenTarte": {"D": [s(0.3, 2.3, 2), s(15.8, 17.3, 5), s(2.9, 4.5, 9), s(5.5, 6.8, 11), s(1.35, 2.3, 13, crop=NAH), s(7.8, 9.5, 16), s(17.4, 18.8, zeit=Z["TomatenTarte"]), s(21.6, 24.2, ENDE)]},
 "ZucchiniPuffer": {"D": [s(0.05, 1.3, 2), s(15.6, 17.0, 6), s(2.85, 4.1, 9), s(5.6, 6.6, 11), s(8.6, 9.9, 14), s(10.95, 12.15, 16), s(17.2, 18.6, zeit=Z["ZucchiniPuffer"]), s(21.8, 24.4, ENDE)]},
 "HaehnchenLauchPfanne": {"D": [s(0.05, 1.4, 2), s(16.3, 17.8, 6), s(5.15, 5.75, 9), s(0.2, 2.3, 14, crop=NAH), s(2.6, 3.6, 17), s(8.0, 9.4, 19), s(10.4, 11.8, zeit=Z["HaehnchenLauchPfanne"]), s(21.1, 23.7, ENDE)]},
 "PellkartoffelnQuark": {"D": [s(0.35, 1.6, 3), s(12.6, 13.8, 7), s(2.8, 4.2, 11), s(5.4, 6.5, 13), s(8.6, 9.6, 15), s(10.75, 12.1, 19), s(16.5, 18.0, zeit=Z["PellkartoffelnQuark"]), s(21.2, 23.8, ENDE)]},
 "PistazienSchnitten": {"D": [s(0.3, 2.1, 3), s(10.3, 11.5, 6), s(5.3, 7.0, 10), s(2.8, 4.2, 14), s(0.5, 1.8, 17, crop=NAH), s(7.95, 9.25, 19), s(10.4, 11.5, zeit=Z["PistazienSchnitten"], crop=NAH), s(12.55, 14.85, ENDE)]},
 "KnusperSchnitten": {"D": [s(0.05, 2.1, 5), s(15.5, 17.0, 8), s(2.9, 4.3, 12), s(0.6, 1.7, 14, crop=NAH), s(5.7, 6.9, 16), s(8.9, 10.1, 19), s(17.2, 18.4, zeit=Z["KnusperSchnitten"]), s(21.8, 24.0, ENDE)]},
 "HeidelbeerSchnitten": {"D": [s(0.05, 1.9, 3), s(15.3, 16.6, 7), s(2.8, 3.9, 11), s(6.2, 7.1, 12), s(7.8, 9.0, 14), s(0.4, 2.25, 19, crop=NAH), s(17.0, 17.9, zeit=Z["HeidelbeerSchnitten"]), s(21.6, 24.2, ENDE)]},
 "Gugelhupf": {"D": [s(0.05, 1.6, 2), s(15.7, 17.1, 5), s(2.85, 4.2, 9), s(5.4, 6.6, 13), s(8.6, 9.6, 15), s(0.4, 2.2, 18, crop=NAH), s(16.3, 17.2, zeit=Z["Gugelhupf"], crop=NAH), s(17.2, 19.8, ENDE)]},
 "AnanasKokosKuchen": {"D": [s(0.05, 1.8, 3), s(16.0, 17.4, 7), s(2.8, 3.4, 9), s(3.75, 4.4, 11), s(6.0, 7.1, 12), s(0.5, 1.9, 15, crop=NAH), s(8.1, 9.5, 18), s(17.6, 18.8, zeit=Z["AnanasKokosKuchen"]), s(21.5, 24.1, ENDE)]},
}
ERST = {"RindBrokkoli": {"D": "Dunkle Soße fließt auf das Fleisch"}, "TomatenTarte": {"D": "Tarte geht im Ofen auf"}, "ZucchiniPuffer": {"D": "Zucchini-Teig fließt in die Pfanne"}, "HaehnchenLauchPfanne": {"D": "Senf-Rahm fließt auf das Hähnchen"}, "PellkartoffelnQuark": {"D": "Kräuterquark fällt auf die Kartoffeln"},
        "PistazienSchnitten": {"D": "Schokolade fließt auf die Pistazien-Creme"}, "KnusperSchnitten": {"D": "Milchcreme fließt auf den Puffreis"}, "HeidelbeerSchnitten": {"D": "Heidelbeeren fließen auf die Creme"}, "Gugelhupf": {"D": "Schokolade läuft über den Gugelhupf"}, "AnanasKokosKuchen": {"D": "Weißer Guss fließt auf den Kuchen"}}
ROH2 = {n: f"trjan/roh/{n}_{'N3' if n == 'AnanasKokosKuchen' else 'N2' if n in ('TomatenTarte', 'KnusperSchnitten', 'HeidelbeerSchnitten') else 'N1'}.mp4" for n in P}
ROH3 = {}      # drittes Rohvideo, Zeiten + 30,0
def jobs(namen=None):
    T = json.load(open(HIER + "/trj18_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []) if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j18",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj18_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
