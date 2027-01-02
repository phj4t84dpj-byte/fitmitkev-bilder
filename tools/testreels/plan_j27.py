# -*- coding: utf-8 -*-
# Schnittpläne J27 (Sa 30.1.2027). Aufbau wie plan_j26.py. Zeiten im zweiten Rohvideo (ROH2) + 15,0.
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
# Sekunde, in der die vorletzte Szene endet (aus zeiten_j27.py)
ECKE = [0.0, 0.18, 0.82, 1.0]      # Fingerspitzen oben rechts wegschneiden
LINKS = [0.14, 0.14, 1.0, 1.0]     # Fingerspitzen am linken Rand wegschneiden
UNTEN = [0.08, 0.20, 0.88, 1.0]     # Löffel/Finger am oberen Rand wegschneiden
Z = {"RoestiHackAuflauf": 9.9, "HackReisBowl": 9.5, "KartoffelSpinatGratin": 9.9, "CurryReissalat": 10.4, "PilzRahmNudeln": 9.8, "KritharakiSalat": 10.9, "MarmorKastenkuchen": 8.8, "KokosLimettenKuchen": 9.7, "MandarinenJoghurtSchnitten": 9.6, "KirschKaesekuchenBowl": 9.8}
P = {
 "RoestiHackAuflauf": {"D": [s(0.05, 1.6, 2), s(15.6, 17.1, 5), s(3.0, 4.3, 8), s(0.8, 2.1, 10, crop=NAH), s(5.2, 6.7, 14), s(8.9, 9.8, 16), s(13.3, 14.5, zeit=Z["RoestiHackAuflauf"]), s(21.2, 24.4, ENDE)]},
 "HackReisBowl": {"D": [s(0.05, 1.3, 3), s(15.35, 16.5, 5), s(5.6, 7.0, 9), s(3.0, 4.3, 13), s(7.8, 8.9, 15), s(10.85, 11.5, 16, crop=UNTEN), s(13.5, 14.8, 19), s(22.3, 23.6, zeit=Z["HackReisBowl"]), s(17.1, 19.8, ENDE)]},
 "KartoffelSpinatGratin": {"D": [s(0.6, 2.3, 2), s(15.6, 17.2, 6), s(3.3, 4.6, 10), s(5.4, 6.8, 14), s(0.1, 1.3, 15, crop=NAH), s(8.0, 9.1, 17, crop=LINKS), s(10.6, 11.6, 19), s(13.3, 14.4, 22), s(21.6, 24.5, ENDE)]},
 "CurryReissalat": {"D": [s(0.05, 1.5, 3), s(20.9, 22.2, 6), s(2.7, 4.2, 10), s(0.6, 1.9, 11, crop=NAH), s(5.9, 6.7, 12), s(8.2, 8.8, 13), s(10.5, 11.5, 16), s(13.0, 14.4, 19), s(21.0, 24.7, ENDE)]},
 "PilzRahmNudeln": {"D": [s(0.05, 1.5, 3), s(15.1, 16.2, 4), s(3.3, 4.5, 6), s(5.4, 6.4, 8), s(0.6, 1.9, 12, crop=NAH), s(8.8, 9.7, 15), s(13.4, 14.7, 18, crop=[0.14, 0.11, 0.94, 0.91]), s(16.8, 18.0, zeit=Z["PilzRahmNudeln"]), s(20.6, 23.7, ENDE)]},
 "KritharakiSalat": {"D": [s(0.05, 1.7, 3), s(20.8, 22.0, 6), s(2.7, 4.2, 10), s(0.6, 1.8, 11, crop=NAH), s(5.9, 6.6, 12), s(8.2, 9.0, 13), s(10.3, 11.3, 16, crop=LINKS), s(12.9, 14.5, 19), s(20.8, 24.75, ENDE)]},
 "MarmorKastenkuchen": {"D": [s(15.6, 16.9, 1), s(10.3, 11.5, 4), s(2.8, 4.2, 9), s(5.3, 6.6, 12), s(8.3, 9.2, 14), s(17.5, 19.2, 16), s(10.9, 11.9, zeit=Z["MarmorKastenkuchen"], crop=NAH), s(21.4, 24.4, ENDE)]},
 "KokosLimettenKuchen": {"D": [s(0.05, 1.6, 1), s(10.4, 11.6, 4), s(2.7, 3.9, 8), s(5.6, 6.8, 10), s(8.9, 9.8, 11), s(0.3, 1.5, 13, crop=NAH), s(12.5, 13.5, zeit=8.3, crop=UNTEN), s(21.55, 24.8, ENDE)]},
 "MandarinenJoghurtSchnitten": {"D": [s(0.05, 1.5, 1), s(15.3, 16.5, 4), s(2.7, 3.9, 8), s(6.2, 7.1, 9), s(7.6, 8.9, 11), s(0.6, 1.7, 13, crop=NAH), s(12.6, 14.1, 16), s(17.5, 18.6, zeit=Z["MandarinenJoghurtSchnitten"]), s(19.4, 22.2, ENDE)]},
 "KirschKaesekuchenBowl": {"D": [s(0.05, 1.6, 3), s(20.4, 22.0, 7), s(7.8, 9.2, 11), s(3.0, 4.3, 15), s(5.3, 6.5, 17), s(0.6, 2.0, 20, crop=NAH), s(13.1, 14.2, zeit=Z["KirschKaesekuchenBowl"]), s(22.0, 24.7, ENDE)]},
}
ERST = {"RoestiHackAuflauf": {"D": "Rahmsoße fließt auf Hack und Gemüse"}, "HackReisBowl": {"D": "Dunkle Soße fließt auf das Hack"}, "KartoffelSpinatGratin": {"D": "Helle Soße fließt auf Kartoffeln und Spinat"}, "CurryReissalat": {"D": "Currysoße fließt auf den Reis"}, "PilzRahmNudeln": {"D": "Pilzsoße fließt auf die Nudeln"}, "KritharakiSalat": {"D": "Kräutersoße fließt auf die kleinen Nudeln"}, "MarmorKastenkuchen": {"D": "Schokoguss fließt auf den Kuchen"}, "KokosLimettenKuchen": {"D": "Weißer Guss fließt auf den Kuchen"}, "MandarinenJoghurtSchnitten": {"D": "Mandarinen fließen auf die Joghurtcreme"}, "KirschKaesekuchenBowl": {"D": "Heiße Kirschen fließen auf die Creme"}}
ROH2 = {n: f"trjan/roh/{n}_N1.mp4" for n in P}
ROH2.update({n: f"trjan/roh/{n}_N2.mp4" for n in ("MandarinenJoghurtSchnitten",)})
ROH3 = {}      # drittes Rohvideo, Zeiten + 30,0
def jobs(namen=None):
    T = json.load(open(HIER + "/trj27_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []) if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j27",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj27_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
