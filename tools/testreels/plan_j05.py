# -*- coding: utf-8 -*-
# Schnittplan Januar-Test-Reels, Paket J05 (für Fr 8.1.2027) für tools/testreels/fassungen.py: 10 Probe-Reels, jedes Gericht nur EINMAL.
#   9× D (Hitze oder Handlung zuerst) · 1× F (fertiges Gericht zuerst), alle mit Stimme, Untertiteln und zwei kurzen Zeilen oben.
# „bis“ = Nummer des Sprecher-Worts (ab 0 gezählt), bei dem die nächste Szene beginnt; „zeit“ = Sekunde im fertigen Reel. Stimm-Links stehen in einer privaten Datei (nicht im Repo).
#   python3 plan_j05.py > plan_j05.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
# Rohvideos: HF trjan/roh/<Name>.mp4 (alle auf dem 60er-Bogen gesichtet). ZebraKuchen ist nicht dabei (lief schon als Test-Reel), dafür MohnQuarkKuchen.
# Was ich weglasse („Keine KI-Fehler“):
#   HotDogBlech            Schluss aus Nachdreh N1 (+15): Gabel hebt Streifen 0,8–4,8 (im ersten Rohvideo reißt das Stück bei 13,3 ruckartig ab); N1 Butter 5,05–9,8 nicht benutzen (Fingerspitze am oberen Rand) (danach fliegt ein Stück) · Käse erst ab 5,55 (davor Zange vom Schnitt)
#   BananenHaferKekse      rühren nur 5,05–6,05 (danach zweiter Löffel) · Häufchen nur 7,55–8,55 · flach drücken ohne die unteren 12 % (dunkle Blech-Ecke)
#   ApfelCrumble           Creme nur 12,55–14,3 (danach Löffelrest am Rand)
#   JaegerSchnitzelAuflauf Schnitzel wenden nur 2,55–3,55 (danach zweites Werkzeug)
#   KaeseLauchAuflauf      Hack nur 3,8–4,8 (davor wechselt der Wender die Richtung)
#   HaehnchenSuessSauer    Soße nur 1,55–2,3 (davor springt das Kännchen von links nach rechts) · rühren nur 11,05–11,8 (sonst zwei Holzwender) · Löffel neben Reis erst ab 13,05
#   SpaghettiCarbonara     Zangen-Szene (10,05–12,3) gar nicht (zwei Zangen)
#   FladenbrotPizza        Schluss aus Nachdreh N1 (+15): Gabel hebt Streifen 0,8–4,8 (im ersten Rohvideo reißt das Stück bei 13,3 ruckartig ab); N1 Butter 5,05–9,8 nicht benutzen (Fingerspitze am oberen Rand) (danach springt die Gabel)
#   MohnQuarkKuchen        Schneebesen nur 5,05–6,05 (danach Sprung zur fertigen Masse)
#   NaanPfanne             rühren nur 5,3–6,05 · Nudelholz nur bis 9,8 (danach Finger) · Schluss aus Nachdreh N1 (+15): Gabel hebt Streifen 0,8–4,8 (im ersten Rohvideo reißt das Stück bei 13,3 ruckartig ab); N1 Butter 5,05–9,8 nicht benutzen (Fingerspitze am oberen Rand)
# Erste Einstellung höchstens 2–3 s und Bewegung ab dem ersten Bild (Kev 29.12.); keine Szene über 1,4-fach gedehnt; Schluss immer das fertige Gericht.
# Zwei Teile nacheinander OHNE Wechsel des Ausschnitts dürfen sich im Rohvideo nicht überlappen (Prüfung unten).
import json, sys, os
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
HIER = os.path.dirname(os.path.abspath(__file__))
def s(a, b, bis=None, halt="ganz", crop=None, d=None, zeit=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("d", d), ("zeit", zeit), ("halt", halt), ("crop", crop)):
        if v is not None: p[k] = v
    return p
