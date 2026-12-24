# -*- coding: utf-8 -*-
# Schnittplan Mo 28.12.2026 für tools/testreels/fassungen.py: 10 Probe-Reels T121–T130 (jedes Gericht nur EINMAL, wie am So 27.12.).
#   5× D (Handlung oder Hitze zuerst) · 5× F (fertiges Gericht zuerst), alle mit Stimme, Untertiteln und kurzer Frage oben.
# „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt. Stimm-Links stehen in einer privaten Datei (nicht im Repo).
#   python3 plan2812.py > plan_2812.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
# Was ich in den Rohvideos weglasse oder beschneide (60er-Bögen und Lupe, „Keine KI-Fehler“ und „kein Markenschriftzug“):
#   Senfeier          Messer-Szene: Zeichen auf der Klinge ganz rechts (ab 10,4 s) → Ausschnitt MES.
#   Rouladentopf      Fleisch schneiden (2,6–4,95): auf der Klinge ist ein rundes Zeichen mit Schrift → Szene ganz weg. Schluss ab 13,45: das angehobene Fleischstück hängt wie ein
#                     steifer Bogen in der Luft → Teller-Szene ganz weg. Ersatz aus einem zweiten Muse-Video (Rouladentopf2, Zeiten + 15,0): rohe Streifen fallen in den Topf,
#                     Holzlöffel hebt Fleisch aus dem vollen Topf, fertiger Teller mit langsamer Fahrt (kein Standbild mehr).
#   BrokkoliGratin    Schluss: der Dampf dreht sich ab 13,4 zu Kringeln (oben links eine Spirale) → Ausschnitt GRA ohne das obere Viertel.
#   NachosPfaennchen  Käsefäden nur bis 14,5 (danach ist der Chip aus dem Bild und nur noch Fäden).
#   DattelnSpeck      8,55–9,25 ist eine Überblendung (milchig) → weggelassen; Zange nur bis 12,05.
# Am Schluss fehlt oft ruhiges Material für den Nachlauf (1,5 s): dort steht ein Schlussbild aus einer schon gezeigten Szene, näher herangeholt (NAH).
# Abgleich mit den Stimm-Zeiten (zeiten2812.py, Do 24.12.): Die Frage am Anfang ist oft länger als die erste Rohszene (2,4 s). Damit nichts über 1,4-fach gedehnt wird,
#   bekommt die erste Szene eine feste Dauer ("d") in Originalgeschwindigkeit, und der Rest der Frage läuft über ein zweites Bild (fertiges Gericht oder eine spätere Szene).
#   Keine Szene ist kürzer als 0,45 s; "anfang" nimmt nur den Beginn eines Ausschnitts (kein Raffen).
#   SchokoLasagne     Boden andrücken erst ab 3,85 (davor ragen Fingerspitzen von oben ins Bild).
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
MES = [0.0, 0.07, 0.86, 0.93]    # Senfeier, Ei halbieren: ohne das Zeichen auf der Klinge am rechten Rand
GRA = [0.16, 0.27, 0.89, 1.0]    # Gratin, Löffel hebt die Portion: ohne den Dampf im oberen Viertel
TOM = [0.06, 0.12, 0.94, 1.0]    # Mitternachtssuppe, Tomaten: ohne den oberen Rand (dort ragt eine Fingerkuppe ins Bild)
DIP = [0.0, 0.035, 0.93, 0.965]  # Raclette-Dips, drei Schälchen: ohne den rechten Rand (Fingerkuppe am Löffelstiel)
KRU = [0.0, 0.04, 0.92, 0.96]    # Schoko-Lasagne, Boden andrücken: ohne den rechten Rand (Fingerkuppe; 0,96 reichte nicht)
CRE = [0.0, 0.05, 0.90, 0.95]    # Schoko-Lasagne, Creme verstreichen: ohne den rechten Rand (Fingerkuppe; 0,95 reichte nicht)
ROH = {"Rouladentopf": ["Rouladentopf", "Rouladentopf2"]}   # zweites Rohvideo (Zeiten + 15,0): Fleisch fällt in den Topf · Löffel im vollen Topf · Teller mit langsamer Fahrt
# Sprecher (Wort-Nummern):
#   MaisPuffer  0 Dose Mais im Schrank? 4 Mach Puffer draus. 7 Mais, Ei und Mehl 11 verrühren, 12 in wenig Öl goldbraun braten. 17 Dazu Kräuter-Dip. 19 Ein Puffer hat 22 nur 100 24 Kalorien.
#   Senfeier    0 Lust auf Senfeier? 3 Wie bei Oma, 6 nur in leicht. 9 Mehl in Butter anschwitzen, 13 Milch und 15 Senf einrühren, 17 halbe 18 Eier hinein. 20 Eine Portion hat nur 24 425 25 Kalorien.
#   Rouladen    0 Rouladen ohne Wickeln? 3 Alles in einen Topf. 7 Fleisch in Streifen anbraten, 11 Zwiebeln, Schinken, 13 Senf und 15 Gurken dazu, 17 in Brühe schmoren. 20 Eine Portion hat 23 nur 395 Kalorien.
#   Suppe       0 Gäste an Silvester? 3 Koch Mitternachtssuppe. 5 Hack anbraten, 7 Paprika, 8 Bohnen, Mais und 11 Tomaten dazu, 13 alles leise köcheln lassen. 17 Ein Klecks Schmand drauf. 21 Eine Portion hat 24 nur 295 26 Kalorien.
#   Gratin      0 Gratin ohne Sahne? 3 Nimm Frischkäse. 5 Kartoffeln dünn schneiden, 8 Brokkoli dazwischen, 10 Soße aus Milch und Frischkäse drüber, 16 mit Käse goldbraun backen. 20 Eine Portion hat nur 24 300 25 Kalorien.
#   Nachos      0 Nachos beim Raclette? 3 Ab ins Pfännchen. 6 Chips rein, 8 Salsa und 10 Käse drauf, 12 ab unter den Grill. 16 Dazu ein Klecks Dip. 20 Ein Pfännchen hat nur 24 130 25 Kalorien.
#   Dips        0 Dips ohne Mayo? 3 Nimm Skyr. 5 Mit Frischkäse glatt rühren und dritteln. 11 Einmal Kräuter, 13 einmal Curry mit Honig, 17 einmal Paprika. 19 Eine Portion hat nur 23 45 24 Kalorien.
#   Muffins     0 Flammkuchen als Muffin? 3 Ab ins Muffinblech. 6 Quarkteig mit Schinken und Zwiebeln verrühren, 12 einfüllen, 13 Schmand und Zwiebelringe drauf, 17 goldbraun backen. 19 Ein Muffin hat nur 23 125 24 Kalorien.
#   Datteln     0 Snack aus nur zwei Zutaten? 5 Datteln im Speckmantel. 8 Jede Dattel in eine halbe Scheibe Speck wickeln, 16 im Airfryer knusprig 19 backen. 20 Ein Stück hat nur 24 45 25 Kalorien.
#   Lasagne     0 Dessert für Silvester? 3 Schoko-Lasagne ohne Backen. 6 Keksboden andrücken, 8 Schokopudding drauf, 10 Quarkcreme drüber, 12 mit Kakao bestäuben und kalt stellen. 18 Ein Stück hat nur 22 160 23 Kalorien.
P = {
 "MaisPuffer": {         # D: Puffer wenden (2,4 s) · Mais in die Schüssel · rühren · Teig in die Pfanne · Teller mit Dip · aufgebrochener Puffer · Teller näher
  "D": [s(0.05, 2.45, None, "ganz", None, 2.4), s(2.7, 4.9, 11, AN), s(5.2, 7.4, 12, AN), s(8.0, 10.2, 17, AN), s(10.35, 11.95, 19), s(13.6, 14.95, 24), s(10.4, 11.95, ENDE, "ganz", NAH)]},
 "Senfeier": {           # F: Teller mit Gabel (2,4 s) · Eier im Topf näher · Mehlschwitze · Milch · Senf · Ei halbieren · Eier in die Soße + Schnittlauch · Teller näher
  "F": [s(0.05, 2.45, None, "ganz", None, 2.4), s(13.6, 14.95, 9, "ganz", NAH), s(2.6, 4.95, 13, AN), s(5.3, 7.3, 15, AN), s(7.6, 9.5, 17, AN), s(10.3, 11.6, 20, "ganz", MES),
        s(11.85, 14.95, 25), s(0.3, 2.45, ENDE, "ganz", NAH)]},
 "Rouladentopf": {       # D: anbraten · Brühe in den vollen Topf · rohe Streifen fallen in den Topf (2. Video) · Zwiebeln + Schinken · Senf · Gurken · Brühe · Löffel hebt Fleisch (2. Video) · Teller (2. Video)
  "D": [s(0.05, 2.45, 3), s(10.1, 12.3, 7, AN), s(15.75, 17.75, 11, AN), s(5.25, 7.4, 13, AN), s(7.7, 8.5, 15), s(8.65, 9.8, 17), s(11.3, 12.45, 20), s(21.85, 22.75, 23), s(25.6, 29.95, ENDE, AN)]},
 "Mitternachtssuppe": {  # F: Kelle (2,4 s) · Schale mit Schmand und Petersilie · Hack · Paprika · Bohnen + Mais · Tomaten · köcheln · Schale mit Schmand · Kelle näher · Topf näher
  "F": [s(0.05, 2.45, None, "ganz", None, 2.4), s(13.75, 14.95, 5), s(2.6, 4.5, 7, AN), s(5.25, 7.4, 8, AN), s(7.65, 8.7, 11), s(8.8, 9.9, 13, "ganz", TOM), s(10.1, 12.7, 17, AN), s(12.85, 14.95, 24),
        s(0.5, 2.45, 26, "ganz", NAH), s(10.4, 12.6, ENDE, "ganz", NAH)]},
 "BrokkoliGratin": {     # D: Ofen (2,4 s) · Kartoffel schneiden · Brokkoli · Soße · Käse · Löffel hebt die Portion (ohne Dampf) · Ofen näher
  "D": [s(0.05, 2.45, None, "ganz", None, 2.4), s(2.6, 4.95, 8, AN), s(5.1, 7.4, 10, AN), s(7.6, 9.9, 16), s(10.2, 12.3, 20), s(12.6, 14.95, 25, "ganz", GRA), s(0.6, 2.45, ENDE, "ganz", NAH)]},
 "NachosPfaennchen": {   # D: Grill (2,4 s) · Chips · Salsa (0,8 s) · Käse · Grill näher · Klecks Dip · Käsefäden · Grill (Schlussbild)
  "D": [s(0.05, 2.45, None, "ganz", None, 2.4), s(3.0, 5.0, 8, AN), s(5.45, 7.2, None, AN, None, 0.8), s(7.7, 9.2, 12, AN), s(1.0, 2.45, 16, "ganz", NAH), s(10.6, 12.3, 20), s(12.6, 14.5, 25),
        s(0.4, 2.45, ENDE)]},
 "RacletteDips": {       # F: Kartoffel in den Kräuter-Dip (2,4 s) · glatt rühren · drei Schälchen · Kräuter · Curry + Honig · Paprika · drei Schälchen vor dem Grill · Kartoffel näher
  "F": [s(0.05, 2.45, None, "ganz", None, 2.4), s(2.6, 4.95, 9, AN), s(12.7, 14.95, 11, AN, DIP), s(5.2, 7.2, 13, AN), s(7.6, 9.6, 17), s(10.3, 12.0, 19), s(12.7, 14.95, 24, "ganz", DIP), s(0.2, 2.45, ENDE, "ganz", NAH)]},
 "FlammkuchenMuffins": { # D: Ofen (2,85 s) · fertige Muffins · Schinken + Zwiebeln unterheben · Portionierer · Schmand + Ringe · Ofen näher · aufschneiden · Brett näher
  "D": [s(0.05, 2.9, None, "ganz", None, 2.85), s(10.4, 11.3, 6, AN), s(3.1, 5.45, 12), s(6.0, 7.9, 13, AN), s(8.1, 10.2, 17), s(1.2, 2.9, 19, "ganz", NAH), s(12.55, 14.95, 24), s(10.4, 12.3, ENDE, "ganz", NAH)]},
 "DattelnSpeck": {       # F: Teller mit Zange (2,4 s) · aufgeschnittene Dattel · Zange hebt eine aus dem Korb · Datteln auf Speck · Korb roh · Korb knusprig · halbieren · Teller näher
  "F": [s(0.05, 2.45, None, "ganz", None, 2.4), s(14.3, 14.95, 5, AN), s(10.1, 12.05, 8), s(2.6, 4.95, 16), s(5.3, 8.4, 19, AN), s(9.3, 10.0, 20), s(12.6, 13.8, 24, E), s(14.2, 14.95, 25), s(0.3, 2.45, ENDE, "ganz", NAH)]},
 "SchokoLasagne": {      # F: Löffel hebt die Schichten (2,85 s) · Stück auf dem Teller · Boden andrücken · Pudding · Quarkcreme · Kakao (1,7 s) · fertige Form · Gabel am Stück · Löffel näher
  "F": [s(0.05, 2.9, None, "ganz", None, 2.85), s(12.55, 14.0, 6, AN), s(3.85, 5.3, 8, "ganz", KRU), s(5.8, 8.0, 10, AN), s(8.4, 9.9, 12, "ganz", CRE), s(10.6, 12.3, None, "ganz", None, 1.7), s(0.05, 0.85, 18),
        s(13.4, 14.95, 23), s(0.9, 2.9, ENDE, "ganz", NAH)]}}
