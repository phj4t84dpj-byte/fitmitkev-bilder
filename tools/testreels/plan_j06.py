# -*- coding: utf-8 -*-
# Schnittplan Januar-Test-Reels, Paket J06 (für Sa 9.1.2027) für tools/testreels/fassungen.py: 10 Probe-Reels, jedes Gericht nur EINMAL.
#   10× D (Hitze oder Handlung zuerst), alle mit Stimme, Untertiteln und zwei kurzen Zeilen oben.
# „bis“ = Nummer des Sprecher-Worts (ab 0 gezählt), bei dem die nächste Szene beginnt; „zeit“ = Sekunde im fertigen Reel. Stimm-Links stehen in einer privaten Datei (nicht im Repo).
#   python3 plan_j06.py > plan_j06.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
# Rohvideos: HF trjan/roh/<Name>.mp4 (alle auf dem 60er-Bogen gesichtet). MohnQuarkKuchen lief schon in J05, dafür BroetchenAuflauf.
# Was ich weglasse („Keine KI-Fehler“):
#   BananenbrotOhneMehl    Scheiben-Szene nur 1,05–2,3 (davor verschiebt sich die Scheibe von selbst) · Schneebesen nur 5,05–6,3 (danach Sprung zum fertigen Teig)
#   KirschSchmandKuchen    Stück-Szene erst ab 11,05 (davor liegt der Heber still = Standbild) · Teig-Löffel nur 4,05–4,8 (davor springt der Löffel) · Kirschen nur 5,05–6,3 · Guss erst ab 0,3 · Gabel nur 12,55–14,05
#   RosinenQuarkBroetchen  Teelöffel-Szene 0–2,3 gar nicht (Löffel springt) · rühren nur 5,05–5,8 und ohne den rechten Rand (rosa Fleck)
#   BroetchenAuflauf       Löffel nur 0,05–1,05 (danach hebt sich das Stück ohne sichtbaren Löffel) · Schluss aus Nachdreh N1 (+15), Löffel-Szene nur bis 2,55 (bei 2,8 kleiner Ruck)
#   OnePotBolognese        Spaghetti gleiten nur 1,3–2,3 (bei 1,05 gelber Streifen) · Hack nur 2,55–4,05
#   BirneHeleneKuchen      Schneebesen nur 2,55–3,55 (danach roter Fleck, Sprung) · Birne erst ab 5,8 (davor doppelt) · Gabel nur 12,8–13,8 (danach fliegt das Stück)
#   ChiliCheesePommes      Käsesoße nur 0,05–1,05 oder 1,3–2,3 (dazwischen wandert der Topf) · Jalapeños nur bis 12,05 (danach Ruck im Bild) · Gabel nur 13,55–14,8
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
L80 = [0.0, 0.10, 0.80, 0.90]      # rechter Rand 20 % weg
P = {
 # Teig fließt in die Form · Haferflocken gleiten in die Schüssel (zwei Teile) · Schneebesen · Teig näher · Walnüsse · Ofen · Scheiben · Scheiben näher
 "BananenbrotOhneMehl": {"D": [s(7.8, 10.05, 3), s(2.55, 4.8, 7), s(3.3, 4.8, 12, crop=NAH), s(5.05, 6.3, 13), s(8.3, 10.05, 17, crop=NAH), s(10.55, 12.05, 19), s(12.55, 14.8, zeit=11.67),
                               s(1.05, 2.3, zeit=13.1), s(1.05, 2.3, ENDE, crop=NAH)]},
 # Guss fließt über die Kirschen · Tortenheber zieht ein Stück heraus · Löffel drückt den Teig flach · Kirschen · Guss näher · Ofen · Stück näher · Gabel näher
 "KirschSchmandKuchen": {"D": [s(0.3, 2.3, 4), s(11.05, 12.3, 9), s(4.05, 4.8, 12), s(5.05, 6.3, 14), s(0.55, 2.3, 16, crop=NAH), s(8.55, 9.55, 17), s(10.55, 12.3, zeit=10.4, crop=NAH),
                               s(12.55, 14.05, ENDE, crop=NAH)]},
 # Eier fließen aufs Blech · Ofen · Eier näher · Schinken und Paprika · Käse · Ofen näher · Frühlingszwiebeln · Pfannenwender zieht ein Stück heraus · dasselbe näher
 "BlechOmelett": {"D": [s(0.05, 2.05, 3), s(8.05, 9.55, 6), s(0.3, 2.05, 10, crop=NAH), s(2.55, 4.8, 14), s(5.8, 7.05, 16), s(8.3, 9.3, 17, crop=NAH), s(10.3, 12.05, 19),
                        s(12.55, 14.8, zeit=11.45), s(12.8, 14.8, ENDE, crop=NAH)]},
 # Ofen · Pinsel · Rosinen gleiten in die Schüssel · Holzlöffel rührt · Pinsel · Ofen näher · Gabel öffnet ein Brötchen · dasselbe näher
 "RosinenQuarkBroetchen": {"D": [s(10.05, 12.3, 3), s(7.55, 9.8, 7), s(2.8, 4.8, 12), s(5.05, 5.8, 13, crop=L80), s(8.3, 9.8, 16, crop=NAH), s(10.55, 12.3, 18, crop=NAH), s(12.55, 14.8, zeit=12.06),
                                 s(12.8, 14.8, ENDE, crop=NAH)]},
 # Ofen · Löffel bricht die Kruste · Brötchenwürfel · Schinken und Frühlingszwiebeln · Eiermilch · Käse · Ofen näher · Nachdreh: Löffel hebt eine Portion · Portion auf dem Teller
 "BroetchenAuflauf": {"D": [s(12.55, 14.8, 3), s(0.05, 1.05, 7), s(2.8, 4.8, 9), s(5.05, 7.3, 13), s(7.55, 9.8, 15), s(10.55, 12.05, 17), s(13.05, 14.8, 19, crop=NAH),
                            s(15.3, 17.55, zeit=12.81), s(20.3, 22.3, ENDE)]},
 # Soße fließt in die Pfanne · Soße blubbert · Fleisch · Paprika · Zwiebeln · Soße näher · blubbert näher · Löffel gibt Schaschlik auf den Teller · dasselbe näher
 "SchaschlikPfanne": {"D": [s(0.05, 2.3, 4), s(9.8, 11.3, 7), s(3.05, 4.8, 9), s(5.9, 6.8, 11), s(7.8, 9.3, 13), s(0.3, 2.3, 15, crop=NAH), s(10.55, 12.3, 17, crop=NAH),
                            s(12.8, 14.8, zeit=11.44), s(13.05, 14.8, ENDE, crop=NAH)]},
 # Brühe fließt über die Spaghetti · Soße blubbert näher · Hack · passierte Tomaten · Spaghetti gleiten hinein · Brühe näher · Parmesan · Parmesan näher
 "OnePotBolognese": {"D": [s(7.55, 9.8, 3), s(10.55, 12.55, 8, crop=NAH), s(2.55, 4.05, 10), s(5.55, 7.05, 13), s(1.3, 2.3, 15), s(8.3, 9.8, 17, crop=NAH),
                           s(12.8, 14.8, zeit=11.7), s(12.8, 14.8, ENDE, crop=NAH)]},
 # Gnocchi gleiten in die Form · Ofen · Tomatensoße · Kirschtomaten und Mozzarella · Ofen näher · Basilikum · Löffel bricht den Mozzarella · dasselbe näher
 "GnocchiCaprese": {"D": [s(2.55, 4.8, 5), s(10.55, 12.05, 10), s(5.3, 7.05, 12), s(7.55, 9.8, 16), s(11.3, 12.05, 17, crop=NAH), s(12.8, 14.3, 19), s(0.05, 2.3, zeit=11.19),
                          s(0.3, 2.3, ENDE, crop=NAH)]},
 # Schokoteig fließt in die Form · Gabel nimmt ein Stück ab · Schneebesen · Teig näher · Birnenhälften · Ofen · Tortenheber zieht ein Stück heraus · dasselbe näher
 "BirneHeleneKuchen": {"D": [s(0.05, 2.3, 4), s(12.8, 13.8, 7), s(2.55, 3.55, 9), s(0.55, 2.3, 13, crop=NAH), s(5.8, 7.3, 16), s(8.3, 9.3, 17), s(10.55, 12.55, zeit=10.77),
                             s(10.8, 12.55, ENDE, crop=NAH)]},
 # Ofen · Käsesoße fließt · Kartoffelstifte aufs Blech · Ofen näher · Käsesoße (erster Teil) · Jalapeños und Frühlingszwiebeln · dasselbe näher · Gabel zieht eine Pommes heraus · dasselbe näher
 "ChiliCheesePommes": {"D": [s(5.05, 7.3, 4), s(1.3, 2.3, 8), s(3.05, 4.8, 11), s(6.05, 7.3, 13, crop=NAH), s(0.05, 1.05, 15), s(10.05, 12.05, 19), s(10.8, 12.05, zeit=11.7, crop=NAH),
                             s(13.55, 14.8, zeit=12.92), s(13.55, 14.8, ENDE, crop=NAH)]}}
ERST = {"BananenbrotOhneMehl": {"D": "Teig fließt in die Form"}, "KirschSchmandKuchen": {"D": "Guss fließt über die Kirschen"}, "BlechOmelett": {"D": "Eier fließen aufs Blech"},
        "RosinenQuarkBroetchen": {"D": "Ofen"}, "BroetchenAuflauf": {"D": "Ofen"}, "SchaschlikPfanne": {"D": "Soße fließt in die Pfanne"},
        "OnePotBolognese": {"D": "Brühe fließt über die Spaghetti"}, "GnocchiCaprese": {"D": "Gnocchi gleiten in die Form"}, "BirneHeleneKuchen": {"D": "Schokoteig fließt in die Form"},
        "ChiliCheesePommes": {"D": "Ofen"}}
ROH2 = {"BroetchenAuflauf": "trjan/roh/BroetchenAuflauf_N1.mp4"}
def jobs(namen=None):
    T = json.load(open(HIER + "/trj06_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j06",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj06_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
