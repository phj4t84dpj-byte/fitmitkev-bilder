# -*- coding: utf-8 -*-
# Schnittplan Mi 30.12.2026 für tools/testreels/fassungen.py: 10 Probe-Reels T141–T150 (jedes Gericht nur EINMAL, wie am So 27.12. bis Di 29.12.).
#   5× D (Handlung oder Hitze zuerst) · 5× F (fertiges Gericht zuerst), alle mit Stimme, Untertiteln und kurzer Frage oben.
# „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt. Stimm-Links stehen in einer privaten Datei (nicht im Repo).
#   python3 plan3012.py > plan_3012.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
# Prüfung der Rohvideos VOR dem Schnitt (Do 24.12.): 60er-Bögen, sprung_pruefen.py, Rand-Lupe „o“/„r“ und Lupe im vollen Bild. In den Prompts standen diesmal
#   „slide out of a small plain white bowl whose rim is visible at the top edge“ statt „fall in from above“: an den oberen Rändern war nirgends eine Hand (nur Schalen und Kännchen).
# Was ich in den Rohvideos weglasse oder beschneide („Keine KI-Fehler“):
#   StrammerMax       nichts beschnitten. Ei gleitet aus der Schale in die Pfanne: nur 8,9–9,5 (kurz, für das Wort „Spiegelei“).
#   Bauernfruehstueck Pfannenwender nur 5,3–6,0 (danach dreht sich das Wender-Blatt groß durchs Bild). Schinken und Zwiebeln (8,25–8,45): Fingerkuppe ganz oben am Rand → OB8.
#                     Stocken nur 9,7–10,85: ab 11,1 liegt von einem Bild zum nächsten Schnittlauch auf dem Ei (sprung_pruefen: Sprung bei 11,12).
#                     Endprüfung am fertigen Reel: das Bild danach (11,25–12,1, mit Schnittlauch) läuft NAH. Im gleichen Bildausschnitt sah der Schnitt aus,
#                     als tauche der Schnittlauch aus dem Nichts auf; mit dem näheren Ausschnitt ist es ein neues Bild.
#   Wurstsalat        Wurststreifen nur 3,1–3,9 (im Fallen): danach liegt in der Mitte ein beigefarbenes ausgefranstes Stück (sieht aus wie Wurstpelle); die Schale ist bei 4,8 schlagartig weg.
#                     Käse erst ab 5,25, dann fällt er genau auf diese Stelle.
#                     Endprüfung am fertigen Reel: auch in 3,1–3,9 lag das Stück Pelle schon eine halbe Sekunde gut sichtbar mitten im Bild → die Wurst-Szene ist ganz raus;
#                     „Fleischwurst, Käse,“ läuft über EIN Bild (Käse fällt auf die Wurststreifen, 5,25–6,6 in Originalgeschwindigkeit).
#   GyrosNudelsalat   nichts beschnitten (Löffel, Wender, Schalen und Kännchen sauber).
#   Champignons       Füllen nur 7,35–8,5 (danach schwebt der leere Löffel hoch über der Form). Rühren und Käse streuen sauber.
#   HalloumiPommes    Stifte in den Korb nur 8,8–10,4 (bei 10,8 ist die Schale schlagartig weg). Der Teller am Schluss ist nur 1,65 s lang: Schluss über zwei Bilder (Teller, dann Dip nah).
#   CapreseSpiesse    Brett mit Spießen (6,5–8,4) NICHT benutzt: dort stecken zwei Tomaten je Spieß, auf der Platte und im Rezept ist es eine. Pesto rühren erst ab 9,35
#                     (bei 8,7–9,1 Fingerkuppe am rechten Rand), dazu RE8.
#   ChickenWings      nichts beschnitten (Schale, Kännchen und Honiglöffel ohne Hand; Kännchen und Löffel bewegen sich, springen aber nicht).
#   DattelDip         Rühren nur 10,3–11,4: bei 11,5 springt das Rohvideo auf die fertig verrührte Creme (versteckter Schnitt). Die gelbe Creme danach erst ab 11,85
#                     (bei 11,65–11,7 Fingerkuppe am rechten Rand), dazu RE8.
#   Popcorn           Sieb (9,8–11,95): bei 10,35 und 11,55 Fingerkuppe ganz rechts oben am Siebgriff → RE8.
# Abgleich mit den Stimm-Zeiten (zeiten3012.py, Do 24.12.): keine Szene über 1,4-fach gedehnt, keine unter 0,45 s. Wo der Teller am Schluss zu kurz ist, beginnt er erst bei „nur“ oder
#   „Kalorien“, und davor läuft ein früheres Bild noch einmal näher (NAH). Bei Bauernfrühstück und Chicken Wings ist die erste Rohszene kürzer als die Frage: sie läuft in
#   Originalgeschwindigkeit ("d"), der Rest der Frage über ein zweites Bild.
# Sprecher (Wort-Nummern):
#   Strammer   0 Katerfrühstück an Neujahr? 3 Strammer Max. 5 Brot anrösten, 7 Schinken drauf, 9 Spiegelei 10 drüber und 12 Schnittlauch dazu, mehr braucht es nicht. 18 Ein Brot hat nur 220 Kalorien.
#   Bauern     0 Bauernfrühstück in leicht? 3 Alles aus einer Pfanne. 7 Kartoffeln 8 knusprig braten, 10 Schinken und Zwiebeln dazu, 14 Eier drüber 16 und stocken lassen. 19 Eine Portion hat nur 470 Kalorien.
#   Wurst      0 Wurstsalat wie im Biergarten? 4 Geht auch in leicht. 8 Fleischwurst, 9 Käse, 10 Gewürzgurken und Zwiebeln in Streifen schneiden, 16 Essig-Öl-Dressing drüber, 18 durchziehen lassen. 20 Eine Portion hat nur 245 Kalorien.
#   Gyros      0 Nudelsalat mit Gyros? 3 Schmeckt wie beim Griechen. 7 Hähnchen mit Gyrosgewürz anbraten, 11 Nudeln, 12 Paprika und Gurke dazu, 16 Zaziki-Dressing drüber. 18 Eine Portion hat 21 nur 355 Kalorien.
#   Champ      0 Champignons mal anders? 3 Gefüllt und überbacken. 6 Stiele herausdrehen, 8 Frischkäse mit Schinken und Schnittlauch 13 einfüllen, 14 Käse drüber 16 und goldbraun backen. 19 Ein Stück hat nur 35 Kalorien.
#   Halloumi   0 Pommes aus Käse? 3 Nimm Halloumi. 5 In Stifte schneiden, 8 mit Paprika würzen 11 und im Airfryer 14 goldbraun backen, 16 dazu ein Joghurt-Dip. 19 Eine Portion hat nur 290 24 Kalorien.
#   Caprese    0 Fingerfood ohne Backen? 3 Tomate-Mozzarella-Spieße. 4 Kirschtomate, Basilikum und Mini-Mozzarella 8 aufstecken, 9 etwas Pesto 11 drüber und schon fertig. 15 Ein Spieß hat nur 30 Kalorien.
#   Wings      0 Chicken Wings ohne Fritteuse? 4 Ab in den Airfryer. 8 Flügel mit Paprika, Knoblauch 12 und etwas Öl 15 mischen und 17 knusprig backen. 19 Eine Portion hat 22 nur 370 Kalorien.
#   Dattel     0 Der Dip für Silvester? 4 Datteln mit Curry. 7 Frischkäse und Joghurt verrühren, 11 klein geschnittene Datteln, 14 Curry 15 und Knoblauch dazu. 18 Eine Portion hat 21 nur 95 Kalorien.
#   Popcorn    0 Popcorn wie im Kino? 4 Geht im Topf. 7 Mais in wenig Öl 11 aufpoppen lassen, 13 etwas Süße 15 und Zimt drüber, fertig. 19 Eine große Portion hat 23 nur 160 Kalorien.
import json, sys, os
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
HIER = os.path.dirname(os.path.abspath(__file__))
def s(a, b, bis=None, halt="ganz", crop=None, d=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("d", d), ("halt", halt), ("crop", crop)):
        if v is not None: p[k] = v
    return p
