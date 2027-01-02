# -*- coding: utf-8 -*-
# Schnittpläne J13 (Sa 16.1.2027). Aufbau wie plan_j12.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_j13.py)
Z = {"ErdnussKaramellSchnitten": 10.2, "StracciatellaSchnitten": 10.9, "OrangenJoghurtKuchen": 10.0, "Enchiladas": 12.0, "SpaetzleHackAuflauf": 9.5, "ChickenTikka": 11.1, "SchokoPuddingVanillesosse": 11.7, "PuddingTeilchen": 10.6, "SuesskartoffelHackAuflauf": 10.7, "PaellaBlech": 10.1}
P = {
 "ErdnussKaramellSchnitten": {"D": [s(15.3, 16.75, 3), s(17.1, 19.4, 9, crop=NAH), s(2.8, 4.5, 13), s(5.3, 6.35, 15), s(0.3, 1.3, 17), s(7.7, 9.0, 20), s(18.2, 19.7, zeit=Z["ErdnussKaramellSchnitten"]), s(21.5, 24.1, ENDE)]},
 "StracciatellaSchnitten": {"D": [s(0.05, 2.25, 5), s(15.8, 17.0, 8), s(2.8, 4.35, 12), s(5.5, 6.2, 13), s(0.5, 2.1, 15, crop=NAH), s(7.8, 9.0, 17), s(17.4, 18.7, 20), s(10.65, 11.85, zeit=Z["StracciatellaSchnitten"]), s(21.6, 24.2, ENDE)]},
 "OrangenJoghurtKuchen": {"D": [s(2.8, 4.5, 3), s(15.4, 16.7, 7), s(3.1, 4.3, 10, crop=NAH), s(5.3, 6.75, 15), s(8.0, 8.7, 16), s(0.3, 1.7, 18), s(11.75, 12.3, zeit=8.35), s(17.4, 18.05, 20), s(12.6, 13.8, zeit=Z["OrangenJoghurtKuchen"]), s(21.5, 24.1, ENDE)]},
 "Enchiladas": {"D": [s(0.05, 1.35, 2), s(15.4, 16.6, 6), s(2.8, 4.8, 12), s(12.85, 13.8, 13), s(0.8, 2.2, 15, crop=NAH), s(5.3, 6.3, 17), s(8.0, 8.8, 18), s(10.05, 11.7, 20), s(17.3, 19.1, zeit=Z["Enchiladas"]), s(21.0, 23.6, ENDE)]},
 "SpaetzleHackAuflauf": {"D": [s(0.05, 1.8, 3), s(2.8, 3.9, 7), s(5.3, 6.8, 11), s(0.6, 2.2, 14, crop=NAH), s(7.8, 9.1, 16), s(10.3, 11.3, 18), s(15.9, 17.4, zeit=Z["SpaetzleHackAuflauf"]), s(21.0, 23.6, ENDE)]},
 "ChickenTikka": {"D": [s(0.05, 1.75, 4), s(15.3, 16.7, 7), s(2.55, 4.55, 11), s(5.3, 6.8, 14), s(8.0, 8.75, 15), s(0.9, 2.05, 17, crop=NAH), s(10.3, 11.5, 19), s(17.0, 18.7, zeit=Z["ChickenTikka"]), s(21.4, 24.0, ENDE)]},
 "SchokoPuddingVanillesosse": {"D": [s(0.05, 2.2, 3), s(20.6, 21.9, 6), s(3.05, 4.45, 10), s(3.9, 4.7, 11, crop=NAH), s(5.6, 6.65, 13), s(9.1, 10.05, 15), s(16.05, 17.0, 17), s(0.3, 2.2, 19, crop=NAH), s(12.6, 14.05, zeit=Z["SchokoPuddingVanillesosse"]), s(21.9, 24.0, ENDE)]},
 "PuddingTeilchen": {"D": [s(0.05, 1.75, 3), s(15.4, 16.75, 6), s(2.6, 4.0, 8), s(5.75, 6.85, 12), s(17.1, 18.35, 14), s(0.8, 1.4, 15, crop=NAH), s(7.6, 9.4, 19), s(18.4, 19.7, zeit=Z["PuddingTeilchen"], crop=NAH), s(21.0, 23.6, ENDE)]},
 "SuesskartoffelHackAuflauf": {"D": [s(0.05, 1.65, 2), s(15.4, 16.8, 6), s(2.8, 4.0, 10), s(0.6, 2.15, 12, crop=NAH), s(5.05, 6.4, 14), s(8.0, 8.6, 15), s(10.3, 12.05, 18, crop=NAH), s(17.2, 18.75, zeit=Z["SuesskartoffelHackAuflauf"]), s(21.2, 23.8, ENDE)]},
 "PaellaBlech": {"D": [s(0.05, 1.25, 2), s(2.8, 4.8, 9), s(5.3, 7.0, 13), s(0.6, 2.25, 16, crop=NAH), s(8.2, 8.8, 17), s(10.3, 11.8, 20, crop=NAH), s(15.6, 17.05, zeit=Z["PaellaBlech"]), s(21.4, 24.0, ENDE)]},
}
ERST = {"ErdnussKaramellSchnitten": {"D": "Heber hebt eine Schnitte vom Brett"}, "StracciatellaSchnitten": {"D": "Creme mit Schokoraspeln fließt auf den Boden"}, "OrangenJoghurtKuchen": {"D": "Orangensaft fließt auf den Joghurt"}, "Enchiladas": {"D": "Tomatensoße fließt auf die Rollen"}, "SpaetzleHackAuflauf": {"D": "Rahmsoße fließt auf den Auflauf"},
        "ChickenTikka": {"D": "Joghurtsoße läuft über das Hähnchen"}, "SchokoPuddingVanillesosse": {"D": "Vanillesoße läuft über den Pudding"}, "PuddingTeilchen": {"D": "Teilchen gehen im Ofen auf"}, "SuesskartoffelHackAuflauf": {"D": "Hack-Soße fließt auf die Süßkartoffeln"}, "PaellaBlech": {"D": "Gelbe Brühe fließt auf den Reis"}}
ROH2 = {n: f"trjan/roh/{n}_N1.mp4" for n in P}
def jobs(namen=None):
    T = json.load(open(HIER + "/trj13_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j13",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj13_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
