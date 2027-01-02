# -*- coding: utf-8 -*-
# Schnittpläne neue Februar-Reels V08 = Mo 1.2.–Do 4.2. (Facebook + fitmitkevclips). Aufbau wie plan_j28.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0, im dritten + 30,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_v08.py)
LU = [0.10, 0.10, 1.0, 1.0]        # linken und oberen Rand wegschneiden
O25 = [0.13, 0.26, 0.87, 1.0]      # oberes Viertel wegschneiden
RE = [0.0, 0.06, 0.88, 0.94]        # rechten Rand wegschneiden (Finger)
O35 = [0.17, 0.34, 0.83, 1.0]      # oberes Drittel wegschneiden
Z = {'LeberkaeseAuflauf': 10.5, 'KokoskuchenBowl': 10.95, 'PizzaRolle': 10.4, 'LPGKuchen': 11.0, 'Ofenschlupfer': 10.2, 'ReisKaeseAuflauf': 9.9, 'KrokettenKaese': 10.0, 'MohnStreuselKuchen': 9.9, 'SchupfnudelAuflauf': 11.2, 'NudelOmelett': 10.2, 'NonnenBaellchen': 9.9, 'CordonBleuRoellchen': 11.4}
# Wort-Nummern siehe Sprechertexte in rt_v08_texte.json
P = {
 "LeberkaeseAuflauf": {"D": [s(15.05, 17.3, 6), s(2.8, 4.9, 10), s(5.5, 7.2, 14), s(0.05, 1.6, 16), s(7.9, 9.2, 18), s(10.9, 12.2, 20), s(12.8, 14.7, zeit=Z["LeberkaeseAuflauf"]), s(20.8, 23.6, ENDE)]},
 "KokoskuchenBowl": {"D": [s(0.05, 2.3, 4), s(2.9, 4.8, 9), s(5.8, 7.1, 11), s(7.85, 9.6, 15, crop=NAH), s(0.5, 1.9, 18, crop=NAH), s(10.3, 11.3, 20), s(11.3, 12.5, zeit=Z["KokoskuchenBowl"]), s(12.75, 14.9, ENDE)]},
 "PizzaRolle": {"D": [s(15.05, 17.3, 3), s(2.8, 4.6, 7), s(5.55, 6.9, 9), s(7.6, 9.2, 11), s(10.05, 12.1, 15), s(0.8, 2.1, 17), s(13.05, 14.8, zeit=Z["PizzaRolle"]), s(20.1, 23.2, ENDE)]},
 "LPGKuchen": {"D": [s(0.05, 2.3, 3), s(2.8, 4.2, 6), s(5.3, 7.0, 10), s(8.2, 9.2, 11), s(10.3, 12.0, 13), s(12.6, 14.4, 15), s(0.4, 1.9, 18, crop=NAH), s(15.05, 16.6, zeit=Z["LPGKuchen"]), s(21.0, 23.6, ENDE)]},
 "Ofenschlupfer": {"D": [s(0.05, 2.3, 6), s(2.75, 4.7, 10), s(5.3, 7.2, 14), s(0.5, 1.8, 16, crop=NAH), s(7.8, 9.2, 18), s(10.3, 11.7, 20), s(12.8, 14.7, zeit=Z["Ofenschlupfer"]), s(20.8, 23.5, ENDE)]},
 "ReisKaeseAuflauf": {"D": [s(15.6, 17.8, 6), s(2.9, 3.7, 8), s(6.68, 7.44, 10), s(7.9, 9.3, 14), s(0.3, 1.9, 15), s(10.8, 12.1, 17), s(13.0, 14.3, 19), s(17.8, 19.8, zeit=Z["ReisKaeseAuflauf"]), s(21.3, 24.1, ENDE)]},
 "KrokettenKaese": {"D": [s(20.05, 22.2, 4), s(2.9, 4.4, 7), s(5.3, 6.6, 9), s(8.05, 9.8, 14), s(10.3, 11.9, 16), s(0.8, 2.1, 18), s(12.8, 14.7, zeit=Z["KrokettenKaese"]), s(22.2, 24.8, ENDE)]},
 "MohnStreuselKuchen": {"D": [s(0.05, 2.3, 5), s(2.8, 4.3, 8), s(5.3, 7.0, 12), s(0.3, 1.9, 16, crop=NAH), s(7.8, 9.5, 18), s(10.5, 11.8, 20), s(12.6, 14.5, zeit=Z["MohnStreuselKuchen"]), s(21.3, 23.9, ENDE)]},
 "SchupfnudelAuflauf": {"D": [s(15.05, 17.3, 3), s(3.1, 4.4, 6), s(5.3, 7.2, 10), s(7.55, 9.0, 12), s(0.05, 1.8, 15), s(10.55, 12.3, 17), s(13.1, 14.4, 19), s(17.3, 19.0, zeit=Z["SchupfnudelAuflauf"]), s(20.3, 23.6, ENDE)]},
 "NudelOmelett": {"D": [s(15.05, 17.3, 6), s(2.8, 4.5, 8), s(5.3, 7.2, 12), s(0.1, 1.6, 13), s(7.6, 10.0, 18), s(17.3, 19.3, zeit=Z["NudelOmelett"]), s(21.05, 23.9, ENDE)]},
 "NonnenBaellchen": {"D": [s(0.05, 2.3, 4), s(3.5, 4.8, 7), s(5.1, 6.5, 9), s(7.6, 9.2, 11), s(0.9, 2.4, 13, crop=NAH), s(10.1, 11.3, 15), s(13.3, 14.8, 17), s(15.05, 16.5, zeit=Z["NonnenBaellchen"]), s(20.05, 22.6, ENDE)]},
 "CordonBleuRoellchen": {"D": [s(0.05, 2.3, 5), s(2.8, 4.6, 9), s(5.5, 7.1, 11), s(10.7, 11.8, 12), s(8.0, 9.6, 14), s(0.5, 1.7, 16, crop=NAH), s(13.05, 14.8, 18), s(17.05, 19.0, zeit=Z["CordonBleuRoellchen"]), s(35.05, 38.2, ENDE)]},
}
ERST = {"LeberkaeseAuflauf": {"D": "Eine Portion Auflauf mit Käsefäden wird angehoben"}, "KokoskuchenBowl": {"D": "Schokosoße läuft auf den Grießbrei"}, "PizzaRolle": {"D": "Eine Scheibe Pizza-Rolle mit langen Käsefäden"}, "LPGKuchen": {"D": "Schokolade läuft über die Butterkekse"}, "Ofenschlupfer": {"D": "Eiermilch fließt über Brötchen und Äpfel"}, "ReisKaeseAuflauf": {"D": "Eine Portion Reisauflauf mit Käsefäden"}, "KrokettenKaese": {"D": "Käse läuft aus der Krokette"}, "MohnStreuselKuchen": {"D": "Die Mohnmasse fließt auf den Boden"}, "SchupfnudelAuflauf": {"D": "Schupfnudeln mit langen Käsefäden werden angehoben"}, "NudelOmelett": {"D": "Ein Stück Nudel-Omelett wird angehoben"}, "NonnenBaellchen": {"D": "Die Bällchen werden im Ofen goldbraun"}, "CordonBleuRoellchen": {"D": "Helle Soße fließt über die Röllchen"}}
ORD = lambda n: "rjan/roh/" if n == "LPGKuchen" else "rfeb/roh/"
ROH2 = {n: f"{ORD(n)}{n}_N1.mp4" for n in P}
ROH2["CordonBleuRoellchen"] = "rfeb/roh/CordonBleuRoellchen_N2.mp4"
ROH3 = {"CordonBleuRoellchen": "rfeb/roh/CordonBleuRoellchen_N1.mp4"}
def jobs(namen=None):
    T = json.load(open(HIER + "/rt_v08_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": [HF + f"{ORD(n)}{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []), "voice": None, "text": T[n]["sprecher"], "ziel": "rjan/v08",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/rt_v08_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
