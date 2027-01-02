# -*- coding: utf-8 -*-
# Schnittpläne neue Februar-Reels V14 = Do 25.2.–So 28.2. (Facebook + fitmitkevclips). Aufbau wie plan_j28.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0, im dritten + 30,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_v14.py)
LU = [0.10, 0.10, 1.0, 1.0]        # linken und oberen Rand wegschneiden
O25 = [0.13, 0.26, 0.87, 1.0]      # oberes Viertel wegschneiden
RE = [0.0, 0.06, 0.88, 0.94]        # rechten Rand wegschneiden (Finger)
O35 = [0.17, 0.34, 0.83, 1.0]      # oberes Drittel wegschneiden
LO = [0.0, 0.0, 0.85, 0.85]        # rechts und unten wegschneiden
UNT = [0.13, 0.0, 0.87, 0.74]      # unteres Viertel wegschneiden
Z = {'KaeseSahneBowl': 10.6, 'ZimtStreuselKuchen': 9.4, 'PfannenPizza': 10.8, 'ErdbeerkuchenBowl': 10.0, 'MilchreisTorte': 10.2, 'WuerstchenNudelauflauf': 11.1, 'MohnSchnecken': 10.0, 'QuarkGugelhupf': 9.6, 'Laugenbroetchen': 9.8, 'ToastRoellchen': 10.4, 'VanilleWaffelTorte': 11.0, 'ApfelPudding': 10.7}
# Wort-Nummern siehe Sprechertexte in rt_v14_texte.json
P = {
 "KaeseSahneBowl": {"D": [s(0.3, 2.3, 3), s(2.69, 4.63, 7), s(5.62, 7.16, 9), s(7.84, 9.76, 13), s(10.55, 12.1, 17), s(13.2, 14.9, 19), s(15.11, 17.4, zeit=Z["KaeseSahneBowl"]), s(20.6, 23.89, ENDE)]},
 "ZimtStreuselKuchen": {"D": [s(12.55, 14.8, 3), s(2.91, 4.59, 7), s(8.05, 9.8, 11), s(5.3, 6.8, 14), s(0.36, 1.82, 16), s(10.24, 11.69, 18), s(17.26, 18.95, zeit=Z["ZimtStreuselKuchen"]), s(20.57, 23.82, ENDE)]},
 "PfannenPizza": {"D": [s(15.05, 17.3, 4), s(2.8, 4.3, 7), s(0.22, 2.08, 11), s(5.3, 6.83, 13), s(7.82, 9.4, 15), s(10.52, 11.52, 16), s(12.55, 14.9, 19), s(17.4, 19.9, zeit=Z["PfannenPizza"]), s(20.6, 23.88, ENDE)]},
 "ErdbeerkuchenBowl": {"D": [s(0.05, 2.3, 4), s(3.3, 4.8, 8), s(5.3, 7.1, 12), s(8.15, 9.71, 14), s(10.66, 11.63, 15), s(0.3, 2.2, 18, crop=NAH), s(15.99, 18.62, zeit=Z["ErdbeerkuchenBowl"]), s(21.8, 24.9, ENDE)]},
 "MilchreisTorte": {"D": [s(0.05, 2.3, 3), s(3.13, 4.66, 7), s(5.4, 6.86, 9), s(8.14, 9.45, 11), s(10.54, 12.04, 15), s(13.22, 14.11, 16), s(0.3, 2.2, 19, crop=NAH), s(15.98, 18.16, zeit=Z["MilchreisTorte"]), s(21.41, 24.7, ENDE)]},
 "WuerstchenNudelauflauf": {"D": [s(15.05, 17.3, 3), s(2.75, 4.77, 7), s(5.58, 7.16, 9), s(7.96, 9.71, 13), s(0.48, 2.06, 14), s(10.55, 11.83, 16), s(12.84, 14.37, 18), s(17.4, 19.9, zeit=Z["WuerstchenNudelauflauf"]), s(20.79, 23.99, ENDE)]},
 "MohnSchnecken": {"D": [s(0.05, 2.3, 3), s(3.3, 4.8, 6), s(5.3, 6.93, 10), s(8.05, 9.5, 14), s(10.35, 12.21, 16), s(0.3, 2.2, 19, crop=NAH), s(13.3, 14.9, zeit=Z["MohnSchnecken"]), s(20.61, 23.86, ENDE)]},
 "QuarkGugelhupf": {"D": [s(0.05, 2.3, 3), s(2.94, 4.54, 6), s(5.49, 6.69, 8), s(8.09, 9.73, 12), s(10.51, 11.45, 13), s(0.54, 1.76, 15, crop=NAH), s(12.55, 14.8, 18), s(17.35, 19.15, zeit=Z["QuarkGugelhupf"]), s(20.91, 24.13, ENDE)]},
 "Laugenbroetchen": {"D": [s(0.05, 2.3, 3), s(2.55, 4.8, 8), s(5.3, 6.6, 11), s(7.84, 9.26, 13), s(10.55, 11.8, 15), s(0.93, 2.24, 17, crop=NAH), s(12.66, 14.59, zeit=Z["Laugenbroetchen"]), s(20.71, 24.03, ENDE)]},
 "ToastRoellchen": {"D": [s(15.05, 17.3, 4), s(5.2, 7.02, 8), s(0.15, 2.12, 12), s(7.93, 9.38, 14), s(10.75, 11.56, 15), s(12.55, 14.9, 18), s(17.46, 19.79, zeit=Z["ToastRoellchen"]), s(20.77, 24.02, ENDE)]},
 "VanilleWaffelTorte": {"D": [s(0.05, 2.4, 3), s(3.04, 4.56, 6), s(5.41, 7.19, 9), s(8.05, 9.9, 13), s(10.3, 12.4, 16), s(0.3, 2.2, 19, crop=NAH), s(12.55, 14.9, zeit=Z["VanilleWaffelTorte"]), s(15.6, 18.89, ENDE)]},
 "ApfelPudding": {"D": [s(0.05, 2.3, 3), s(2.8, 4.8, 7), s(5.3, 7.05, 11), s(7.8, 9.8, 15), s(0.4, 2.01, 16, crop=NAH), s(10.3, 11.8, 18), s(13.03, 14.38, 20), s(17.3, 18.97, zeit=Z["ApfelPudding"]), s(20.88, 24.19, ENDE)]},
}
ERST = {"KaeseSahneBowl": {"D": "Mandarinen fallen auf die Creme"}, "ZimtStreuselKuchen": {"D": "Ein Stück Streuselkuchen wird angehoben"}, "PfannenPizza": {"D": "Ein Stück Pfannenpizza mit Käsefäden"}, "ErdbeerkuchenBowl": {"D": "Roter Guss läuft über die Erdbeeren"}, "MilchreisTorte": {"D": "Heiße Kirschen laufen auf die Milchreis-Torte"}, "WuerstchenNudelauflauf": {"D": "Nudelauflauf mit Käsefäden wird angehoben"}, "MohnSchnecken": {"D": "Weißer Guss läuft über eine Mohnschnecke"}, "QuarkGugelhupf": {"D": "Weißer Guss läuft über den Gugelhupf"}, "Laugenbroetchen": {"D": "Laugenbrötchen werden im Ofen braun"}, "ToastRoellchen": {"D": "Toast-Röllchen werden angehoben"}, "VanilleWaffelTorte": {"D": "Heiße Kirschen laufen auf die Waffeltorte"}, "ApfelPudding": {"D": "Vanillepudding läuft über die Äpfel"}}
ORD = lambda n: "rjan/roh/" if n in ("ZimtStreuselKuchen", "QuarkGugelhupf", "Laugenbroetchen", "ApfelPudding") else "rfeb/roh/"
ROH2 = {n: f"{ORD(n)}{n}_N1.mp4" for n in P}
ROH3 = {}
def jobs(namen=None):
    T = json.load(open(HIER + "/rt_v14_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": [HF + f"{ORD(n)}{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []), "voice": None, "text": T[n]["sprecher"], "ziel": "rjan/v14",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/rt_v14_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
