# -*- coding: utf-8 -*-
# Schnittpläne J22 (Mo 25.1.2027). Aufbau wie plan_j21.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_j22.py)
ECKE = [0.0, 0.18, 0.82, 1.0]      # Fingerspitzen oben rechts wegschneiden
LINKS = [0.14, 0.14, 1.0, 1.0]     # Fingerspitzen am linken Rand wegschneiden
Z = {"CheeseburgerPasta": 9.9, "HaehnchenBrokkoliReis": 9.6, "PadThai": 9.3, "OfenAubergine": 9.5, "KoefteTomatensosse": 10.8, "KartoffelLauchPfanne": 8.7, "SoleroSchnitten": 9.5, "Schneewittchenkuchen": 10.0, "ApfelZimtPorridge": 9.4, "BananenSplitSchnitten": 10.1}
P = {
 "CheeseburgerPasta": {"D": [s(0.25, 2.2, 3), s(15.55, 16.95, 6), s(2.8, 4.0, 9), s(5.3, 6.8, 11), s(0.6, 2.2, 15, crop=NAH), s(13.05, 14.5, 18), s(10.5, 11.8, zeit=Z["CheeseburgerPasta"]), s(21.1, 23.7, ENDE)]},
 "HaehnchenBrokkoliReis": {"D": [s(0.05, 2.2, 4), s(15.3, 16.6, 6), s(3.6, 5.0, 10), s(5.8, 7.0, 12), s(7.75, 8.7, 16, crop=ECKE), s(0.3, 1.8, 18, crop=NAH), s(13.5, 14.7, zeit=Z["HaehnchenBrokkoliReis"], crop=ECKE), s(20.7, 23.4, ENDE)]},
 "PadThai": {"D": [s(0.05, 1.8, 3), s(15.1, 16.4, 6), s(5.3, 6.9, 10), s(0.3, 1.5, 12, crop=NAH), s(7.8, 9.0, 14), s(13.0, 14.5, 17, crop=LINKS), s(10.9, 12.3, zeit=Z["PadThai"]), s(21.3, 24.0, ENDE)]},
 "OfenAubergine": {"D": [s(0.05, 1.9, 3), s(2.9, 4.5, 6), s(5.3, 6.8, 10), s(7.9, 9.1, 12), s(10.1, 11.2, 14), s(15.05, 16.7, 16), s(12.6, 14.0, zeit=Z["OfenAubergine"]), s(21.9, 24.6, ENDE)]},
 "KoefteTomatensosse": {"D": [s(0.05, 1.3, zeit=1.5), s(15.5, 17.0, 7), s(2.85, 4.15, 10, crop=[0.16, 0.20, 0.96, 1.0]), s(0.2, 1.7, 12, crop=NAH), s(5.3, 6.3, zeit=6.5), s(7.8, 9.0, 16), s(10.4, 11.5, 18), s(12.8, 13.8, 20, crop=NAH), s(17.0, 18.3, zeit=Z["KoefteTomatensosse"]), s(21.4, 24.1, ENDE)]},
 "KartoffelLauchPfanne": {"D": [s(0.05, 1.9, 3), s(3.5, 4.8, 7), s(5.3, 6.5, 9), s(0.5, 1.8, 11, crop=NAH), s(8.4, 9.6, 13), s(16.2, 17.7, 16), s(13.0, 14.5, zeit=Z["KartoffelLauchPfanne"]), s(21.2, 23.8, ENDE)]},
 "SoleroSchnitten": {"D": [s(0.05, 2.0, 3), s(10.4, 11.6, 6), s(2.8, 4.2, 10), s(5.3, 6.6, 12), s(7.8, 9.3, 16), s(0.3, 1.9, 18, crop=NAH), s(12.9, 14.3, zeit=Z["SoleroSchnitten"]), s(17.0, 19.6, ENDE)]},
 "Schneewittchenkuchen": {"D": [s(0.05, 1.9, 1), s(15.6, 16.9, 4), s(2.8, 4.0, 6), s(5.3, 6.5, 8), s(7.9, 9.1, 10), s(10.4, 11.3, 11), s(0.1, 2.3, 16, crop=NAH), s(21.7, 22.9, zeit=Z["Schneewittchenkuchen"]), s(17.0, 19.6, ENDE)]},
 "ApfelZimtPorridge": {"D": [s(16.05, 17.9, 4), s(20.4, 21.3, 5), s(2.9, 4.5, 9), s(5.3, 6.3, zeit=5.05), s(8.4, 9.3, 13, crop=NAH), s(0.05, 1.15, 14), s(12.9, 14.4, 17, crop=LINKS), s(1.2, 2.3, zeit=Z["ApfelZimtPorridge"], crop=NAH), s(22.0, 24.6, ENDE)]},
 "BananenSplitSchnitten": {"D": [s(0.3, 1.9, 1), s(15.5, 16.8, 4), s(2.9, 4.2, 8), s(5.3, 6.6, 10), s(0.5, 1.8, 12, crop=NAH), s(7.9, 9.2, 14), s(10.4, 12.0, 17), s(22.2, 23.4, zeit=Z["BananenSplitSchnitten"]), s(17.0, 19.7, ENDE)]},
}
ERST = {"CheeseburgerPasta": {"D": "Käsesoße fließt auf die Nudeln"}, "HaehnchenBrokkoliReis": {"D": "Käsesoße fließt in die Pfanne"}, "PadThai": {"D": "Soße fließt auf die Nudeln"}, "OfenAubergine": {"D": "Joghurtsoße fließt auf die Aubergine"}, "KoefteTomatensosse": {"D": "Tomatensoße fließt auf die Köfte"},
        "KartoffelLauchPfanne": {"D": "Soße fließt auf die Kartoffeln"}, "SoleroSchnitten": {"D": "Mango-Maracuja-Guss fließt auf die Creme"}, "Schneewittchenkuchen": {"D": "Schokolade fließt auf die Creme"}, "ApfelZimtPorridge": {"D": "Zimt-Äpfel gleiten auf den Porridge"}, "BananenSplitSchnitten": {"D": "Creme fließt auf die Bananen"}}
ROH2 = {n: f"trjan/roh/{n}_N1.mp4" for n in P}
ROH2["HaehnchenBrokkoliReis"] = "trjan/roh/HaehnchenBrokkoliReis_N2.mp4"
ROH3 = {}      # drittes Rohvideo, Zeiten + 30,0
def jobs(namen=None):
    T = json.load(open(HIER + "/trj22_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []) if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j22",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj22_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
