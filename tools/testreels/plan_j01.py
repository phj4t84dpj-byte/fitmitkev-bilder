# -*- coding: utf-8 -*-
# Schnittplan Januar-Test-Reels, Paket J01 (für Mo 4.1.2027) für tools/testreels/fassungen.py: 10 Probe-Reels, jedes Gericht nur EINMAL.
#   7× D (Hitze oder Handlung zuerst) · 3× F (fertiges Gericht zuerst), alle mit Stimme, Untertiteln und zwei kurzen Zeilen oben.
# „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt; „zeit“ = Sekunde im fertigen Reel. Stimm-Links stehen in einer privaten Datei (nicht im Repo).
#   python3 plan_j01.py > plan_j01.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
# Rohvideos: HF trjan/roh/<Name>.mp4 (alle am Do 31.12.2026 auf dem 60er-Bogen gesichtet). Was ich weglasse oder beschneide („Keine KI-Fehler“):
#   KnusperGnocchi   Schütten nur 0,05–1,05 (bei 1,3 evtl. Fingerkuppe oben rechts) · Wender nur 7,55–8,3 (danach springt er) · Dip rühren nur 10,05–11,05 (danach rosa am oberen Rand)
#   Quarkkeulchen    Rühren nur 6,55–7,3 und oben beschnitten (rosa am Rand) · Gabel näher nur bis 13,75 (danach Bildwechsel im Rohvideo = 2 Blitz-Bilder) · Teig in die Pfanne nur bis 1,45 (danach fliegt der Löffel weg)
#   EiBroetchen      Eigelb anstechen nur 0,05–1,8 (danach hebt der Löffel einen Faden an den Rand)
#   PfannkuchenRolle Bestreichen nur 0,05–1,05 (danach wirkt es kurz wie zwei Messer)
#   Klopse           Teilen 0,05–1,05 und 1,55–2,3 (Löffel springt bei 1,3) · Kapern nur bis 11,55
#   QuarkWaffeln     Szene 1 des Rohvideos NICHT benutzt (Waffel schwebt); Anfang = Teig aufs Eisen · Rühren nur 6,3–7,55
#   JoghurtKuchen    Rühren nur 5,05–6,3 · Rezept hat 3 Eier (im Bild 3 Eigelb)
#   SchwarzwaelderBowl  Teig rühren nicht benutzt (Finger am Rand) · Kirschen nur 10,05–11,3
# Erste Einstellung höchstens 2–3 s und Bewegung ab dem ersten Bild (Kev 29.12.); keine Szene über 1,3-fach gedehnt.
import json, sys, os
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
HIER = os.path.dirname(os.path.abspath(__file__))
def s(a, b, bis=None, halt="ganz", crop=None, d=None, zeit=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("d", d), ("zeit", zeit), ("halt", halt), ("crop", crop)):
        if v is not None: p[k] = v
    return p
