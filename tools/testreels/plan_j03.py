# -*- coding: utf-8 -*-
# Schnittplan Januar-Test-Reels, Paket J03 (für Mi 6.1.2027) für tools/testreels/fassungen.py: 10 Probe-Reels, jedes Gericht nur EINMAL.
#   8× D (Hitze oder Handlung zuerst) · 2× F (fertiges Gericht zuerst), alle mit Stimme, Untertiteln und zwei kurzen Zeilen oben.
# „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt; „zeit“ = Sekunde im fertigen Reel. Stimm-Links stehen in einer privaten Datei (nicht im Repo).
#   python3 plan_j03.py > plan_j03.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
# Rohvideos: HF trjan/roh/<Name>.mp4 (alle am Do 31.12.2026 auf dem 60er-Bogen gesichtet). Was ich weglasse („Keine KI-Fehler“):
#   HaehnchenGyrosBlech  Wender nur 0,05–0,8 (danach stehen Streifen hochkant, Wender als schwarzes Rechteck) · Ofen erst ab 8,8 (Schatten in der Scheibe) · Klecks nur bis 14,3 (Löffel fliegt)
#   MaultaschenAuflauf   Löffel nur bis 13,55 (danach hebt sich die Portion ohne sichtbaren Löffel)
#   KartoffelEcken       Wender nur 12,55–13,3 (danach Wender riesig, weißes Teil am Rand)
#   SchupfnudelPfanne    Petersilie erst ab 11,05 (davor Rosa am oberen Rand)
#   BurgerNudelsalat     Soße nur 1,55–2,3 (davor zweiter Strahl) · Misch-Szene gar nicht (zwei Löffel, unscharf) · Hack in der Pfanne nicht benutzt (noch rosa) · dafür Nachdreh N1 (Soßen-Zutaten, Gabel)
#   HackbaellchenToskana Wenden nur 3,05–4,3 (danach zwei Pfannenwender) · Löffel erst ab 13,3 (davor zwei Stiele) · Rühr-Szene nicht benutzt
#   KohlrouladenAuflauf  Löffel nur bis 13,55 (danach schwebt die Portion)
#   Griessschnitten      Wenden nur 0,05–0,85 (danach Wender schwarz) · Zimt nur bis 8,8 (roter Punkt) · Apfelmus erst ab 10,55 · Gabel nur 12,55–13,8 und 14,3–14,8 (dazwischen zweites Besteck)
#   QuarkPfannkuchenOfen Beerensoße nur bis 12,05 (Löffel in der Ecke) · Gabel nur 12,55–13,3, Stück 14,05–14,8
#   Zitronenkuchen       Schneebesen erst ab 6,05 (davor unverrührt, Sprung) · Gabel nur 12,55–13,55, Stück 14,05–14,8 (dazwischen springt die Gabel)
# Erste Einstellung höchstens 2–3 s und Bewegung ab dem ersten Bild (Kev 29.12.); keine Szene über 1,3-fach gedehnt; Schluss immer das fertige Gericht.
# Gabel → Stück (gleiche Einstellung, Sprung im Rohvideo): das Stück kommt näher (Ausschnitt), damit der Schnitt gewollt aussieht.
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
P = {
 # Ofen · Wender schiebt · Gewürz rieselt · Paprika und Zwiebeln · Gurke ins Joghurt · Ofen näher · Tzatziki-Klecks · Klecks näher
 "HaehnchenGyrosBlech": {"D": [s(8.8, 10.05, 2), s(0.05, 0.8, 3), s(2.55, 4.8, 9), s(5.05, 7.3, 13), s(10.3, 12.3, 19), s(9.0, 10.05, zeit=10.2, crop=NAH),
                               s(12.55, 14.3, zeit=12.0), s(13.2, 14.3, ENDE, crop=NAH)]},
 # Ofen · Löffel näher · Scheiben rutschen · Lauch · Eiermilch · Käse · Ofen näher · Löffel · Löffel näher
 "MaultaschenAuflauf": {"D": [s(10.3, 12.05, 2), s(12.3, 13.55, 6, crop=NAH), s(0.05, 2.3, 9), s(2.55, 4.8, 11), s(5.3, 7.3, 14), s(7.8, 10.05, 19),
                              s(10.5, 12.05, zeit=10.3, crop=NAH), s(12.3, 13.55, zeit=11.6), s(12.6, 13.55, ENDE, crop=NAH)]},
 # Ofen · Wender · Paprika rieselt · wenden · aufs Blech · Ecke dippen · Ofen näher · Ecke dippen näher
 "KartoffelEcken": {"D": [s(10.3, 12.05, zeit=1.6), s(12.55, 13.3, 3), s(2.8, 4.8, 7), s(5.3, 7.3, 12), s(7.8, 9.8, 15), s(0.05, 2.55, 19),
                          s(10.6, 12.05, zeit=11.2, crop=NAH), s(0.3, 2.55, ENDE, crop=NAH)]},
 # wenden in der Pfanne · Gabel näher · Schupfnudeln in die Pfanne · Sauerkraut · mischen · Petersilie · wenden näher · Gabel
 "SchupfnudelPfanne": {"D": [s(0.05, 2.3, 3), s(12.3, 14.8, 6, crop=NAH), s(2.55, 4.8, 9), s(5.05, 7.3, 13), s(7.55, 9.8, zeit=8.6), s(11.05, 12.05, 17),
                             s(0.3, 2.3, zeit=11.6, crop=NAH), s(12.3, 14.8, ENDE)]},
 # Sesam auf den fertigen Salat · Sesam näher · Hack auf die Nudeln · Gurken und Tomaten · Nachdreh: Ketchup und Senf gleiten auf den Joghurt · Soße über den Salat · Nachdreh: Gabel hebt einen Bissen · Sesam
 # (Nachdreh BurgerNudelsalat_N1 = zweites Rohvideo, Zeiten + 15,0: Soßen-Zutaten 15,8–18,8 · Gabel 20,3–23,0)
 "BurgerNudelsalat": {"F": [s(13.05, 14.8, zeit=1.4), s(13.6, 14.8, 3, crop=NAH), s(5.3, 7.3, 6), s(7.55, 9.8, 11), s(15.8, 18.8, 18), s(1.55, 2.3, 19),
                            s(20.3, 23.0, zeit=12.6), s(13.05, 14.8, ENDE)]},
 # Soße gießen · Löffel teilt Bällchen näher · Bällchen wenden · Soße näher · Spinat · Parmesan · Parmesan näher · Löffel teilt Bällchen
 "HackbaellchenToskana": {"D": [s(0.05, 2.3, 2), s(13.3, 14.8, 5, crop=NAH), s(3.05, 4.3, 7), s(0.05, 2.3, 13, crop=NAH), s(5.3, 7.3, 15), s(10.3, 12.3, 17),
                                s(10.5, 12.3, zeit=11.45, crop=NAH), s(13.3, 14.8, ENDE)]},
 # Ofen · Löffel näher · Kohl in die Pfanne · Hack-Soße auf den Kohl · Passata · Käse · Ofen näher · Löffel · Löffel näher
 "KohlrouladenAuflauf": {"D": [s(10.05, 12.05, 3), s(12.3, 13.55, 7, crop=NAH), s(2.55, 4.8, 11), s(0.05, 2.3, zeit=6.3), s(5.3, 7.3, 15), s(7.55, 9.8, 19),
                               s(10.4, 12.05, zeit=10.75, crop=NAH), s(12.3, 13.55, zeit=12.05), s(12.6, 13.55, ENDE, crop=NAH)]},
 # bräunen im Zeitraffer · wenden · Grießbrei in die Form · bräunen näher · Zimt · Apfelmus · Apfelmus näher · Gabel · Gabel näher · Stück nah
 "Griessschnitten": {"D": [s(5.05, 7.3, zeit=1.9), s(0.05, 0.85, 6), s(2.8, 4.8, 11), s(5.05, 7.3, 16, crop=NAH), s(7.55, 8.8, zeit=8.3), s(10.55, 11.55, 20),
                           s(10.55, 11.55, zeit=10.68, crop=NAH), s(12.55, 13.8, zeit=12.13), s(12.7, 13.8, zeit=13.23, crop=NAH), s(14.3, 14.8, ENDE)]},
 # Ofen · Rolle anheben näher · Quark verstreichen · Guss über die Rollen · Rolle anheben · Beerensoße · Beerensoße näher · Gabel · Stück mit Füllung
 "QuarkPfannkuchenOfen": {"D": [s(7.55, 9.8, 4), s(0.05, 1.8, 8, crop=NAH), s(2.55, 4.8, 12), s(5.05, 7.3, 16), s(0.05, 1.8, 18), s(10.05, 12.05, 20),
                                s(10.3, 12.05, d=1.85, crop=NAH), s(12.55, 13.3, d=0.95), s(14.05, 14.8, ENDE, crop=NAH)]},
 # Guss läuft · Gabel näher · Zitronenabrieb · Schneebesen · Teig in die Form · Ofen · Guss · Guss näher · Gabel · Stück
 "Zitronenkuchen": {"F": [s(0.05, 2.55, 3), s(12.55, 13.55, 5, crop=NAH), s(2.8, 4.8, zeit=4.7), s(6.05, 7.3, zeit=5.95), s(7.8, 9.55, zeit=6.95), s(10.05, 11.8, 17), s(0.05, 2.55, d=1.75),
                          s(0.8, 2.55, d=1.7, crop=NAH), s(12.55, 13.55, d=1.25), s(14.05, 14.8, ENDE, crop=NAH)]}}
ERST = {"HaehnchenGyrosBlech": {"D": "Ofen"}, "MaultaschenAuflauf": {"D": "Ofen"}, "KartoffelEcken": {"D": "Ofen"}, "SchupfnudelPfanne": {"D": "Schupfnudeln werden gewendet"},
        "BurgerNudelsalat": {"F": "Sesam auf den fertigen Salat"}, "HackbaellchenToskana": {"D": "Soße wird angegossen"}, "KohlrouladenAuflauf": {"D": "Ofen"},
        "Griessschnitten": {"D": "Bräunen im Zeitraffer"}, "QuarkPfannkuchenOfen": {"D": "Ofen"}, "Zitronenkuchen": {"F": "Guss läuft über den Kuchen"}}
ROH2 = {"BurgerNudelsalat": "trjan/roh/BurgerNudelsalat_N1.mp4"}
def jobs(namen=None):
    T = json.load(open(HIER + "/trj03_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j03",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj03_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
