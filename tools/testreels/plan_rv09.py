# -*- coding: utf-8 -*-
# Schnittpläne neue Februar-Reels V09 = Fr 5.2.–Mo 8.2. (Facebook + fitmitkevclips). Aufbau wie plan_j28.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0, im dritten + 30,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_v09.py)
LU = [0.10, 0.10, 1.0, 1.0]        # linken und oberen Rand wegschneiden
O25 = [0.13, 0.26, 0.87, 1.0]      # oberes Viertel wegschneiden
RE = [0.0, 0.06, 0.88, 0.94]        # rechten Rand wegschneiden (Finger)
O35 = [0.17, 0.34, 0.83, 1.0]      # oberes Drittel wegschneiden
Z = {'BlitzKaesekuchen': 9.9, 'ZimtschneckenBowl': 11.3, 'FrikadellenAuflauf': 10.6, 'FruehstuecksPizza': 10.4, 'SchokoMuffins': 9.6, 'KonfettiKuchen': 10.0, 'HackbratenMozzarella': 10.7, 'SchwedenApfelkuchen': 10.8, 'KaeseFladen': 10.5, 'LinzerBlech': 10.3, 'CookieKuchen': 9.9, 'ToastBlech': 10.2}
# Wort-Nummern siehe Sprechertexte in rt_v09_texte.json
P = {
 "BlitzKaesekuchen": {"D": [s(0.3, 2.5, 3), s(2.9, 4.7, 7), s(5.8, 7.2, 11), s(7.98, 9.26, 13), s(0.93, 2.24, 16, crop=NAH), s(10.3, 11.7, 18), s(12.8, 14.7, zeit=Z["BlitzKaesekuchen"]), s(22.3, 24.7, ENDE)]},
 "ZimtschneckenBowl": {"D": [s(0.05, 2.0, 4), s(2.6, 4.9, 9), s(5.3, 7.0, 11), s(7.8, 8.7, 13), s(0.3, 1.7, 15, crop=NAH), s(10.6, 12.3, 19), s(17.75, 18.85, zeit=Z["ZimtschneckenBowl"]), s(18.85, 20.85, ENDE)]},
 "FrikadellenAuflauf": {"D": [s(15.05, 17.3, 6), s(2.89, 4.43, 8), s(5.3, 7.2, 12), s(0.1, 1.7, 13), s(7.8, 9.2, 15), s(10.48, 11.76, 17), s(12.7, 14.7, zeit=Z["FrikadellenAuflauf"]), s(20.2, 23.3, ENDE)]},
 "FruehstuecksPizza": {"D": [s(20.05, 22.25, 3), s(3.05, 4.5, 6), s(5.05, 6.8, 10), s(7.9, 9.2, 12, crop=OBEN), s(10.4, 11.8, 14), s(0.05, 1.75, 18), s(13.9, 14.85, 20, crop=O25), s(15.41, 17.29, zeit=Z["FruehstuecksPizza"]), s(17.5, 19.8, ENDE)]},
 "SchokoMuffins": {"D": [s(0.05, 2.35, 4), s(3.1, 4.6, 7), s(5.64, 6.93, 9), s(7.7, 9.3, 11), s(0.5, 2.0, 15, crop=NAH), s(10.72, 12.08, 17), s(12.6, 14.8, zeit=Z["SchokoMuffins"]), s(21.0, 24.0, ENDE)]},
 "KonfettiKuchen": {"D": [s(0.3, 2.3, 3), s(3.2, 4.45, 6), s(5.6, 7.2, 10), s(7.75, 8.52, 14), s(10.95, 11.81, 15), s(12.8, 14.4, 18), s(0.3, 1.05, zeit=8.45, crop=NAH), s(15.1, 17.1, zeit=Z["KonfettiKuchen"]), s(21.6, 24.7, ENDE)]},
 "HackbratenMozzarella": {"D": [s(15.05, 17.3, 5), s(2.95, 4.2, 8), s(5.6, 7.15, 10, crop=O25), s(0.1, 2.2, 13), s(8.75, 9.8, 15), s(10.56, 11.89, 17), s(12.74, 14.62, zeit=Z["HackbratenMozzarella"]), s(20.5, 23.8, ENDE)]},
 "SchwedenApfelkuchen": {"D": [s(0.05, 2.4, 4), s(2.9, 4.6, 6), s(5.9, 7.4, 10), s(8.07, 9.07, 11), s(10.8, 12.0, 14), s(0.6, 2.0, 16, crop=NAH), s(13.1, 14.8, 18), s(15.05, 17.3, zeit=Z["SchwedenApfelkuchen"]), s(21.4, 24.4, ENDE)]},
 "KaeseFladen": {"D": [s(0.05, 2.3, 4), s(3.95, 5.0, 7), s(5.5, 7.1, 11), s(7.9, 9.5, 13), s(0.5, 2.2, 15, crop=NAH), s(10.1, 12.0, 18), s(12.95, 14.8, zeit=Z["KaeseFladen"]), s(20.1, 23.5, ENDE)]},
 "LinzerBlech": {"D": [s(0.3, 2.5, 4), s(3.1, 4.5, 7), s(5.55, 6.75, 9), s(7.9, 9.2, 11), s(0.8, 2.2, 15, crop=NAH), s(10.29, 11.45, 17), s(12.72, 14.18, 19), s(15.05, 17.2, zeit=Z["LinzerBlech"]), s(20.6, 23.6, ENDE)]},
 "CookieKuchen": {"D": [s(0.05, 2.35, 4), s(2.8, 4.7, 8), s(5.39, 6.53, 10), s(7.9, 9.4, 12), s(10.5, 11.72, 16), s(0.93, 2.24, 18, crop=NAH), s(12.5, 14.7, zeit=Z["CookieKuchen"]), s(15.1, 18.2, ENDE)]},
 "ToastBlech": {"D": [s(15.05, 17.3, 3), s(2.7, 4.4, 6), s(5.35, 6.9, 8), s(0.55, 2.1, 12), s(8.35, 9.7, 14), s(11.05, 12.4, 17), s(15.6, 17.5, zeit=Z["ToastBlech"], crop=NAH), s(17.5, 19.85, ENDE)]},
}
ERST = {"BlitzKaesekuchen": {"D": "Die Käsekuchencreme fließt auf den Keksboden"}, "ZimtschneckenBowl": {"D": "Zimtsoße läuft über den warmen Haferbrei"}, "FrikadellenAuflauf": {"D": "Eine Portion Frikadellen-Auflauf mit Käsefäden"}, "FruehstuecksPizza": {"D": "Flüssiges Eigelb läuft über die Pizza"}, "SchokoMuffins": {"D": "Helle Creme fließt in den Schokoteig"}, "KonfettiKuchen": {"D": "Bunte Streusel fallen auf die Creme"}, "HackbratenMozzarella": {"D": "Mozzarella läuft aus dem Hackbraten"}, "SchwedenApfelkuchen": {"D": "Dicke helle Creme fließt auf den Apfelkuchen"}, "KaeseFladen": {"D": "Der Fladen bläht sich in der Pfanne auf"}, "LinzerBlech": {"D": "Himbeer-Fruchtaufstrich fließt auf den Teig"}, "CookieKuchen": {"D": "Der große Cookie geht im Ofen auf"}, "ToastBlech": {"D": "Ein Hack-Toast mit Käsefäden wird angehoben"}}
ORD = lambda n: "rjan/roh/" if n in ("BlitzKaesekuchen", "LinzerBlech") else "rfeb/roh/"
ROH2 = {n: f"{ORD(n)}{n}_N1.mp4" for n in P}
ROH2["ZimtschneckenBowl"] = "rfeb/roh/ZimtschneckenBowl_N2.mp4"
ROH3 = {}
def jobs(namen=None):
    T = json.load(open(HIER + "/rt_v09_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": [HF + f"{ORD(n)}{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []), "voice": None, "text": T[n]["sprecher"], "ziel": "rjan/v09",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/rt_v09_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