E, ENDE, AN = "ende", "ende", "anfang"
NAH = [0.10, 0.16, 0.90, 0.96]   # zweite Verwendung einer Szene, näher heran
RE8 = [0.0, 0.04, 0.92, 0.96]    # ohne die rechten 8 % (dort verlässt ein Stiel das Bild; Fingerkuppen)
OB8 = [0.04, 0.08, 0.96, 1.0]    # ohne die oberen 8 % (dort fällt etwas ins Bild oder wird etwas gehalten)
OB14 = [0.07, 0.14, 0.93, 1.0]   # ohne die oberen 14 %
OB16 = [0.08, 0.16, 0.92, 1.0]   # ohne die oberen 16 %
RE16 = [0.0, 0.08, 0.84, 0.92]   # ohne die rechten 16 %
LI16 = [0.16, 0.08, 1.0, 0.92]   # ohne die linken 16 %
ROH = {}
P = {
 "StrammerMax": {"F": [s(0.05, 3.85, 5), s(4.9, 6.1, 7), s(6.3, 8.4, 9, AN), s(8.9, 9.5, 10), s(10.85, 12.7, 12, AN), s(12.9, 14.95, 18), s(0.3, 3.85, ENDE, AN, NAH)]},
 "Bauernfruehstueck": {"D": [s(0.05, 2.5, None, "ganz", None, 2.45), s(12.3, 14.95, 7, AN, NAH), s(3.0, 4.6, 9, AN), s(5.3, 6.0, 10), s(7.5, 9.5, 14, "ganz", OB8), s(1.4, 2.45, 16, AN, NAH),
                             s(9.7, 10.85, 19), s(11.25, 12.1, 22, "ganz", NAH), s(12.3, 14.95, ENDE, AN)]},
 "Wurstsalat": {"F": [s(0.05, 2.75, 8), s(5.25, 6.6, 10), s(7.0, 8.95, 15), s(9.1, 11.3, 18), s(0.3, 2.75, 23, "ganz", NAH), s(12.1, 14.95, ENDE, AN)]},
 "GyrosNudelsalat": {"F": [s(0.05, 2.95, 7), s(3.1, 5.4, 11), s(6.2, 7.5, 12, AN), s(7.85, 10.1, 16), s(10.3, 12.0, 18), s(0.6, 2.95, 23, "ganz", NAH), s(12.9, 14.95, ENDE, AN)]},
 "GefuellteChampignons": {"D": [s(0.05, 2.75, 6), s(2.9, 5.2, 8, AN), s(5.35, 7.25, 13), s(7.35, 8.5, 14), s(10.0, 12.0, 16, AN), s(0.9, 2.75, 19, "ganz", NAH), s(12.35, 14.95, ENDE, AN)]},
 "HalloumiPommes": {"D": [s(0.1, 2.75, 5), s(4.1, 6.1, 8, AN), s(6.5, 8.3, 11), s(8.8, 10.4, 14, AN), s(2.8, 3.9, 16), s(11.3, 13.1, 19, AN), s(13.3, 14.95, 24), s(11.5, 13.1, ENDE, "ganz", NAH)]},
 "CapreseSpiesse": {"F": [s(0.05, 3.9, 4), s(4.1, 6.4, 8), s(13.0, 14.95, 9, AN), s(9.35, 10.6, 11, AN, RE8), s(11.05, 12.85, 15), s(0.4, 3.9, ENDE, AN, NAH)]},
 "ChickenWings": {"D": [s(0.05, 2.4, None, "ganz", None, 2.35), s(7.6, 9.9, 8, AN), s(2.6, 5.2, 12), s(5.4, 7.4, 17, AN), s(10.15, 12.6, 19, AN), s(0.6, 2.4, 24, "ganz", NAH), s(12.85, 14.95, ENDE, AN)]},
 "DattelDip": {"F": [s(0.05, 3.9, 7, AN), s(4.1, 6.15, 11), s(6.35, 8.4, 14, AN), s(8.75, 10.15, 16, AN), s(10.3, 11.4, 18), s(11.85, 12.68, 22, "ganz", RE8), s(12.85, 14.95, ENDE, AN)]},
 "Popcorn": {"D": [s(0.05, 2.65, 7), s(2.9, 5.1, 11, AN), s(6.2, 7.35, 13), s(7.9, 9.4, 15, AN), s(9.8, 11.95, 19, "ganz", RE8), s(0.8, 2.65, 23, "ganz", NAH), s(12.6, 14.95, ENDE, AN)]}}
