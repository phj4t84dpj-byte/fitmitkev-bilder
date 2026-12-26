# -*- coding: utf-8 -*-
# Schnittplan Sa 2.1.2027 für tools/testreels/fassungen.py: 10 Probe-Reels T171–T180 (jedes Gericht nur EINMAL).
#   5× D (Handlung oder Hitze zuerst) · 5× F (fertiges Gericht zuerst), alle mit Stimme, Untertiteln und zwei kurzen Zeilen oben.
#   Zwei Reste-Fragen (Hähnchen, Berliner) · zwei „ohne Fritteuse“ (Churros, Frühlingsrollen) · ein Neustart-Gericht (Lauch-Schinken-Rollen) ·
#   Würstchen im Schlafrock · Reihe „Klassiker in leicht“ 9 und 10 von 10 (Jagdwurst-Nudeln, Spinat mit Ei) · Schoko-Reste (Crossies) · Wackelpudding.
# „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt; „zeit“ = Sekunde im fertigen Reel. Stimm-Links stehen in einer privaten Datei (nicht im Repo).
#   python3 plan0201.py > plan_0201.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
# Prüfung der Rohvideos VOR dem Schnitt (Sa 26.12.): Übersichten (20 Bilder je Video), sprung_pruefen.py (0 Funde, je 5 Schnitte), Rand-Streifen (oberes Drittel, alle 0,125 s) aller
#   Gieß-, Riesel- und Gleit-Szenen, ganze Bilder der heiklen Stellen. Nirgends eine Hand, keine Schrift, kein kaputtes Geschirr. Was das Bild zeigt, steht im Rezept.
# Was ich beschneide („Keine KI-Fehler“):
#   LauchSchinkenRollen  In der Form liegen 8 Rollen quer und rechts 2 längs (Rezept: 8). Szene deshalb links und näher (LAUCH) und nur der Anfang (5,2–6,4), solange die beiden rechts
#                        außerhalb des Ausschnitts liegen. In der Gieß-Szene wird das Kännchen oben zwischen 8,46 und 9,34 durchscheinend und kommt wieder → oberes Fünftel weg (OHNE_KANNE),
#                        Ausschnitt 8,0–9,6: die Soße läuft von oben ins Bild, ein Kännchen ist nicht zu sehen.
#   SchokoCrossies       Auf dem Blech liegen rund 25 Häufchen (Rezept: 20) → Blech nur näher (NAH), dann sind höchstens 12 im Bild.
#   SpinatEi             Spinat-Topf erst ab 3,3 (davor steht oben im unscharfen Hintergrund ein heller Gegenstand mit orangem Punkt).
#   Wackelpudding        Förmchen-Blech nur näher (NAH; auf dem Blech stehen mehr als die 4 Förmchen des Rezepts). Gestürzter Pudding: die letzten Sekunden der Einstellung (vorher fährt die
#                        Kamera vom leeren Förmchen herüber und der Pudding ist angeschnitten).
#   HaehnchenWrap        Käse-Szene nur bis 6,85 (danach ist die Schale oben aus dem Bild, der Käse fällt noch).
#   BerlinerAuflauf      Himbeer-Szene nur bis 11,06 (Schale oben bis dahin im Bild). Im Ofen-Zeitraffer sinken die Himbeeren langsam in die Eiermilch ein (kein Sprung).
#   Alle anderen         nichts beschnitten.
# Die Zahl dauert gesprochen rund 1,2 s. Der Teller am Schluss beginnt deshalb erst bei „Kalorien“; davor läuft ein früheres Bild noch einmal näher (NAH).
# Gewählte Aufnahmen und Wortzeiten: stimmen_pruefen.py vom 26.12. (alle ≥ 0,88; nur Schreibweisen weichen ab: „Formschichten“, „Lauch schinkenrollen“, „Tomatensauce“).
# Sprecher (Wort-Nummern):
#   Wrap         0 Hähnchen übrig? 2 Mach Knusper-Wraps daraus. 5 Fleisch zupfen, 7 mit Käse und Soße in den Wrap, 14 falten und 16 knusprig braten. 18 Ein Wrap hat nur 475 23 Kalorien.
#   Berliner     0 Berliner übrig? 2 Mach Auflauf daraus. 5 Berliner in Scheiben schneiden, 9 in die Form schichten, 13 Eiermilch und 15 Himbeeren darüber und 18 goldbraun backen. 20 Eine Portion hat nur 325 25 Kalorien.
#   Churros      0 Churros ohne Fritteuse. 3 Brandteig in Streifen aufs Blech spritzen, 9 goldbraun backen, 11 in Zimt und Süße wälzen, 16 dazu Schokosoße. 18 Ein Stück hat nur 80 23 Kalorien.
#   Frühlingsr.  0 Frühlingsrollen ohne Fritteuse. 3 Gemüse kurz anbraten, 6 in Filoteig rollen, 9 dünn einölen 11 und im Ofen knusprig backen. 16 Eine Rolle hat nur 130 21 Kalorien.
#   Lauch        0 Lauch-Schinken-Rollen mit Käse überbacken. 4 Lauch vorkochen, 6 in Schinken wickeln, 9 Käsesoße darüber 11 und im Ofen goldbraun backen. 16 Eine Portion hat nur 375 21 Kalorien.
#   Schlafrock   0 Würstchen im Schlafrock wie früher, nur in leicht. 8 Quark-Teig ausrollen, 10 Würstchen einwickeln 12 und im Ofen goldbraun backen. 17 Ein Stück hat nur 220 22 Kalorien.
#   Jagdwurst    0 Nudeln mit Tomatensoße und Jagdwurst 5 wie früher, nur in leicht. 10 Wurst würfeln und anbraten, 14 Tomatensoße dazu, 16 Nudeln unterheben. 18 Eine Portion hat nur 450 23 Kalorien.
#   Spinat       0 Spinat mit Ei und Kartoffeln 5 wie früher, nur in leicht. 10 Spinat cremig rühren, 13 Kartoffeln kochen, 15 Spiegeleier braten und alles anrichten. 20 Eine Portion hat nur 485 25 Kalorien.
#   Crossies     0 Schokolade übrig? Mach Crossies daraus. 5 Schokolade schmelzen, 7 Cornflakes und Mandeln 10 unterheben, 11 kleine Häufchen setzen und fest werden lassen. 18 Ein Stück hat nur 50 23 Kalorien.
#   Wackelpudd.  0 Wackelpudding mit Vanillesoße wie früher, nur in leicht. 8 Götterspeise anrühren, kalt stellen, 12 stürzen 13 und Vanillesoße 15 darüber gießen. 17 Eine Portion hat nur 60 22 Kalorien.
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
LAUCH = [0.00, 0.14, 0.72, 0.86]   # Lauch-Schinken-Rollen in der Form: linker Teil, die 8 quer liegenden Rollen
OHNE_KANNE = [0.10, 0.20, 0.90, 1.00]   # Gieß-Szene ohne das obere Fünftel (dort wird das Kännchen durchscheinend)
ROH = {}
P = {
 # D: Wrap bräunt in der Pfanne (Zeitraffer) · Anschnitt nah · Teller mit gezupftem Hähnchen · Käse rieselt auf den belegten Wrap · gefaltetes Päckchen · Pfanne näher · Anschnitt näher · Teller
 "HaehnchenWrap": {"D": [s(0.05, 2.45, 2), s(9.95, 12.0, 5, AN), s(2.7, 4.65, 7, AN), s(4.95, 7.4, 14, AN), s(7.7, 9.65, 16, AN), s(0.6, 2.45, 18, E, NAH), s(10.2, 12.0, 23, AN, NAH), s(12.3, 14.95, ENDE, AN)]},
 # D: Ofen-Zeitraffer · Teller · Berliner in Scheiben · Scheiben in der Form · Eiermilch läuft darüber · Himbeeren fallen · Ofen näher · Teller näher · Teller
 "BerlinerAuflauf": {"D": [s(0.05, 2.75, 2), s(11.75, 14.95, 5, AN), s(3.0, 4.9, 9, AN), s(5.2, 6.85, 13, AN), s(7.15, 9.45, zeit=6.75, halt=AN), s(9.75, 11.45, 18, AN), s(0.9, 2.75, 20, E, NAH), s(12.0, 14.95, 25, AN, NAH), s(11.75, 14.95, ENDE, E)]},
 # D: Ofen-Zeitraffer · Blech mit rohen Stangen · Ofen näher · Zimt-Mischung rieselt · Churro in Schokosoße · Haufen nah · Teller
 "Churros": {"D": [s(0.05, 2.85, 3), s(3.15, 5.4, 9, AN), s(1.2, 2.85, 11, E, NAH), s(5.7, 8.2, 16, AN), s(8.5, 10.25, 18, AN), s(10.55, 12.65, 23, AN), s(12.95, 14.95, ENDE, AN)]},
 # D: Ofen-Zeitraffer · Gemüse in der Pfanne · Filoblatt mit Füllung · rohe Rollen auf dem Blech · Ofen näher · Anschnitt · Teller
 "Fruehlingsrollen": {"D": [s(0.05, 2.65, 3), s(2.95, 5.35, 6, AN), s(5.65, 7.3, 9, AN), s(7.6, 9.5, 11, AN), s(0.4, 2.65, 16, "ganz", NAH), s(9.8, 12.0, 21, AN), s(12.3, 14.95, ENDE, AN)]},
 # D: Ofen-Zeitraffer · Brett mit Lauch und Schinken · Rollen in der Form · Käsesoße läuft darüber · Ofen näher · Gratin ganz nah · Teller
 "LauchSchinkenRollen": {"D": [s(0.05, 2.65, 4), s(2.95, 5.0, 6, AN), s(5.2, 7.3, 9, AN, LAUCH), s(8.0, 9.6, 11, AN, OHNE_KANNE), s(0.4, 2.65, 16, "ganz", NAH), s(10.25, 12.3, 21, AN), s(12.6, 14.95, ENDE, AN)]},
 # F: Brett mit fertigen Würstchen · Teig in Streifen · rohe auf dem Blech · Ofen-Zeitraffer · Anschnitt · Teller mit Senf
 "WuerstchenSchlafrock": {"F": [s(0.05, 3.4, 8, AN), s(3.7, 5.35, 10, AN), s(5.65, 7.6, 12, AN), s(7.9, 10.2, 17), s(10.4, 11.8, 22, AN), s(12.1, 14.95, ENDE, AN)]},
 # F: Teller nah · Topf mit fertigen Nudeln und Kochlöffel · Wurstwürfel braten · Tomatensoße läuft in den Topf · Nudeln gleiten hinein · Teller näher · Teller unten
 "JagdwurstNudeln": {"F": [s(0.05, 2.65, 5, AN), s(9.85, 11.95, 10, AN), s(2.95, 5.2, 14, AN), s(5.5, 7.25, 16, AN), s(7.55, 9.55, 18, AN), s(0.4, 2.65, 23, AN, NAH), s(12.25, 14.95, ENDE, AN)]},
 # F: Teller nah · Spiegelei ganz nah · Spinat mit Frischkäse (Zeitraffer) · Kartoffeln kochen · Eier stocken (Zeitraffer) · Teller näher · Teller unten
 "SpinatEi": {"F": [s(0.05, 2.4, 5, AN), s(10.7, 12.4, 10, AN), s(3.3, 5.1, 13), s(5.4, 7.4, 15, AN), s(7.7, 10.4, 20), s(0.3, 2.4, 25, AN, NAH), s(12.7, 14.95, ENDE, AN)]},
 # F: Teller mit Crossies · Schokolade schmilzt (Zeitraffer) · Cornflakes fallen hinein · Masse mit Teigschaber · Häufchen auf dem Blech (näher) · Teller näher · Teller unten
 "SchokoCrossies": {"F": [s(0.05, 2.45, 5, AN), s(2.7, 5.25, 7), s(5.5, 7.4, 10, AN), s(7.7, 9.4, 11, AN), s(9.7, 11.75, 18, AN, NAH), s(0.6, 2.45, 23, AN, NAH), s(12.05, 14.95, ENDE, AN)]},
 # F: Wackelpudding in Vanillesoße nah · Förmchen mit grüner Götterspeise · gestürzt auf dem Teller · Topf mit Vanillesoße · Soße läuft darüber · Teller näher · Teller unten
 "Wackelpudding": {"F": [s(0.05, 3.85, 8, AN), s(4.15, 6.05, 12, AN, NAH), s(6.4, 8.3, 13, E), s(8.6, 10.3, 15, AN), s(10.6, 12.8, 17, AN), s(13.0, 14.95, 22, AN, NAH), s(13.0, 14.95, ENDE, AN)]},
}
ERST = {"HaehnchenWrap": {"D": "Wrap bräunt in der Pfanne"}, "BerlinerAuflauf": {"D": "Ofen-Zeitraffer"}, "Churros": {"D": "Ofen-Zeitraffer"}, "Fruehlingsrollen": {"D": "Ofen-Zeitraffer"},
        "LauchSchinkenRollen": {"D": "Ofen-Zeitraffer"}, "WuerstchenSchlafrock": {"F": "fertige Würstchen im Schlafrock"}, "JagdwurstNudeln": {"F": "Teller mit Jagdwurst-Nudeln"},
        "SpinatEi": {"F": "Teller mit Spinat, Ei und Kartoffeln"}, "SchokoCrossies": {"F": "Teller mit Crossies"}, "Wackelpudding": {"F": "Wackelpudding in Vanillesoße"}}
def roh(n):
    r = ROH.get(n, n)
    return [HF + f"testreels0201/roh/{x}.mp4" for x in r] if isinstance(r, list) else HF + f"testreels0201/roh/{r}.mp4"
def jobs(namen=None):
    T = json.load(open(HIER + "/tr0201_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": roh(n), "voice": None, "text": T[n]["sprecher"], "ziel": "testreels0201",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__":
    T = json.load(open(HIER + "/tr0201_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