E, ENDE, AN = "ende", "ende", "anfang"
NAH = [0.10, 0.16, 0.90, 0.96]      # zweite Verwendung einer Szene, näher heran
O12 = [0.06, 0.12, 0.94, 1.0]       # oben 12 % weg
O10 = [0.05, 0.10, 0.95, 1.0]       # oben 10 % weg
U76 = [0.12, 0.24, 0.88, 1.0]       # unterer Teil (oben 24 % weg: graue Wand über dem Blech)
U64 = [0.18, 0.36, 0.82, 1.0]       # unterer Teil, näher
OB88 = [0.06, 0.0, 0.94, 0.88]      # unten 12 % weg
P = {
 # Ofen · Senfsoße im Zickzack · Zange legt Würstchen · Käse · Ofen näher · Gurken und Röstzwiebeln · dasselbe näher · Gabel · Gabel näher
 "HotDogBlech": {"D": [s(7.8, 9.55, 4), s(0.3, 1.8, 7), s(2.8, 4.3, 11), s(5.55, 6.8, 13), s(9.3, 10.3, 14, crop=NAH), s(10.55, 12.3, 17), s(11.05, 12.3, 19, crop=NAH),
                       s(12.55, 14.05, zeit=10.9), s(12.55, 14.05, ENDE, crop=NAH)]},
 # Gabel bricht Keks · Ofen · Banane zerdrücken · Haferflocken · rühren · rühren näher · Häufchen · Häufchen näher · flach drücken · Ofen näher · Gabel · Keks nah
 "BananenHaferKekse": {"F": [s(12.55, 14.3, 3), s(10.05, 11.8, 6), s(0.3, 1.8, 8), s(3.05, 4.3, 10), s(5.05, 6.05, 11), s(5.3, 6.05, 12, crop=NAH), s(7.55, 8.55, 14), s(7.55, 8.55, 16, crop=NAH),
                             s(9.05, 9.8, 18, crop=OB88), s(10.55, 11.8, 19, crop=NAH), s(12.8, 14.8, zeit=12.2), s(13.3, 14.8, ENDE, crop=NAH)]},
 # Ofen · Löffel bricht Kruste näher · Apfelwürfel · Zimt · Streusel · Ofen näher · Vanille-Creme · Löffel bricht Kruste · Creme näher
 "ApfelCrumble": {"D": [s(10.05, 11.55, 2), s(0.8, 2.3, 6, crop=NAH), s(3.05, 4.55, 8), s(5.55, 7.05, 10), s(7.8, 9.55, 12), s(10.8, 12.3, 14, crop=NAH), s(12.55, 14.3, 16),
                        s(0.05, 2.3, zeit=11.1), s(12.55, 14.3, ENDE, crop=NAH)]},
 # Ofen · Löffel mit Käsefäden näher · Schnitzel wenden · dasselbe näher · Pilze und Zwiebeln · Soße über die Schnitzel · Käse · Ofen näher · Löffel · Löffel näher
 "JaegerSchnitzelAuflauf": {"D": [s(10.05, 12.05, 3), s(13.55, 14.8, 7, crop=NAH), s(2.55, 3.55, 9), s(2.55, 3.55, 10, crop=NAH), s(5.3, 7.3, 14), s(0.3, 2.05, 16), s(8.05, 9.55, 18),
                                  s(11.3, 12.3, 19, crop=NAH), s(12.55, 14.8, zeit=11.8), s(13.05, 14.8, ENDE, crop=NAH)]},
 # Ofen · Löffel bricht Kruste · Hack · Lauch · Pfanne über die Kartoffelwürfel · Käsesoße · Ofen näher · Löffel näher · Löffel
 "KaeseLauchAuflauf": {"D": [s(12.55, 14.8, 3), s(0.3, 2.05, 6), s(3.8, 4.8, 8), s(5.55, 6.8, 10), s(7.8, 9.8, 15), s(10.3, 12.05, 17), s(13.05, 14.8, 19, crop=NAH),
                             s(0.3, 2.3, zeit=12.75, crop=NAH), s(0.55, 2.3, ENDE)]},
 # Ananas gleitet in die Pfanne · Soße (nur 1,55–2,3: davor springt das Kännchen) · Hähnchen (zwei Teile) · Paprika und Möhren · Ananas näher · Soße näher · rühren · Löffel neben Reis · dasselbe näher
 "HaehnchenSuessSauer": {"D": [s(8.05, 9.8, 3), s(1.55, 2.3, 5), s(2.55, 3.55, 8), s(3.55, 4.8, 10), s(5.55, 7.3, 13), s(8.05, 9.55, 15, crop=NAH), s(1.55, 2.3, 17, crop=NAH), s(11.05, 11.8, zeit=9.3),
                               s(13.05, 14.8, zeit=11.4), s(13.3, 14.8, ENDE, crop=NAH)]},
 # Eiercreme gießen · Gabel dreht auf näher · Schinkenwürfel · Ei und Parmesan verquirlen · Spaghetti in die Pfanne · Eiercreme näher · Gabel dreht auf · dasselbe näher
 "SpaghettiCarbonara": {"D": [s(0.05, 2.3, 3), s(12.55, 14.05, 8, crop=NAH), s(2.8, 4.55, 10), s(5.3, 7.05, 14), s(7.8, 9.55, 18), s(0.55, 2.3, 20, crop=NAH), s(12.55, 14.3, zeit=12.0),
                              s(12.55, 14.3, ENDE, crop=NAH)]},
 # Ofen · Stück ziehen näher · Tomatensoße · Belag · Käse · Ofen näher · Stück ziehen · Gabel
 "FladenbrotPizza": {"D": [s(10.05, 11.8, 2), s(0.8, 2.3, 5, crop=NAH), s(2.8, 4.8, 8), s(5.3, 7.3, 13), s(8.3, 9.8, 15), s(10.8, 12.3, 17, crop=NAH), s(0.3, 2.3, zeit=11.6), s(12.55, 14.05, ENDE)]},
 # Stück herausziehen · Mohn in die Schüssel · Mohn näher · Schneebesen · in die Form gießen · Ofen · Gabel · Stück näher
 "MohnQuarkKuchen": {"D": [s(0.3, 2.3, 3), s(2.55, 4.8, 7), s(3.05, 4.8, 13, crop=NAH), s(5.05, 6.05, 14), s(8.05, 9.55, 18), s(10.3, 12.05, 20), s(12.55, 14.05, zeit=11.5),
                           s(0.8, 2.3, ENDE, crop=NAH)]},
 # in der Pfanne wenden · Butter pinseln · Joghurt aufs Mehl · rühren · Nudelholz · Pfanne näher · Butter näher · Gabel · Gabel näher
 "NaanPfanne": {"D": [s(0.05, 2.3, 3), s(10.55, 12.3, 6), s(3.05, 4.8, 10), s(5.3, 6.05, 11), s(8.8, 9.8, 12), s(1.05, 2.3, 16, crop=NAH), s(10.8, 12.3, 18, crop=NAH),
                      s(15.8, 17.8, zeit=11.93), s(17.55, 19.8, ENDE, crop=NAH)]}}
ERST = {"HotDogBlech": {"D": "Ofen"}, "BananenHaferKekse": {"F": "Gabel bricht einen Keks"}, "ApfelCrumble": {"D": "Ofen"}, "JaegerSchnitzelAuflauf": {"D": "Ofen"},
        "KaeseLauchAuflauf": {"D": "Ofen"}, "HaehnchenSuessSauer": {"D": "Ananas gleitet in die Pfanne"}, "SpaghettiCarbonara": {"D": "Eiercreme läuft über die Spaghetti"},
        "FladenbrotPizza": {"D": "Ofen"}, "MohnQuarkKuchen": {"D": "Stück wird herausgezogen"}, "NaanPfanne": {"D": "Naan wird in der Pfanne gewendet"}}
ROH2 = {"NaanPfanne": "trjan/roh/NaanPfanne_N1.mp4"}
def jobs(namen=None):
    T = json.load(open(HIER + "/trj05_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j05",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj05_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
