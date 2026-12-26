# -*- coding: utf-8 -*-
# Schnittplan Do 31.12.2026 für tools/testreels/fassungen.py: 10 Probe-Reels T151–T160 (jedes Gericht nur EINMAL).
#   4× D (Handlung oder Hitze zuerst) · 6× F (fertiges Gericht zuerst), alle mit Stimme, Untertiteln und zwei kurzen Zeilen oben.
#   Drei Silvester-Snacks (Puffs, Glückspilze, Wrap-Röllchen) · fünf „Klassiker in leicht, Teil 1–5“ · zwei Reste-Fragen (Würstchen, Lebkuchen).
# „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt; „zeit“ = Sekunde im fertigen Reel. Stimm-Links stehen in einer privaten Datei (nicht im Repo).
#   python3 plan3112.py > plan_3112.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
# Prüfung der Rohvideos VOR dem Schnitt (Sa 26.12.): Übersichten, sprung_pruefen.py, Rand-Lupe „o“ alle 0,2 s, Lupe im vollen Bild.
#   Alle zehn haben genau 6 Einstellungen und keine versteckten Sprünge; an den oberen Rändern war nirgends eine Hand (nur Schalen, Kännchen, Löffelstiele).
# Was ich in den Rohvideos weglasse oder beschneide („Keine KI-Fehler“):
#   Milchnudeln       Nudeln gleiten aus der Schale: nur 5,4–6,9 (danach hängt die leere Schale im Bild). Topf mit Holzlöffel: nur 7,45–8,6 (danach wandert der Löffel aus dem Bild).
#   Bauerntopf        Kartoffeln gleiten: nur 4,1–5,45 · Paprika gleitet: nur 6,35–7,6 (davor und danach kommt und geht die leere Schale).
#   Schinkennudeln    Nudeln gleiten aus der Schüssel: nur 4,85–6,6 (bei 6,92 ist die Schüssel von einem Bild zum nächsten weg). Rezept ans Bild angepasst: 1 TL Paprikapulver (Nudeln orange-golden).
#   Alle anderen      nichts beschnitten.
# Endprüfung am fertigen Reel (Sa 26.12., Großbögen alle 0,4 s): in den Gleit-Szenen hing die Schale am Anfang noch ruhig im Bild, das Gleiten kam erst danach. Deshalb beginnen sie später:
#   Schinkennudeln Nudeln ab 5,75 (vorher 4,85: 0,75 s lang nur die volle Schüssel über der Pfanne, kein Gleiten) · Bauerntopf Kartoffeln ab 4,35 und Paprika ab 6,55 · Milchnudeln ab 5,6.
# Die ersten Einstellungen sind nur 2,5–3,0 s lang (außer Bauerntopf, 4 s). Wo die erste Zeile länger dauert: ruhige Bilder (fertiges Gericht) werden leicht gedehnt (höchstens 1,3-fach),
#   bewegte Bilder (Ei läuft, Würstchen brutzeln) laufen in Originalgeschwindigkeit, und der Rest der Zeile liegt über dem fertigen Teller (NAH).
# Der Teller am Schluss beginnt erst bei der Zahl oder bei „Kalorien“; davor läuft ein früheres Bild noch einmal näher (NAH), damit kein Schlussbild über 1,3-fach gedehnt wird.
# Sprecher (Wort-Nummern, gewählte Aufnahme):
#   Puffs      0 Spinat-Feta-Puffs fürs Silvester-Buffet. 3 Spinat, Feta, körnigen Frischkäse, 7 Eier und etwas Mehl verrühren, 12 ab ins Muffinblech 15 und goldbraun backen. 18 Ein Puff hat nur 22 95 Kalorien.
#   Pilze      0 Glückspilze fürs Silvester-Buffet. 3 Eier hart kochen, unten gerade 8 schneiden, eine halbe Tomate 12 als Hut darauf 15 und Tupfen aus Frischkäse. 19 Ein Glückspilz hat nur 23 105 Kalorien.
#   Wrap       0 Fingerfood in zehn Minuten, ohne 5 Backen. Wraps mit Frischkäse bestreichen, 10 Schinken und Paprika darauf, 14 aufrollen und 16 in Scheiben schneiden. 19 Ein Röllchen hat nur 23 40 Kalorien.
#   Geflügel   0 Geflügelsalat wie vom Buffet, 4 nur in leicht. 7 Hähnchen, Mandarinen und Ananas mischen, 12 statt Mayonnaise eine Creme aus 17 Joghurt und Curry. 20 Eine Portion hat nur 235 25 Kalorien.
#   Milch      0 Milchnudeln wie früher, nur in leicht. 6 Milch aufkochen, 8 kleine Nudeln darin 11 weich köcheln, 13 etwas Süße und Vanille dazu, 18 obendrauf Zimt. 20 Eine Portion hat nur 355 25 Kalorien.
#   Bauern     0 Bauerntopf wie früher, nur in leicht. Hackfleisch anbraten, 8 Kartoffeln, 9 Paprika und 11 Tomaten dazu, 13 alles in einem Topf weich köcheln. 19 Eine Portion hat nur 335 24 Kalorien.
#   Schinken   0 Schinkennudeln wie früher, nur in leicht. 6 Zwiebeln und Schinken anbraten, 10 gekochte Nudeln 12 dazu, 13 Eier darüber 15 und stocken lassen. 18 Eine Portion hat 21 nur 475 Kalorien.
#   Hase       0 Falscher Hase wie früher, nur in leicht. 7 Hackfleisch würzen, 9 gekochte Eier in die Mitte, 14 zum Laib formen 17 und backen. 19 Eine Portion hat nur 23 315 Kalorien.
#   Würstchen  0 Würstchen übrig? 2 Mach Gulasch daraus. 5 Zwiebeln und Paprika anbraten, 9 Würstchen in Scheiben dazu, 13 mit Tomaten ablöschen 16 und köcheln. 18 Eine Portion mit Nudeln hat nur 475 Kalorien.
#   Lebkuchen  0 Lebkuchen übrig? Mach Kugeln daraus. 5 Lebkuchen zerbröseln, 7 mit Frischkäse verkneten, 10 zu Kugeln rollen 13 und in Kakao wälzen, 17 ganz ohne Backen. Eine Kugel 22 hat nur 60 Kalorien.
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
ROH = {}
P = {
 # Ofen-Zeitraffer · Schüssel mit Häufchen · Rühren · Muffinblech · Ofen näher · aufgebrochener Puff · Teller
 "SpinatFetaPuffs": {"D": [s(0.05, 2.77, 3), s(2.9, 5.23, 7), s(5.36, 7.23, 12, AN), s(7.36, 9.77, 15, AN), s(0.6, 2.77, 18, "ganz", NAH), s(9.9, 12.15, 22, AN), s(12.28, 14.95, ENDE, AN)]},
 # Platte auf Kresse · Eier in Reihe · Tomatenhälften · Eier mit Hut · ein Pilz nah (Tupfen) · Platte näher · Platte unten
 "Glueckspilze": {"F": [s(0.05, 2.9, 3), s(3.04, 4.9, 8), s(5.04, 6.77, 12), s(6.92, 8.98, 15, AN), s(9.12, 11.77, 19, AN), s(0.4, 2.9, 23, AN, NAH), s(11.92, 14.95, ENDE, AN)]},
 # Röllchen in Reihe · Wrap mit Frischkäse · Schinken und Paprika · Rolle · Scheiben · Röllchen näher · Teller
 "WrapRoellchen": {"F": [s(0.05, 2.44, 5), s(2.57, 4.94, 10), s(5.07, 7.44, 14, AN), s(7.57, 9.94, 16, AN), s(10.07, 12.44, 19, AN), s(0.3, 2.44, 23, AN, NAH), s(12.57, 14.95, ENDE, AN)]},
 # Schüssel · ganz nah mit Mandeln · Häufchen · Creme gleitet aus der Schale · gemischt mit Löffel · Schüssel näher · Schüssel unten
 "Gefluegelsalat": {"F": [s(0.05, 2.77, 4), s(10.15, 12.36, 7, AN), s(2.9, 4.9, 12), s(5.03, 7.69, 17, AN), s(7.82, 10.02, 20, AN), s(0.4, 2.77, 25, AN, NAH), s(12.5, 14.95, ENDE, AN)]},
 # Teller mit Zimt · Milch im Topf · Nudeln gleiten · Topf mit Holzlöffel · ganz nah · Teller näher (Zimt) · ganz nah, näher · Teller mit Apfelmark
 "Milchnudeln": {"F": [s(0.05, 2.77, 6), s(2.9, 5.27, 8, AN), s(5.6, 6.9, 11, AN), s(7.45, 8.6, 13, AN), s(9.78, 12.32, 18, AN), s(0.4, 2.77, 20, AN, NAH), s(9.78, 12.32, 25, "ganz", NAH),
                       s(12.45, 14.95, ENDE, AN)]},
 # Hack bräunt (Zeitraffer) · Kartoffeln gleiten · Paprika gleitet · Soße blubbert · ganz nah · Soße näher · Teller mit Saurer Sahne
 "Bauerntopf": {"D": [s(0.05, 3.98, 8), s(4.35, 5.45, 9, AN), s(6.55, 7.6, 11, AN), s(8.5, 10.65, 13, AN), s(10.78, 12.69, 19), s(8.5, 10.65, 24, "ganz", NAH), s(12.82, 14.95, ENDE, AN)]},
 # Ei läuft aus dem Kännchen (Originaltempo) · Teller näher · Schinken und Zwiebeln · Nudeln gleiten · Nudeln braten · Ei näher · ganz nah mit Ei und Schnittlauch · Teller
 "Schinkennudeln": {"D": [s(0.05, 2.45, None, "ganz", None, 2.4), s(11.92, 14.95, 6, AN, NAH), s(2.66, 4.72, 10, AN), s(5.75, 6.6, 12, AN), s(7.25, 9.55, 13, AN), s(0.3, 2.45, 15, AN, NAH),
                          s(9.7, 11.76, 21), s(11.92, 14.95, ENDE)]},
 # Scheiben mit Ei · rohes Hack-Bett mit Eiern · dasselbe näher · roher Laib · Ofen-Zeitraffer (Schluss) · Anschnitt nah · Teller
 "FalscherHase": {"F": [s(0.05, 2.44, 7), s(2.58, 4.69, 9, AN), s(3.0, 4.69, 14, AN, NAH), s(4.83, 6.94, 17, AN), s(7.9, 9.48, 19), s(9.62, 11.73, 23, AN), s(11.87, 14.95, ENDE, AN)]},
 # Würstchen brutzeln · Teller näher · Brutzeln näher · ganze Würstchen · Tomatensoße aus dem Kännchen · Soße blubbert · Teller ganz nah · Teller unten
 "Wuerstchengulasch": {"D": [s(0.05, 2.44, 2, AN), s(12.33, 14.95, 5, AN, NAH), s(0.3, 2.44, 9, E, NAH), s(2.58, 4.94, 13, AN), s(5.08, 7.44, 16, AN), s(7.58, 9.82, 18, AN),
                             s(9.96, 12.19, zeit=10.93), s(12.33, 14.95, ENDE, AN)]},
 # Kugel-Pyramide · Lebkuchen, einer gebrochen · Brösel mit Frischkäse · Teigkugeln · Kugeln im Kakao · Pyramide näher · Pyramide mit halbierter Kugel
 "LebkuchenKugeln": {"F": [s(0.05, 2.44, 5), s(2.58, 4.94, 7, AN), s(5.08, 7.44, 10, AN), s(7.58, 9.98, 13, AN), s(10.12, 12.44, 17, AN), s(0.4, 2.44, 22, "ganz", NAH), s(12.58, 14.95, ENDE)]}}
ERST = {"SpinatFetaPuffs": {"D": "Ofen-Zeitraffer"}, "Glueckspilze": {"F": "Platte mit fertigen Glückspilzen"}, "WrapRoellchen": {"F": "fertige Röllchen in Reihe"},
        "Gefluegelsalat": {"F": "Schüssel mit fertigem Salat"}, "Milchnudeln": {"F": "Teller mit Zimt"}, "Bauerntopf": {"D": "Hack bräunt im Topf"}, "Schinkennudeln": {"D": "Ei läuft über die Nudeln"},
        "FalscherHase": {"F": "Scheiben mit Ei auf dem Brett"}, "Wuerstchengulasch": {"D": "Würstchen brutzeln"}, "LebkuchenKugeln": {"F": "Pyramide aus fertigen Kugeln"}}
def roh(n):
    r = ROH.get(n, n)
    return [HF + f"testreels3112/roh/{x}.mp4" for x in r] if isinstance(r, list) else HF + f"testreels3112/roh/{r}.mp4"
def jobs(namen=None):
    T = json.load(open(HIER + "/tr3112_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": roh(n), "voice": None, "text": T[n]["sprecher"], "ziel": "testreels3112",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__":
    T = json.load(open(HIER + "/tr3112_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