E, ENDE, AN = "ende", "ende", "anfang"
NAH = [0.10, 0.16, 0.90, 0.96]   # zweite Verwendung einer Szene, näher heran
OBEN = [0.08, 0.16, 0.92, 1.0]   # oberen Rand wegschneiden (Finger)
P = {
 # Ofen-Zeitraffer · Gnocchi aufs Blech · Parmesan · Wender · Dip rühren · Gabel taucht in den Dip · Ofen näher · Gabel im Dip näher
 "KnusperGnocchi": {"D": [s(5.05, 7.3, 3), s(0.05, 1.05, 6), s(2.55, 4.8, 13), s(7.55, 8.3, zeit=6.4), s(10.05, 11.05, zeit=7.3), s(12.55, 14.05, 19),
                          s(5.4, 7.3, zeit=10.9, crop=NAH), s(12.55, 14.05, ENDE, "ganz", NAH)]},
 # Ofen-Zeitraffer · Löffel mit Käsefäden näher · Tortellini in die Form · Soße · Frischkäse-Kleckse · Käse · Ofen näher · Löffel mit Käsefäden
 "TortelliniAuflauf": {"D": [s(10.05, 11.8, 1), s(12.05, 13.3, 3, "ganz", NAH), s(0.05, 2.3, 8), s(3.3, 4.6, 10), s(5.55, 7.3, 12), s(7.8, 9.8, 19),
                             s(10.4, 11.8, 23, "ganz", NAH), s(12.05, 14.8, ENDE)]},
 # Wenden in der Pfanne · Gabel näher · Mehl · Rühren (oben beschnitten) · Teig in die Pfanne · Wenden näher · Apfelmus · Apfelmus näher · Gabel
 "Quarkkeulchen": {"D": [s(7.55, 9.2, zeit=1.75), s(12.55, 13.75, 5, "ganz", NAH), s(3.0, 4.8, 10), s(6.55, 7.3, 11, "ganz", OBEN), s(0.05, 1.45, 16), s(8.2, 9.8, 18, "ganz", NAH),
                         s(10.3, 12.3, 20), s(11.3, 12.3, 24, "ganz", NAH), s(12.55, 14.8, ENDE)]},
 # Eigelb läuft · Ofen · Schinken · Käse · Ei · Ofen näher · Eigelb näher · Schnittlauch
 "EiBroetchen": {"F": [s(0.05, 1.8, 3), s(10.55, 12.05, 6), s(3.4, 4.5, zeit=4.35), s(5.8, 7.0, 10), s(7.55, 8.8, 13), s(10.55, 12.05, 18, "ganz", NAH),
                       s(0.4, 1.8, zeit=8.8, crop=NAH), s(12.3, 14.8, ENDE)]},
 # Ofen-Zeitraffer · Bestreichen · Schinken · Schinken 2 · Rolle in die Form · Käse · Ofen näher · Rolle heben näher · Rolle heben
 "PfannkuchenRolle": {"D": [s(10.05, 12.3, zeit=2.1), s(0.05, 1.05, 5), s(2.55, 3.8, 7), s(4.05, 5.05, 8), s(5.7, 7.3, 12), s(8.0, 9.4, 14), s(10.05, 12.3, 17, "ganz", NAH),
                            s(12.55, 14.0, zeit=10.3, crop=NAH), s(12.55, 14.8, ENDE)]},
 # Ofen-Zeitraffer · Kartoffelscheiben · Zwiebeln und Schinken · Mischen · Wender · Teller näher · Ofen näher · Teller mit Kräuterquark
 "BratkartoffelnBlech": {"D": [s(7.55, 10.05, 3), s(0.6, 2.0, 5), s(2.55, 4.8, 8), s(5.3, 7.3, 13), s(10.3, 12.3, 15, AN), s(12.8, 14.8, 17, "ganz", NAH),
                               s(8.3, 10.05, zeit=11.0, crop=NAH), s(12.8, 14.8, ENDE)]},
 # Klops teilen · Soße über die Klopse näher · roher Klops in die Brühe · Schaumkelle · Soße rühren · Kapern · Klops teilen 2 · Schaumkelle näher · Soße über die Klopse
 "KoenigsbergerKlopse": {"F": [s(0.05, 1.05, zeit=1.2), s(12.55, 14.0, 4, "ganz", NAH), s(2.55, 4.1, zeit=3.95), s(5.3, 7.0, 10), s(7.8, 9.5, zeit=6.5), s(10.05, 11.55, zeit=8.3),
                               s(1.55, 2.3, 19), s(5.3, 7.0, zeit=10.6, crop=NAH), s(12.55, 14.55, ENDE)]},
 # Teig aufs Eisen · Beeren näher · Hafermehl · Rühren · Teig aufs Eisen näher · Beeren · Gabel nah · Stück heben · Beeren näher
 "QuarkWaffeln": {"D": [s(7.8, 10.05, 3), s(10.8, 12.1, 5, "ganz", NAH), s(2.55, 4.8, zeit=4.6), s(6.3, 7.55, 12), s(8.3, 10.05, 16, "ganz", NAH), s(10.3, 12.3, 19),
                        s(12.55, 13.3, zeit=10.0), s(13.55, 14.8, zeit=11.4), s(10.9, 12.3, ENDE, "ganz", NAH)]},
 # Stück heben · Eier gleiten in die Schüssel · Rühren · Gießen · Ofen · Stück heben näher · Gabel
 "JoghurtKuchen": {"F": [s(0.05, 2.3, 5), s(2.55, 4.8, 11), s(5.05, 6.3, 12), s(7.9, 9.3, 16), s(10.05, 12.3, 19), s(0.8, 2.0, 23, "ganz", NAH), s(12.55, 14.8, ENDE)]},
 # Löffel hebt Bissen · Teig in die Form · Ofen · Kirschen · Creme · Löffel näher (Schokoraspel) · Ofen näher · Löffel hebt Bissen (Schluss = fertige Form)
 "SchwarzwaelderBowl": {"F": [s(0.05, 2.3, zeit=2.1), s(5.5, 6.8, zeit=3.0), s(8.2, 9.6, 7), s(10.05, 11.3, 9), s(12.8, 14.4, 12), s(0.05, 1.5, 15, "ganz", NAH),
                              s(8.0, 9.8, zeit=9.75, crop=NAH), s(0.05, 2.3, ENDE)]}}
ERST = {"KnusperGnocchi": {"D": "Ofen-Zeitraffer"}, "TortelliniAuflauf": {"D": "Ofen-Zeitraffer"}, "Quarkkeulchen": {"D": "Wenden in der Pfanne"}, "EiBroetchen": {"F": "Eigelb läuft"},
        "PfannkuchenRolle": {"D": "Ofen-Zeitraffer"}, "BratkartoffelnBlech": {"D": "Ofen-Zeitraffer"}, "KoenigsbergerKlopse": {"F": "Klops wird geteilt"}, "QuarkWaffeln": {"D": "Teig aufs Waffeleisen"},
        "JoghurtKuchen": {"F": "Stück wird gehoben"}, "SchwarzwaelderBowl": {"F": "Löffel hebt einen Bissen"}}
def jobs(namen=None):
    T = json.load(open(HIER + "/trj01_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": HF + f"trjan/roh/{n}.mp4", "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j01",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj01_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