HOOK = {"StrammerMax": "Katerfrühstück an Neujahr?|Strammer Max!", "Bauernfruehstueck": "Bauernfrühstück in leicht?|Alles aus einer Pfanne!", "Wurstsalat": "Wurstsalat wie im Biergarten?|Geht auch in leicht!",
        "GyrosNudelsalat": "Nudelsalat mit Gyros?|Schmeckt wie beim Griechen!", "GefuellteChampignons": "Champignons mal anders?|Gefüllt und überbacken!", "HalloumiPommes": "Pommes aus Käse?|Nimm Halloumi!",
        "CapreseSpiesse": "Fingerfood ohne Backen?|Tomate-Mozzarella-Spieße!", "ChickenWings": "Chicken Wings ohne Fritteuse?|Ab in den Airfryer!", "DattelDip": "Der Dip für Silvester?|Datteln mit Curry!",
        "Popcorn": "Popcorn wie im Kino?|Geht im Topf!"}
ERST = {"StrammerMax": {"F": "fertiger Strammer Max auf dem Teller"}, "Bauernfruehstueck": {"D": "Ei läuft über die Bratkartoffeln"}, "Wurstsalat": {"F": "Schüssel mit fertigem Wurstsalat"},
        "GyrosNudelsalat": {"F": "Schüssel mit fertigem Salat"}, "GefuellteChampignons": {"D": "Ofen-Zeitraffer"}, "HalloumiPommes": {"D": "Airfryer-Zeitraffer"}, "CapreseSpiesse": {"F": "Platte mit fertigen Spießen"},
        "ChickenWings": {"D": "Airfryer-Zeitraffer"}, "DattelDip": {"F": "Schale mit fertigem Dip"}, "Popcorn": {"D": "Mais poppt im Topf"}}
def roh(n):
    r = ROH.get(n, n)
    return [HF + f"testreels3012/roh/{x}.mp4" for x in r] if isinstance(r, list) else HF + f"testreels3012/roh/{r}.mp4"
def jobs(namen=None):
    T = json.load(open(HIER + "/tr3012_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": roh(n), "voice": None, "text": T[n]["sprecher"], "ziel": "testreels3012",
             "fassungen": {x: {"teile": t, "hook": HOOK[n], "art": f"{ERST[n][x]} zuerst · Frage oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__": print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
