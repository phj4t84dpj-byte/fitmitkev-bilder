# -*- coding: utf-8 -*-
# Schnittpläne neue Januar-Reels V04 = Fr 15.1.–Di 19.1. (Facebook + fitmitkevclips). Aufbau wie plan_j28.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0, im dritten + 30,0.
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
OBEN = [0.09, 0.18, 0.91, 1.0]      # oberen Rand wegschneiden
# Sekunde, in der die vorletzte Szene endet (aus zeiten_v04.py)
LU = [0.10, 0.10, 1.0, 1.0]        # linken und oberen Rand wegschneiden
O25 = [0.13, 0.26, 0.87, 1.0]      # oberes Viertel wegschneiden
RE = [0.0, 0.06, 0.88, 0.94]        # rechten Rand wegschneiden (Finger)
Z = {'VanilleHimbeer': 10.9, 'NougatMousse': 10.7, 'MandarinenBowl': 10.7, 'Dampfnudeln': 10.3, 'HaehnchenHaube': 9.6, 'KirschSchuettkuchen': 10.0, 'DoenerNudelauflauf': 11.0, 'ZimtschneckenKuchen': 9.6, 'SchinkenPilzPizza': 10.7, 'HandbrotPilz': 10.3, 'HackSchnecken': 11.0, 'HimbeerBowl': 10.9}
# Wort-Nummern siehe Sprechertexte in rt_v04_texte.json
P = {
 "VanilleHimbeer": {"D": [s(0.05, 2.3, 6), s(2.9, 4.4, 9), s(5.6, 7.0, 11), s(7.9, 9.7, 14), s(10.4, 12.0, 17), s(0.3, 1.9, 18, crop=NAH), s(12.6, 14.6, zeit=Z["VanilleHimbeer"]), s(16.5, 19.8, ENDE)]},
 "NougatMousse": {"D": [s(15.05, 17.35, 4), s(3.0, 4.6, 6), s(0.3, 2.0, 10), s(5.6, 7.0, 12), s(7.9, 10.0, 17), s(11.05, 12.05, zeit=9.2), s(17.4, 19.5, zeit=Z["NougatMousse"]), s(20.8, 24.7, ENDE)]},
 "MandarinenBowl": {"D": [s(15.05, 17.0, 1), s(20.05, 21.3, 4), s(3.3, 4.1, 6), s(5.6, 7.0, 10), s(8.1, 9.7, 14), s(0.5, 2.1, 16), s(10.4, 12.2, 19), s(17.3, 19.5, zeit=Z["MandarinenBowl"]), s(21.4, 24.7, ENDE)]},
 "Dampfnudeln": {"D": [s(0.05, 2.3, 4), s(2.9, 4.6, 8), s(5.6, 6.75, 12), s(8.2, 9.7, 14), s(10.1, 12.1, 17), s(0.3, 1.8, 18, crop=NAH), s(12.6, 14.7, zeit=Z["Dampfnudeln"]), s(21.6, 24.8, ENDE)]},
 "HaehnchenHaube": {"D": [s(15.05, 17.2, 6), s(3.1, 4.7, 10), s(7.9, 9.7, 13), s(10.6, 11.5, 15), s(0.3, 1.7, 17), s(13.2, 14.6, 19), s(17.5, 19.4, zeit=Z["HaehnchenHaube"]), s(21.0, 24.6, ENDE)]},
 "KirschSchuettkuchen": {"D": [s(15.05, 17.0, 4), s(0.05, 2.05, 8), s(5.6, 7.1, 10), s(7.9, 9.9, 13), s(10.9, 12.15, 15), s(12.8, 14.7, 17), s(17.4, 19.4, zeit=Z["KirschSchuettkuchen"]), s(20.9, 24.6, ENDE)]},
 "DoenerNudelauflauf": {"D": [s(15.05, 17.5, 4), s(2.8, 4.1, 6), s(5.4, 7.0, 10), s(7.9, 9.5, 12), s(10.4, 12.0, 14), s(13.4, 14.6, 16), s(0.3, 2.2, 18), s(17.7, 19.5, zeit=Z["DoenerNudelauflauf"]), s(20.5, 24.6, ENDE)]},
 "ZimtschneckenKuchen": {"D": [s(10.05, 12.3, 4), s(3.0, 4.6, 8), s(5.6, 7.2, 12), s(8.05, 8.85, 13, crop=RE), s(10.3, 12.3, 16, crop=NAH), s(12.6, 13.55, 18), s(0.05, 2.25, zeit=Z["ZimtschneckenKuchen"]), s(15.1, 18.5, ENDE)]},
 "SchinkenPilzPizza": {"D": [s(15.05, 17.0, 5), s(0.3, 2.2, 9), s(3.2, 4.25, 10), s(5.6, 6.6, 12), s(7.8, 9.4, 14), s(10.9, 12.2, 16), s(12.9, 14.7, 18), s(17.3, 19.7, zeit=Z["SchinkenPilzPizza"]), s(22.3, 24.8, ENDE)]},
 "HandbrotPilz": {"D": [s(15.05, 17.0, 4), s(3.3, 4.8, 6), s(7.8, 9.7, 12), s(10.5, 12.1, 14), s(12.6, 14.7, 18), s(17.3, 19.7, zeit=Z["HandbrotPilz"]), s(20.9, 24.6, ENDE)]},
 "HackSchnecken": {"D": [s(15.05, 17.0, 4), s(3.3, 5.0, 8), s(5.6, 7.4, 11), s(7.8, 9.7, 14), s(10.3, 12.2, 17), s(1.0, 2.45, 19), s(13.0, 14.6, zeit=Z["HackSchnecken"]), s(20.5, 24.6, ENDE)]},
 "HimbeerBowl": {"D": [s(15.05, 17.2, 3), s(20.05, 21.3, 6), s(3.0, 3.8, 8), s(5.3, 6.8, 12), s(10.7, 12.05, 14), s(13.4, 14.65, 16), s(0.05, 2.2, 19), s(17.4, 19.6, zeit=Z["HimbeerBowl"]), s(21.4, 24.7, ENDE)]},
}
ERST = {"VanilleHimbeer": {"D": "Der rote Himbeerspiegel läuft über die Torte"}, "NougatMousse": {"D": "Ein Löffel luftige Nougat-Mousse"}, "MandarinenBowl": {"D": "Ein Löffel Käsekuchen mit Mandarinen"}, "Dampfnudeln": {"D": "Vanillesoße fließt über die Dampfnudeln"}, "HaehnchenHaube": {"D": "Ein Löffel Auflauf mit Knusperhaube"}, "KirschSchuettkuchen": {"D": "Ein Löffel warmer Kirschkuchen"}, "DoenerNudelauflauf": {"D": "Ein Löffel Döner-Nudelauflauf mit Käsefäden"}, "ZimtschneckenKuchen": {"D": "Die Zimtspirale wird auf den Teig gegossen"}, "SchinkenPilzPizza": {"D": "Ein Stück Pizza wird vom Blech gehoben"}, "HandbrotPilz": {"D": "Eine Scheibe mit langen Käsefäden"}, "HackSchnecken": {"D": "Eine Hackschnecke mit Käsefäden auf dem Heber"}, "HimbeerBowl": {"D": "Ein Löffel Käsekuchen mit Himbeersoße"}}
ROH2 = {n: f"rjan/roh/{n}_N1.mp4" for n in P}
ROH2.update({"MandarinenBowl": "rjan/roh/MandarinenBowl_N2.mp4", "HimbeerBowl": "rjan/roh/HimbeerBowl_N2.mp4", "ZimtschneckenKuchen": "rjan/roh/ZimtschneckenKuchen_N3.mp4"})
ROH3 = {}
def jobs(namen=None):
    T = json.load(open(HIER + "/rt_v04_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": [HF + f"rjan/roh/{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []), "voice": None, "text": T[n]["sprecher"], "ziel": "rjan/v04",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/rt_v04_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
