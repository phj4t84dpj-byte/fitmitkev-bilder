# -*- coding: utf-8 -*-
# Schnittplan Januar-Test-Reels, Paket J02 (für Di 5.1.2027) für tools/testreels/fassungen.py: 10 Probe-Reels, jedes Gericht nur EINMAL.
#   5× D (Hitze oder Handlung zuerst) · 5× F (fertiges Gericht zuerst), alle mit Stimme, Untertiteln und zwei kurzen Zeilen oben.
# „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt; „zeit“ = Sekunde im fertigen Reel. Stimm-Links stehen in einer privaten Datei (nicht im Repo).
#   python3 plan_j02.py > plan_j02.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
# Rohvideos: HF trjan/roh/<Name>.mp4 (alle am Do 31.12.2026 auf dem 60er-Bogen gesichtet). Was ich weglasse oder beschneide („Keine KI-Fehler“):
#   LahmacunWrap     Bestreichen nur 1,05–2,3 (bei 1,05 ist plötzlich alles bedeckt) · Stück heben nur bis 13,8 (danach schwebt das Stück ohne Wender)
#   ChiliCheeseNuggets  Ofen erst ab 7,8 (davor dunkles Teil im Bild) · Dippen nur bis 13,8 (danach schwebt das Nugget)
#   Pizzabroetchen   Teig rühren nur 2,55–3,55 (ab 3,8 roter Streifen am unteren Rand)
#   OfenPfannkuchen  Zimt nur mit oben 22 % weg (das Sieb schwebt ohne Halter) · Messer-Szene nicht benutzt (Zeichen auf der Klinge), erst ab 11,3 der Wender
#   Nussecken        Verstreichen nur 2,55–3,3 und 4,05–4,8 (dazwischen Fingerkuppe am Rand) · Schneiden nur 8,8–9,8 (davor Zeichen auf der Klinge)
#   MilchreisOfen    Zimt oben 15 % weg und nur der Anfang (bei 11,55 kleiner roter Punkt am oberen Rand)
#   Eiersalat        Streichen nur 0,05–1,05 (danach fliegt der Löffel hoch) · Joghurtsoße nur bis 7,05 · Rühren nur 8,3–9,8 (davor springt der Löffel)
#   RuebliBowl       Rühren nur 5,3–6,05 (danach Hand am Rand, später Finger unten links)
# Erste Einstellung höchstens 2–3 s und Bewegung ab dem ersten Bild (Kev 29.12.); keine Szene über 1,3-fach gedehnt; Schluss immer das fertige Gericht.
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
OB22 = [0.11, 0.22, 0.89, 1.0]      # oben 22 % weg (schwebendes Sieb)
OB15 = [0.075, 0.15, 0.925, 1.0]    # oben 15 % weg
RO88 = [0.12, 0.0, 1.0, 0.88]       # links und unten 12 % weg (Fingerkuppe unten links)
LU88 = [0.0, 0.12, 0.88, 1.0]       # oben und rechts 12 % weg (Fingerkuppe am Löffelstiel oben rechts)
P = {
 # Ofen-Zeitraffer · Stück heben näher · Hack mischen · bestreichen · Ofen näher · Tomaten und Zwiebeln · Joghurtsoße · Stück heben · Joghurtsoße näher (fertig belegt)
 "LahmacunWrap": {"D": [s(5.05, 7.3, 4), s(12.55, 13.8, 7, crop=NAH), s(3.8, 4.8, 9), s(1.05, 2.3, 11), s(5.9, 7.0, 13, crop=NAH), s(7.55, 9.0, 16), s(10.3, 11.8, 18),
                        s(12.55, 13.8, zeit=10.3), s(10.3, 12.3, ENDE, crop=NAH)]},
 # Nugget aufbrechen (Käsefäden) · Ofen · mischen · mischen 2 · Käsefäden näher · Brösel · Ofen näher · Wender · dippen
 "ChiliCheeseNuggets": {"F": [s(0.05, 1.6, 1), s(7.8, 9.1, 3), s(2.8, 4.05, 6), s(4.3, 5.05, zeit=5.0), s(0.9, 2.55, 10, crop=NAH), s(5.3, 6.5, 13), s(7.8, 9.8, 18, crop=NAH),
                              s(10.05, 12.3, zeit=12.0), s(12.55, 13.8, ENDE)]},
 # auseinanderziehen (Käsefäden) · Ofen · Teig rühren · Käsefäden näher · bestreichen · Ofen näher · dippen · noch einmal bestreichen · dippen näher
 "Pizzabroetchen": {"F": [s(0.05, 2.3, 4), s(7.55, 9.0, 7), s(2.55, 3.55, 9), s(0.6, 2.0, 11, crop=NAH), s(5.05, 6.6, 14), s(8.2, 9.8, 17, crop=NAH), s(12.8, 14.3, 19),
                          s(10.05, 12.3, zeit=13.0), s(12.8, 14.3, ENDE, crop=NAH)]},
 # Ofen-Zeitraffer · Stück heben näher · Teig gießen · Äpfel · Ofen näher · Zimt (oben beschnitten) · Wender · Stück heben
 "OfenPfannkuchen": {"D": [s(5.05, 6.8, 3), s(12.55, 13.8, 7, crop=NAH), s(0.05, 1.6, 12), s(2.8, 4.3, 14), s(5.8, 7.3, 16, crop=NAH), s(7.55, 8.7, 18, crop=OB22),
                           s(11.3, 12.3, zeit=9.3), s(12.55, 14.8, ENDE)]},
 # Ecke heben · Schokolade näher · Nussmasse verstreichen · verstreichen 2 · Ofen · schneiden · Schokolade · Ecke heben näher · Teller
 "Nussecken": {"F": [s(0.05, 2.3, 4), s(10.8, 12.05, 7, crop=NAH), s(2.55, 3.3, zeit=4.1), s(4.05, 4.8, zeit=4.95, crop=LU88), s(5.05, 6.8, 13), s(8.8, 9.8, 16), s(10.05, 11.8, 20),
                     s(0.4, 2.3, zeit=11.1, crop=NAH), s(12.3, 14.8, ENDE)]},
 # Ofen-Zeitraffer · Löffel sticht ein näher · Reis schütten · Milch gießen · Ofen näher · Zimt (oben beschnitten) · Löffel sticht ein · Löffel heben
 "MilchreisOfen": {"D": [s(5.05, 7.3, 3), s(7.55, 8.8, 7, crop=NAH), s(0.05, 1.3, 11), s(2.55, 4.5, 16), s(6.1, 7.3, 18, crop=NAH), s(10.3, 11.3, 20, crop=OB15),
                         s(7.55, 9.5, zeit=10.3), s(12.55, 14.8, ENDE)]},
 # Löffel zieht Käsefäden · rühren · Hack in der Pfanne · Tomaten dazu · Nudelplatten fallen · Frischkäse-Kleckse · Käse rieselt · Käse näher · Löffel mit Käsefäden näher
 "PfannenLasagne": {"D": [s(12.55, 14.6, 3), s(5.3, 7.0, 7), s(2.55, 3.35, 9), s(3.35, 4.8, 13), s(0.05, 1.7, 15), s(7.8, 8.9, zeit=8.95), s(10.3, 11.5, 19),
                          s(10.9, 12.3, zeit=11.5, crop=NAH), s(12.55, 14.8, ENDE, crop=NAH)]},
 # aufs Brot streichen · rühren · Joghurtsoße · Gurken fallen · Gurken 2 · rühren näher · Schnittlauch · streichen näher · Schnittlauch näher · fertiges Brot
 "Eiersalat": {"F": [s(0.05, 1.05, 1), s(8.3, 9.5, 3), s(5.05, 6.5, 7), s(2.55, 3.7, 10), s(3.7, 4.8, zeit=6.1), s(8.5, 9.8, 15, crop=NAH), s(10.05, 11.1, 17),
                     s(0.05, 1.05, 20, crop=NAH), s(10.8, 12.3, zeit=11.2, crop=NAH), s(12.55, 14.8, ENDE)]},
 # Löffel in den Kuchen · Möhren fallen · Möhren 2 · rühren · Teig in die Form · Ofen · Frischkäse verstreichen · Ofen näher · Löffel in den Kuchen näher
 "RuebliBowl": {"F": [s(0.05, 2.3, 4), s(2.55, 3.6, 6), s(3.6, 4.8, zeit=4.7), s(5.3, 6.05, 11, crop=RO88), s(7.8, 8.7, 12), s(10.3, 11.1, 13), s(12.55, 14.8, 17),
                      s(10.6, 12.3, zeit=11.1, crop=NAH), s(0.05, 2.3, ENDE, crop=NAH)]},
 # Ofen-Zeitraffer · Löffel übergießt näher · Soße über das Hähnchen · Soße näher · Paprika fällt · Käse rieselt · Ofen näher · Gabel auf dem Teller (Reis) · Löffel übergießt · Teller näher
 "PaprikaSahneHaehnchen": {"D": [s(7.55, 9.3, 1), s(10.3, 11.6, 3, crop=NAH), s(0.05, 1.3, 7), s(0.5, 2.3, 10, crop=NAH), s(2.55, 3.9, 12), s(5.05, 6.1, 14),
                                 s(8.9, 10.05, 18, crop=NAH), s(12.8, 14.1, 20), s(10.3, 12.3, zeit=12.8), s(12.8, 14.8, ENDE, crop=NAH)]}}
ERST = {"LahmacunWrap": {"D": "Ofen-Zeitraffer"}, "ChiliCheeseNuggets": {"F": "Nugget wird aufgebrochen"}, "Pizzabroetchen": {"F": "Brötchen wird auseinandergezogen"},
        "OfenPfannkuchen": {"D": "Ofen-Zeitraffer"}, "Nussecken": {"F": "Ecke wird gehoben"}, "MilchreisOfen": {"D": "Ofen-Zeitraffer"}, "PfannenLasagne": {"D": "Löffel zieht Käsefäden"},
        "Eiersalat": {"F": "Eiersalat aufs Brot"}, "RuebliBowl": {"F": "Löffel sticht in den Kuchen"}, "PaprikaSahneHaehnchen": {"D": "Ofen-Zeitraffer"}}
def jobs(namen=None):
    T = json.load(open(HIER + "/trj02_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": HF + f"trjan/roh/{n}.mp4", "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j02",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj02_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
