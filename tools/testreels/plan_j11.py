# -*- coding: utf-8 -*-
# Schnittpläne J11 (Do 14.1.2027). Aufbau wie plan_j10.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0.
#   Acht Gerichte mit Heber- und Gabel-Szene aus N1 (BrathaehnchenKeulen ganz aus dem ersten Rohvideo; KokosSchokoSchnitten nur Heber aus N1, die Gabel dort liegt oben auf)
#   BratwurstBlech  Petersilie nur näher heran (am oberen Rand ein Finger), Senfsoßen-Strahl 0–2,3 wandert → nicht nehmen · GefuellteZucchini  Gabel im Roh springt → nicht nehmen, Käse nur bis 6,3
#   BrathaehnchenKeulen  Marinade nur bis 4,3, Ofen ab 8,05 · Petersilie, Zimt und Kokosraspel näher heran (Finger am Rand) · PflaumenStreuselKuchen  Zimt ab 8,05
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_j11.py)
Z = {"GefuellteZucchini": 9.9, "Ofenkartoffel": 9.2, "BratwurstBlech": 12.2, "BrathaehnchenKeulen": 11.0, "KritharakiAuflauf": 11.3, "KokosSchokoSchnitten": 10.4, "MoehrenNussKuchen": 11.1, "Crepes": 11.2, "NussSchnecken": 9.9, "PflaumenStreuselKuchen": 11.1}
P = {
 "GefuellteZucchini": {"D": [s(15.55, 17.05, 2), s(20.8, 22.05, 5), s(3.05, 4.8, 9), s(5.3, 6.3, 12), s(7.8, 9.05, 16), s(9.85, 11.05, 18), s(17.05, 19.05, zeit=Z["GefuellteZucchini"]), s(22.3, 24.3, ENDE)]},
 "Ofenkartoffel": {"D": [s(0.3, 2.05, 4), s(15.05, 16.3, 7), s(2.8, 4.3, 11), s(5.3, 6.55, 15), s(7.8, 9.3, 19), s(0.3, 2.05, zeit=Z["Ofenkartoffel"], crop=NAH), s(21.8, 23.8, ENDE)]},
 "BratwurstBlech": {"D": [s(15.3, 17.05, 3), s(21.3, 22.55, 7), s(3.05, 4.55, 11), s(5.3, 6.8, 15), s(8.8, 9.55, 16), s(10.05, 11.05, 18, crop=NAH), s(13.8, 14.8, 20), s(17.05, 19.05, zeit=Z["BratwurstBlech"]), s(22.55, 24.55, ENDE)]},
 "BrathaehnchenKeulen": {"D": [s(0.3, 2.3, 4), s(11.05, 12.3, 9), s(2.8, 4.3, 13), s(5.55, 7.05, 16), s(8.55, 9.3, 17), s(12.8, 14.05, 19, crop=NAH), s(10.3, 12.3, zeit=Z["BrathaehnchenKeulen"], crop=NAH), s(0.55, 2.4, ENDE, crop=NAH)]},
 "KritharakiAuflauf": {"D": [s(15.3, 17.3, 3), s(3.05, 4.8, 9), s(5.3, 7.05, 12), s(7.8, 9.05, 14), s(11.3, 12.05, 15), s(12.8, 14.3, 17, crop=NAH), s(17.3, 19.3, zeit=Z["KritharakiAuflauf"]), s(22.3, 24.3, ENDE)]},
 "KokosSchokoSchnitten": {"D": [s(0.05, 2.05, 3), s(15.3, 16.8, 7), s(2.8, 4.3, 11, crop=NAH), s(5.3, 7.05, 15), s(0.55, 2.05, 18, crop=NAH), s(16.8, 18.8, zeit=Z["KokosSchokoSchnitten"]), s(12.8, 14.8, ENDE)]},
 "MoehrenNussKuchen": {"D": [s(0.05, 2.3, 3), s(15.3, 16.8, 6), s(2.8, 4.3, 10), s(5.3, 6.55, 12), s(7.8, 9.3, 16), s(11.3, 12.05, 17), s(0.3, 1.8, 19, crop=NAH), s(16.8, 18.8, zeit=Z["MoehrenNussKuchen"]), s(20.8, 22.8, ENDE)]},
 "Crepes": {"D": [s(15.05, 17.3, 4), s(20.8, 22.3, 8), s(2.8, 4.3, 13), s(5.3, 6.55, 17), s(10.3, 11.3, 19), s(0.05, 1.05, 20), s(17.3, 19.05, zeit=Z["Crepes"]), s(22.3, 24.3, ENDE)]},
 "NussSchnecken": {"D": [s(0.05, 2.05, 4), s(20.55, 21.8, 7), s(2.8, 4.3, 11), s(6.05, 7.3, 15), s(8.8, 9.55, 16), s(0.3, 1.55, 18, crop=NAH), s(15.8, 17.8, zeit=Z["NussSchnecken"]), s(22.05, 24.05, ENDE)]},
 "PflaumenStreuselKuchen": {"D": [s(15.3, 17.05, 3), s(20.8, 22.8, 8), s(2.8, 4.05, 12), s(5.05, 5.9, 14), s(6.3, 7.3, 16), s(8.05, 9.05, 18, crop=NAH), s(10.8, 11.8, 19), s(17.05, 19.05, zeit=Z["PflaumenStreuselKuchen"]), s(22.8, 24.6, ENDE)]},
}
ERST = {"GefuellteZucchini": {"D": "Heber hebt eine gefüllte Zucchini, Käse zieht Fäden"}, "Ofenkartoffel": {"D": "Kräuterquark fällt auf die offene Kartoffel"}, "BratwurstBlech": {"D": "Heber hebt Bratwurst und Kartoffeln vom Blech"}, "BrathaehnchenKeulen": {"D": "Gabel zieht saftiges Fleisch von der Keule"},
        "KritharakiAuflauf": {"D": "Löffel hebt eine dampfende Portion"}, "KokosSchokoSchnitten": {"D": "Schokolade fließt auf die Kokosmasse"}, "MoehrenNussKuchen": {"D": "Frischkäse-Creme fließt auf den Kuchen"}, "Crepes": {"D": "Schokosoße läuft über die Crêpes"}, "NussSchnecken": {"D": "Guss läuft über die Schnecke"}, "PflaumenStreuselKuchen": {"D": "Heber hebt ein Stück mit Pflaumen"}}
ROH2 = {n: f"trjan/roh/{n}_N1.mp4" for n in ("KokosSchokoSchnitten", "GefuellteZucchini", "Ofenkartoffel", "BratwurstBlech", "KritharakiAuflauf", "MoehrenNussKuchen", "Crepes", "NussSchnecken", "PflaumenStreuselKuchen")}
def jobs(namen=None):
    T = json.load(open(HIER + "/trj11_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j11",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj11_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
