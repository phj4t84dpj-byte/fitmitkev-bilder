# -*- coding: utf-8 -*-
# Schnittpläne J21 (So 24.1.2027). Aufbau wie plan_j20.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0.
import json, sys, os
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
HIER = os.path.dirname(os.path.abspath(__file__))
def s(a, b, bis=None, halt="ganz", crop=None, d=None, zeit=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("d", d), ("zeit", zeit), ("halt", halt), ("crop", crop)):
        if v is not None: p[k] = v
    return p
ENDE = "ende"
LINKS = [0.14, 0.14, 1.0, 1.0]     # Fingerspitzen oben links wegschneiden
NAH = [0.10, 0.16, 0.90, 0.96]      # zweite Verwendung einer Szene, näher heran
# Sekunde, in der die vorletzte Szene endet (aus zeiten_j21.py)
Z = {"KuerbisPasta": 10.0, "PastaMuscheln": 10.7, "BruschettaUeberbacken": 9.9, "OfenCamembert": 10.1, "FalafelOfen": 10.2, "GriessFlammeri": 10.0, "PfirsichMelbaSchnitten": 9.7, "KeksCremeSchnitten": 9.9, "SchokoHimbeerTarte": 9.9, "ZimtschneckenKuchen": 8.9}
P = {
 "KuerbisPasta": {"D": [s(0.05, 1.9, 2), s(15.5, 17.0, 6), s(2.8, 4.2, 9), s(5.3, 6.8, 12), s(0.5, 2.1, 16, crop=NAH), s(7.9, 9.0, 18), s(12.9, 14.4, 20), s(10.4, 11.9, zeit=Z["KuerbisPasta"]), s(21.0, 23.6, ENDE)]},
 "PastaMuscheln": {"D": [s(0.3, 2.2, 2), s(15.5, 17.0, 5), s(5.3, 6.7, 8), s(2.8, 4.5, 12), s(7.9, 9.0, 14), s(1.1, 2.1, 16, crop=NAH), s(12.9, 14.4, 18), s(10.4, 11.7, zeit=Z["PastaMuscheln"]), s(21.2, 23.8, ENDE)]},
 "BruschettaUeberbacken": {"D": [s(15.05, 16.7, 2), s(12.9, 14.0, 3, crop=NAH), s(3.3, 4.8, 7), s(5.3, 6.7, 10), s(7.9, 9.3, 12), s(1.1, 2.3, 15, crop=NAH), s(20.3, 22.0, 18), s(17.2, 18.5, zeit=Z["BruschettaUeberbacken"]), s(22.1, 24.7, ENDE)]},
 "OfenCamembert": {"D": [s(15.05, 16.9, 4), s(7.9, 9.2, 7), s(5.3, 6.8, 10), s(3.4, 4.7, 14), s(0.05, 1.5, 16), s(13.3, 14.8, 20), s(10.4, 11.8, zeit=Z["OfenCamembert"]), s(17.2, 19.8, ENDE)]},
 "FalafelOfen": {"D": [s(0.05, 1.5, 4), s(21.4, 22.5, 6), s(2.9, 4.7, 10), s(5.3, 6.6, 14), s(8.35, 9.2, 15), s(10.75, 11.95, 17, crop=LINKS), s(15.05, 16.5, 20), s(13.55, 14.3, zeit=Z["FalafelOfen"]), s(21.9, 24.7, ENDE)]},
 "GriessFlammeri": {"D": [s(15.55, 17.7, 4), s(10.6, 11.8, 7), s(2.8, 4.2, 11), s(5.3, 6.7, 14), s(7.9, 9.3, 16), s(0.05, 1.9, 19), s(12.9, 14.4, zeit=Z["GriessFlammeri"]), s(21.0, 23.6, ENDE)]},
 "PfirsichMelbaSchnitten": {"D": [s(0.05, 1.8, 2), s(15.1, 16.4, 5), s(3.1, 4.5, 9), s(5.8, 6.8, 10), s(7.9, 9.3, 12), s(10.2, 11.6, 14), s(0.4, 2.2, 17, crop=NAH), s(21.5, 22.7, zeit=Z["PfirsichMelbaSchnitten"]), s(16.9, 19.5, ENDE)]},
 "KeksCremeSchnitten": {"D": [s(0.05, 1.8, 3), s(15.5, 16.9, 6), s(2.9, 4.3, 10), s(5.3, 6.9, 14), s(0.4, 2.0, zeit=6.9, crop=NAH), s(7.9, 9.9, 20), s(21.6, 22.9, zeit=Z["KeksCremeSchnitten"]), s(17.0, 19.6, ENDE)]},
 "SchokoHimbeerTarte": {"D": [s(0.05, 1.8, zeit=1.5), s(15.2, 16.4, 5), s(2.9, 4.4, 9), s(5.3, 6.9, 13), s(0.4, 1.7, 14, crop=NAH), s(8.0, 9.5, 17, crop=LINKS), s(10.6, 11.7, 19), s(21.6, 22.9, zeit=Z["SchokoHimbeerTarte"]), s(16.8, 19.4, ENDE)]},
 "ZimtschneckenKuchen": {"D": [s(0.3, 1.9, 1), s(10.6, 11.9, 4), s(2.8, 4.2, 8), s(5.3, 6.5, 10), s(8.3, 9.3, 11), s(15.6, 16.7, 13), s(20.9, 22.3, 17), s(12.9, 14.2, zeit=Z["ZimtschneckenKuchen"], crop=NAH), s(22.4, 24.8, ENDE)]},
}
ERST = {"KuerbisPasta": {"D": "Kürbissoße fließt auf die Rigatoni"}, "PastaMuscheln": {"D": "Käse schmilzt im Ofen"}, "BruschettaUeberbacken": {"D": "Heber hebt eine Scheibe mit Käsefäden"}, "OfenCamembert": {"D": "Kartoffelspalte zieht Käsefäden"}, "FalafelOfen": {"D": "Joghurtsoße fließt auf die Falafel"},
        "GriessFlammeri": {"D": "Himbeersoße fließt auf den Grießpudding"}, "PfirsichMelbaSchnitten": {"D": "Himbeersoße fließt auf die Pfirsiche"}, "KeksCremeSchnitten": {"D": "Creme fließt auf den Keksboden"}, "SchokoHimbeerTarte": {"D": "Schokocreme fließt in den Keksboden"}, "ZimtschneckenKuchen": {"D": "Guss fließt auf den Kuchen"}}
ROH2 = {n: f"trjan/roh/{n}_N1.mp4" for n in P}
ROH3 = {}      # drittes Rohvideo, Zeiten + 30,0
def jobs(namen=None):
    T = json.load(open(HIER + "/trj21_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []) if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j21",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj21_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
