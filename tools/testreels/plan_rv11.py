# -*- coding: utf-8 -*-
# Schnittpläne neue Februar-Reels V11 = Sa 13.2.–Di 16.2. (Facebook + fitmitkevclips). Aufbau wie plan_j28.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0, im dritten + 30,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_v11.py)
LU = [0.10, 0.10, 1.0, 1.0]        # linken und oberen Rand wegschneiden
O25 = [0.13, 0.26, 0.87, 1.0]      # oberes Viertel wegschneiden
RE = [0.0, 0.06, 0.88, 0.94]        # rechten Rand wegschneiden (Finger)
O35 = [0.17, 0.34, 0.83, 1.0]      # oberes Drittel wegschneiden
Z = {'KnoedelAuflauf': 10.3, 'ErdbeerHerzTorte': 9.6, 'GnocchiPizza': 11.0, 'ApfelRosen': 11.1, 'HerzwaffelnSchoko': 10.9, 'SchnitzelAuflauf': 11.1, 'HaehnchenMaisAuflauf': 11.5, 'MohnkuchenBowl': 9.7, 'BologneseTaschen': 9.7, 'WrapLasagne': 11.6, 'Prasselkuchen': 9.9, 'LaugenstangenUeberbacken': 10.0}
# Wort-Nummern siehe Sprechertexte in rt_v11_texte.json
P = {
 "KnoedelAuflauf": {"D": [s(15.05, 17.3, 6), s(2.8, 4.8, 10), s(5.52, 6.88, 12), s(0.3, 2.2, 16), s(8.63, 9.91, 18), s(10.55, 11.83, 20), s(13.0, 14.9, zeit=Z["KnoedelAuflauf"]), s(21.13, 24.34, ENDE)]},
 "ErdbeerHerzTorte": {"D": [s(0.05, 2.3, 4), s(2.94, 4.55, 7), s(5.61, 7.2, 11), s(8.18, 9.1, 12), s(10.48, 11.98, 14), s(13.02, 14.38, 16), s(0.6, 2.07, 18, crop=NAH), s(33.67, 35.57, zeit=Z["ErdbeerHerzTorte"]), s(22.3, 24.9, ENDE)]},
 "GnocchiPizza": {"D": [s(15.3, 17.6, 4), s(3.0, 4.8, 8), s(0.3, 2.3, 10), s(5.45, 6.56, 12), s(7.61, 9.28, 14), s(10.5, 11.92, 16), s(12.8, 14.9, zeit=Z["GnocchiPizza"]), s(20.98, 24.17, ENDE)]},
 "ApfelRosen": {"D": [s(15.05, 17.3, 4), s(3.3, 4.9, 7), s(5.55, 7.4, 11), s(7.8, 10.3, 17), s(0.05, 2.3, 20), s(12.55, 14.9, zeit=Z["ApfelRosen"]), s(20.31, 23.51, ENDE)]},
 "HerzwaffelnSchoko": {"D": [s(0.05, 2.3, 3), s(2.8, 3.9, 6), s(5.11, 6.5, 8), s(7.86, 9.22, 10), s(0.4, 2.2, 13, crop=NAH), s(10.42, 11.88, 15), s(12.35, 14.85, zeit=Z["HerzwaffelnSchoko"]), s(18.8, 20.8, ENDE)]},
 "SchnitzelAuflauf": {"D": [s(15.05, 17.3, 4), s(2.88, 4.66, 8), s(5.5, 6.92, 10), s(0.1, 2.2, 12), s(7.93, 9.57, 14), s(10.39, 12.14, 16), s(12.8, 14.8, zeit=Z["SchnitzelAuflauf"]), s(20.44, 23.73, ENDE)]},
 "HaehnchenMaisAuflauf": {"D": [s(15.05, 17.3, 5), s(2.91, 4.79, 9), s(5.7, 7.5, 11), s(7.8, 10.0, 14), s(0.32, 1.79, 16), s(10.96, 12.21, 18), s(12.97, 14.49, 20), s(17.3, 19.6, zeit=Z["HaehnchenMaisAuflauf"]), s(20.96, 24.21, ENDE)]},
 "MohnkuchenBowl": {"D": [s(0.05, 2.2, 4), s(2.9, 4.6, 8, crop=O25), s(5.05, 6.5, 10), s(7.89, 9.26, 12), s(0.4, 1.92, 14, crop=NAH), s(10.55, 12.0, 16), s(12.6, 14.85, zeit=Z["MohnkuchenBowl"]), s(15.05, 17.3, ENDE)]},
 "BologneseTaschen": {"D": [s(15.05, 17.3, 3), s(2.94, 4.55, 6), s(6.25, 7.4, 10), s(7.77, 9.28, 12, crop=O35), s(10.05, 12.0, 15), s(0.05, 1.0, 17), s(12.49, 14.63, zeit=Z["BologneseTaschen"]), s(20.27, 23.59, ENDE)]},
 "WrapLasagne": {"D": [s(15.05, 17.3, 3), s(3.0, 4.8, 6), s(5.26, 6.9, 8), s(0.21, 1.9, 12), s(7.96, 9.4, 14), s(11.0, 12.6, 17), s(13.04, 14.35, 19), s(17.3, 19.7, zeit=Z["WrapLasagne"]), s(21.05, 24.5, ENDE)]},
 "Prasselkuchen": {"D": [s(15.05, 16.5, zeit=1.5), s(16.85, 17.5, 3, crop=NAH), s(2.8, 4.8, 7), s(5.37, 7.07, 10), s(7.76, 9.4, 12), s(10.51, 11.34, 13), s(0.1, 2.2, 16), s(12.8, 14.8, zeit=Z["Prasselkuchen"]), s(20.29, 23.56, ENDE)]},
 "LaugenstangenUeberbacken": {"D": [s(15.05, 17.3, 3), s(1.0, 2.4, 7), s(3.17, 4.5, 9), s(5.58, 7.08, 11), s(7.97, 9.48, 13), s(1.32, 2.13, 14, crop=NAH), s(10.5, 12.2, 17), s(12.6, 14.8, zeit=Z["LaugenstangenUeberbacken"]), s(20.66, 23.93, ENDE)]},
}
ERST = {"KnoedelAuflauf": {"D": "Knödel-Auflauf mit Käsefäden wird angehoben"}, "ErdbeerHerzTorte": {"D": "Roter Guss läuft über das Erdbeer-Herz"}, "GnocchiPizza": {"D": "Ein Stück Gnocchi-Pizza mit langen Käsefäden"}, "ApfelRosen": {"D": "Eine Apfelrose wird angehoben"}, "HerzwaffelnSchoko": {"D": "Schokoteig läuft ins Herz-Waffeleisen"}, "SchnitzelAuflauf": {"D": "Schnitzel mit langen Käsefäden wird angehoben"}, "HaehnchenMaisAuflauf": {"D": "Hähnchen-Mais-Auflauf mit Käsefäden"}, "MohnkuchenBowl": {"D": "Heiße Kirschen laufen auf den Mohngrieß"}, "BologneseTaschen": {"D": "Eine goldbraune Tasche wird angehoben"}, "WrapLasagne": {"D": "Ein Stück Wrap-Lasagne mit Käsefäden"}, "Prasselkuchen": {"D": "Ein Stück Prasselkuchen wird angehoben"}, "LaugenstangenUeberbacken": {"D": "Überbackene Laugenstange mit Käsefäden"}}
ORD = lambda n: "rjan/roh/" if n in ("Prasselkuchen",) else "rfeb/roh/"
ROH2 = {n: f"{ORD(n)}{n}_{'N2' if n == 'HerzwaffelnSchoko' else 'N1'}.mp4" for n in P}
ROH3 = {"ErdbeerHerzTorte": "rfeb/roh/ErdbeerHerzTorte_N2.mp4"}
def jobs(namen=None):
    T = json.load(open(HIER + "/rt_v11_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": [HF + f"{ORD(n)}{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []), "voice": None, "text": T[n]["sprecher"], "ziel": "rjan/v11",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/rt_v11_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
