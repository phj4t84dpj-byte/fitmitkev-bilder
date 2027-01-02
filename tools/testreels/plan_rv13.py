# -*- coding: utf-8 -*-
# Schnittpläne neue Februar-Reels V13 = So 21.2.–Mi 24.2. (Facebook + fitmitkevclips). Aufbau wie plan_j28.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0, im dritten + 30,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_v13.py)
LU = [0.10, 0.10, 1.0, 1.0]        # linken und oberen Rand wegschneiden
O25 = [0.13, 0.26, 0.87, 1.0]      # oberes Viertel wegschneiden
RE = [0.0, 0.06, 0.88, 0.94]        # rechten Rand wegschneiden (Finger)
O35 = [0.17, 0.34, 0.83, 1.0]      # oberes Drittel wegschneiden
LO = [0.0, 0.0, 0.85, 0.85]        # rechts und unten wegschneiden
UNT = [0.13, 0.0, 0.87, 0.74]      # unteres Viertel wegschneiden
Z = {'BlumenkohlTaler': 10.6, 'MarzipanApfelkuchen': 10.6, 'CordonBleuNudeln': 10.1, 'ToastLasagne': 10.5, 'BananenbrotBowl': 11.0, 'HackrolleSpinat': 10.2, 'KartoffelKaeseKuchen': 9.9, 'TopfenStrudel': 10.8, 'HackbaellchenNudelauflauf': 10.9, 'ApfelkuchenBowl': 10.6, 'SchokoBananenWaffeln': 11.0, 'KartoffelLasagne': 11.4}
# Wort-Nummern siehe Sprechertexte in rt_v13_texte.json
P = {
 "BlumenkohlTaler": {"D": [s(0.05, 2.3, 4), s(2.8, 4.9, 8), s(5.72, 6.91, 10), s(7.85, 9.8, 12), s(10.7, 12.03, 14), s(1.2, 2.4, 16, crop=NAH), s(12.55, 14.9, zeit=Z["BlumenkohlTaler"]), s(20.63, 23.82, ENDE)]},
 "MarzipanApfelkuchen": {"D": [s(0.05, 2.3, 3), s(3.0, 4.8, 7), s(5.47, 6.89, 9), s(7.86, 9.33, 11), s(10.18, 11.76, 13), s(1.4, 2.22, 14, crop=NAH), s(12.3, 14.6, zeit=Z["MarzipanApfelkuchen"]), s(18.05, 20.8, ENDE)]},
 "CordonBleuNudeln": {"D": [s(15.3, 17.5, 4), s(3.05, 4.9, 7), s(0.33, 1.78, 9), s(7.92, 9.37, 11), s(11.3, 12.3, 13), s(13.3, 14.9, 16), s(17.6, 19.9, zeit=Z["CordonBleuNudeln"]), s(21.09, 24.36, ENDE)]},
 "ToastLasagne": {"D": [s(15.3, 17.5, 4), s(2.97, 4.58, 7), s(0.36, 2.19, 11), s(5.17, 6.78, 15), s(7.7, 9.1, 16, crop=UNT), s(10.56, 11.81, 18), s(12.87, 14.31, 20), s(17.66, 19.8, zeit=Z["ToastLasagne"]), s(20.75, 24.07, ENDE)]},
 "BananenbrotBowl": {"D": [s(0.05, 2.3, 3), s(2.8, 4.8, 6), s(5.38, 6.79, 8), s(8.01, 8.9, 9), s(10.3, 12.3, 12), s(13.08, 13.91, 13), s(0.3, 2.2, 16, crop=NAH), s(15.5, 17.8, zeit=Z["BananenbrotBowl"], crop=NAH), s(20.59, 23.9, ENDE)]},
 "HackrolleSpinat": {"D": [s(20.05, 22.3, 5), s(3.13, 4.4, 8), s(5.59, 7.22, 10), s(7.9, 9.45, 12), s(10.3, 12.1, 15), s(0.36, 1.83, 17), s(16.47, 18.65, zeit=Z["HackrolleSpinat"]), s(22.4, 24.9, ENDE)]},
 "KartoffelKaeseKuchen": {"D": [s(15.05, 17.3, 4), s(5.75, 7.4, 8), s(7.82, 9.68, 12), s(0.31, 1.81, 13), s(10.7, 12.1, 15), s(12.85, 14.25, 17), s(17.55, 19.63, zeit=Z["KartoffelKaeseKuchen"]), s(20.76, 24.04, ENDE)]},
 "TopfenStrudel": {"D": [s(15.05, 17.3, 4), s(2.99, 4.74, 8), s(5.3, 6.3, 10), s(8.3, 10.0, 14), s(10.3, 12.3, 17), s(0.43, 1.2, 18), s(12.6, 14.9, zeit=Z["TopfenStrudel"]), s(20.59, 23.91, ENDE)]},
 "HackbaellchenNudelauflauf": {"D": [s(15.05, 17.3, 3), s(3.1, 4.49, 6), s(5.55, 7.3, 10), s(0.13, 2.16, 12), s(8.08, 9.78, 14), s(10.88, 11.69, 15), s(12.8, 14.9, 18), s(17.62, 19.48, zeit=Z["HackbaellchenNudelauflauf"]), s(21.27, 24.48, ENDE)]},
 "ApfelkuchenBowl": {"D": [s(0.3, 2.4, 4), s(2.6, 4.5, 8), s(5.18, 6.76, 10), s(7.55, 9.5, 14), s(0.68, 1.96, 16, crop=NAH), s(10.05, 12.0, 19), s(12.55, 14.9, zeit=Z["ApfelkuchenBowl"]), s(15.6, 18.88, ENDE)]},
 "SchokoBananenWaffeln": {"D": [s(0.05, 2.3, 3), s(2.93, 4.57, 6), s(5.36, 7.19, 8), s(7.94, 9.74, 11), s(10.66, 12.09, 13), s(0.3, 2.2, 16, crop=NAH), s(12.55, 14.9, zeit=Z["SchokoBananenWaffeln"]), s(16.45, 19.73, ENDE)]},
 "KartoffelLasagne": {"D": [s(15.05, 17.3, 4, crop=LO), s(2.93, 4.65, 7), s(5.34, 6.95, 10), s(7.74, 9.35, 13), s(0.52, 1.99, 15), s(10.37, 11.7, 17), s(12.9, 14.26, 19), s(17.4, 19.9, zeit=Z["KartoffelLasagne"], crop=LO), s(20.75, 24.07, ENDE)]},
}
ERST = {"BlumenkohlTaler": {"D": "Blumenkohl-Taler werden im Ofen goldbraun"}, "MarzipanApfelkuchen": {"D": "Apfelkuchen geht im Ofen auf"}, "CordonBleuNudeln": {"D": "Nudeln mit langen Käsefäden"}, "ToastLasagne": {"D": "Ein Stück Toast-Lasagne mit Käsefäden"}, "BananenbrotBowl": {"D": "Mandelmus läuft über das warme Bananenbrot"}, "HackrolleSpinat": {"D": "Anschnitt der Hackrolle mit Spinat und Feta"}, "KartoffelKaeseKuchen": {"D": "Ein Stück Kartoffelkuchen wird angehoben"}, "TopfenStrudel": {"D": "Ein Stück Topfenstrudel wird angehoben"}, "HackbaellchenNudelauflauf": {"D": "Nudelauflauf mit Hackbällchen und Käsefäden"}, "ApfelkuchenBowl": {"D": "Heiße Zimtäpfel fallen auf den Quark"}, "SchokoBananenWaffeln": {"D": "Schokosoße läuft über die Waffeln"}, "KartoffelLasagne": {"D": "Ein Stück Kartoffel-Lasagne mit Käsefäden"}}
ORD = lambda n: "rfeb/roh/"
ROH2 = {n: f"{ORD(n)}{n}_{'N2' if n == 'MarzipanApfelkuchen' else 'N1'}.mp4" for n in P}
ROH3 = {}
def jobs(namen=None):
    T = json.load(open(HIER + "/rt_v13_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": [HF + f"{ORD(n)}{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []), "voice": None, "text": T[n]["sprecher"], "ziel": "rjan/v13",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/rt_v13_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