HOOK = {"MaisPuffer": "Dose Mais im Schrank?|Mach Puffer draus!", "Senfeier": "Lust auf Senfeier?|Wie bei Oma, nur in leicht!", "Rouladentopf": "Rouladen ohne Wickeln?|Alles in einen Topf!",
        "Mitternachtssuppe": "Gäste an Silvester?|Koch Mitternachtssuppe!", "BrokkoliGratin": "Gratin ohne Sahne?|Nimm Frischkäse!", "NachosPfaennchen": "Nachos beim Raclette?|Ab ins Pfännchen!",
        "RacletteDips": "Dips ohne Mayo?|Nimm Skyr!", "FlammkuchenMuffins": "Flammkuchen als Muffin?|Ab ins Muffinblech!", "DattelnSpeck": "Snack aus 2 Zutaten?|Datteln im Speckmantel!",
        "SchokoLasagne": "Dessert für Silvester?|Schoko-Lasagne!"}
ERST = {"MaisPuffer": {"D": "Puffer wenden in der Pfanne"}, "Senfeier": {"F": "Teller mit Senfeiern"}, "Rouladentopf": {"D": "Fleisch anbraten im Topf"}, "Mitternachtssuppe": {"F": "Kelle im vollen Topf"},
        "BrokkoliGratin": {"D": "Ofen-Zeitraffer"}, "NachosPfaennchen": {"D": "Pfännchen unter dem Grill"}, "RacletteDips": {"F": "drei fertige Dips"}, "FlammkuchenMuffins": {"D": "Ofen-Zeitraffer"},
        "DattelnSpeck": {"F": "Teller mit knusprigen Datteln"}, "SchokoLasagne": {"F": "Löffel hebt die Schichten"}}
def roh(n):
    r = ROH.get(n, n)
    return [HF + f"testreels2812/roh/{x}.mp4" for x in r] if isinstance(r, list) else HF + f"testreels2812/roh/{r}.mp4"
def jobs(namen=None):
    T = json.load(open(HIER + "/tr2812_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": roh(n), "voice": None, "text": T[n]["sprecher"], "ziel": "testreels2812",
             "fassungen": {x: {"teile": t, "hook": HOOK[n], "art": f"{ERST[n][x]} zuerst · Frage oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__": print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
