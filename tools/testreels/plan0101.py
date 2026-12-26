# -*- coding: utf-8 -*-
# Schnittplan Fr 1.1.2027 für tools/testreels/fassungen.py: 10 Probe-Reels T161–T170 (jedes Gericht nur EINMAL).
#   5× D (Handlung oder Hitze zuerst) · 5× F (fertiges Gericht zuerst), alle mit Stimme, Untertiteln und zwei kurzen Zeilen oben.
#   Fünf Reste-Fragen (Raclette-Käse, Fondue-Fleisch, Chips, Raclette-Gemüse, Camembert) · drei süße (Kaiserschmarrn vom Blech, Amerikaner, Mousse) ·
#   zwei herzhafte Klassiker in leicht (Reisfleisch, Maultaschen).
# „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt; „zeit“ = Sekunde im fertigen Reel. Stimm-Links stehen in einer privaten Datei (nicht im Repo).
#   python3 plan0101.py > plan_0101.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
# Prüfung der Rohvideos VOR dem Schnitt (Sa 26.12.): Übersichten (20 Bilder je Video), sprung_pruefen.py (0 Funde, je 5 Schnitte), Rand-Lupen der Gleit- und Gieß-Szenen,
#   dichte Streifen der Szenen mit Gabel, Schneebesen oder Kochlöffel. Nirgends eine Hand, keine Schrift, kein kaputtes Geschirr. Was das Bild zeigt, steht im Rezept.
# Was ich beschneide („Keine KI-Fehler“; Lehre vom 26.12.: in Gleit-Szenen hängt die Schale am Anfang kurz ruhig im Bild):
#   Reisfleisch       Paprika gleitet erst ab 6,5 (im ersten Bild schwebt die volle Schale) und nur bis 7,82. In dieser Szene schiebt ein Holzlöffel die Paprika aus der Schale: er taucht am
#                     oberen Bildrand dreimal für zwei bis vier Bilder auf und ist wieder weg (Rohvideo 6,53–6,69 · 7,27–7,36 · 7,91–7,95; er reicht höchstens bis 10 % der Bildhöhe).
#                     Gefunden am fertigen Reel mit der Rand-Lupe Bild für Bild; auf den Übersichten alle 0,3 s war das nicht zu sehen. Deshalb: Szene endet bei 7,82 (der Reis beginnt schon
#                     bei „und“) und ist oben um 14 % beschnitten (PAPRIKA), so bleibt die Schale als Bogen im Bild und der Löffel ist draußen.
#   RacletteKaesenudeln  Nudeln gleiten nur bis 7,15 (danach ist die Schale leer).
#   Shakshuka         Ei gleitet bis etwa 2,2 (danach hängt die leere Schale oben); Tomaten bis 8,3.
#   Alle anderen      nichts beschnitten.
# Die ersten Einstellungen sind 2,5–3,0 s lang (Shakshuka und Reisfleisch 4 s). Wo die erste Zeile länger dauert (Käsenudeln, Geschnetzeltes), zeigt ihr zweiter Satz schon das fertige Gericht.
# Die Zahl dauert gesprochen rund 1,2 s („vierhundertfünfundvierzig“). Der Teller am Schluss beginnt deshalb erst bei „Kalorien“; davor läuft ein früheres Bild noch einmal näher (NAH),
#   damit kein Schlussbild über 1,3-fach gedehnt wird. Gewählte Aufnahmen und Wortzeiten: stimmen_pruefen.py vom 26.12. (alle ≥ 0,86, alle Wörter verstanden; „Obatzda“ hört Whisper als „Obatz da“).
# Sprecher (Wort-Nummern):
#   Käsenudeln   0 Raclette-Käse übrig? 2 Mach Käsenudeln daraus. 5 Zwiebeln goldbraun rösten, 8 Käse in Milch schmelzen, 12 Nudeln unterheben, 14 Röstzwiebeln obendrauf. 16 Eine Portion hat nur 445 21 Kalorien.   (Text am 26.12. gekürzt: erste Fassung dauerte 13,1 s)
#   Geschnetz.   0 Fondue-Fleisch übrig? Mach Geschnetzeltes daraus. 5 Fleisch scharf anbraten, 8 Champignons und Zwiebeln dazu, 12 mit Brühe und etwas Sahne 17 ablöschen. 18 Eine Portion 20 mit Reis hat nur 24 455 Kalorien.
#   Chips        0 Chips übrig? Mach daraus eine Panade. 6 Chips zerbröseln, 8 Hähnchenstreifen in Mehl, Ei 12 und Chips wenden, 15 im Airfryer goldbraun backen. 19 Eine Portion hat nur 23 355 Kalorien.
#   Shakshuka    0 Raclette-Gemüse übrig? Mach daraus ein Pfannengericht mit Ei. 8 Gemüse anbraten, 10 stückige Tomaten dazu, 13 Mulden formen, Eier hineinschlagen 17 und stocken lassen. 20 Eine Portion hat nur 24 405 Kalorien.
#   Kaiserschm.  0 Kaiserschmarrn für alle auf einmal. 5 Teig aufs Blech streichen, 9 Rosinen darüber, 11 goldbraun backen 13 und in Stücke zupfen, 17 dazu Apfelmus. 19 Eine Portion hat nur 23 395 Kalorien.
#   Amerikaner   0 Amerikaner wie vom Bäcker, nur in leicht. 7 Teig mit Quark 10 statt Butter, 12 Häufchen backen, 14 halb hell und halb dunkel glasieren. 20 Ein Stück hat nur 24 155 Kalorien.
#   Mousse       0 Mousse au Chocolat aus drei Zutaten. 6 Zartbitterschokolade schmelzen, 8 Quark mit etwas Süße 12 luftig aufschlagen, 14 die Schokolade 16 einrühren und kalt stellen. 20 Ein Schälchen hat nur 24 200 Kalorien.
#   Reisfleisch  0 Reisfleisch wie früher, nur in leicht. 6 Fleisch anbraten, 8 Paprika, Tomaten 10 und Reis dazu, 13 mit Brühe aufgießen und garen. 18 Eine Portion hat nur 370 23 Kalorien.
#   Maultaschen  0 Maultaschen wie früher, nur in leicht. 6 In Streifen schneiden, 9 mit Zwiebeln goldbraun rösten, 13 Eier darüber und 16 stocken lassen, Schnittlauch obendrauf. 20 Eine Portion hat nur 24 440 Kalorien.
#   Obatzda      0 Camembert übrig? Mach Obatzda daraus. 5 Käse mit der 8 Gabel zerdrücken, 10 Frischkäse, Zwiebel und 13 Paprikapulver unterrühren, 15 Schnittlauch obendrauf. 17 Eine Portion hat nur 21 105 Kalorien.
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
APFELMUS = [0.30, 0.28, 1.00, 0.98]   # Kaiserschmarrn-Teller: rechter unterer Teil mit dem Apfelmus-Schälchen
PAPRIKA = [0.07, 0.14, 0.93, 1.00]   # Reisfleisch, Paprika-Szene: obere 14 % weg (dort taucht kurz ein Holzlöffel auf)
ROH = {}
P = {
 # D: Käsewürfel in Milch · Topf mit fertigen Käsenudeln · Zwiebelringe rösten · Käse geschmolzen (näher) · Nudeln gleiten in den Topf · Teller nah mit Röstzwiebeln · derselbe Teller näher · Teller unten
 "RacletteKaesenudeln": {"D": [s(0.05, 2.7, 2, AN), s(7.6, 9.55, 5, AN), s(2.9, 5.2, 8, AN), s(0.5, 2.7, 12, E, NAH), s(5.38, 7.15, 14, AN), s(9.75, 12.4, 16, AN), s(10.6, 12.4, 21, AN, NAH), s(12.6, 14.95, ENDE, AN)]},
 # D: Fleisch brät an · Teller nah mit Reis · Fleisch näher (gebräunt) · Champignons und Zwiebeln · Sahne läuft in die Pfanne · Pfanne mit Rahmsoße · Teller näher · Teller unten
 "Geschnetzeltes": {"D": [s(0.05, 2.45, 2, AN), s(10.55, 12.45, 5, AN), s(0.9, 2.45, 8, E, NAH), s(2.65, 5.2, 12, AN), s(5.4, 7.45, 18, AN), s(7.65, 10.35, 24, AN), s(10.9, 12.45, 25, AN, NAH), s(12.65, 14.95, ENDE, AN)]},
 # D: Airfryer-Zeitraffer · zerbröselte Chips · Mehl und Ei · panierte Streifen · Airfryer näher · Anschnitt · Teller mit Dip
 "ChipsHaehnchen": {"D": [s(0.05, 2.9, 6), s(3.1, 5.0, 8, AN), s(5.15, 7.0, 12, AN), s(7.15, 9.0, 15, AN), s(0.8, 2.9, 19, "ganz", NAH), s(9.15, 11.35, 24, AN), s(11.55, 14.95, ENDE, AN)]},
 # D: Ei gleitet in die Soße · Gemüse brät · Tomaten gleiten in die Pfanne · Ei gleitet (näher) · vier Eier stocken · Ei nah mit Petersilie · Pfanne unten mit Brot
 "Shakshuka": {"D": [s(0.05, 3.9, 8, AN), s(4.1, 6.15, 10, AN), s(6.3, 8.3, 13, AN), s(0.05, 2.3, 17, AN, NAH), s(8.55, 10.7, 20, E), s(10.9, 12.7, 25, AN), s(12.9, 14.95, ENDE, AN)]},
 # D: Ofen-Zeitraffer · Teigschüssel · Blech mit Teig und Rosinen · Ofen näher (goldbraun) · gezupfte Stücke mit Gabeln · Apfelmus-Schälchen (Ausschnitt) · Stücke nah · Teller mit Apfelmus (letzte 2 s)
 "KaiserschmarrnBlech": {"D": [s(0.05, 2.9, 5), s(3.1, 5.4, 9, AN), s(5.6, 7.45, 11, AN), s(1.2, 2.9, 13, E, NAH), s(7.6, 9.75, 17, AN), s(12.2, 14.0, 19, AN, APFELMUS), s(9.95, 12.0, 24, AN), s(12.2, 14.95, ENDE, E)]},
 # F: fertige Amerikaner · Teigschüssel · Häufchen auf dem Blech · Ofen-Zeitraffer · Gitter mit glasierten Amerikanern · fertige näher · Teller
 "Amerikaner": {"F": [s(0.05, 2.45, zeit=3.05), s(2.65, 4.9, 10, AN), s(5.1, 7.4, 12, AN), s(8.6, 10.2, 14, "ganz"), s(10.4, 12.55, 20, AN), s(0.3, 2.45, 25, AN, NAH), s(12.75, 14.95, ENDE, AN)]},
 # F: Schälchen mit Löffel · Schokolade schmilzt · Quarkmasse · dieselbe näher · Schokolade läuft hinein · Mousse mit Schneebesen · Schälchen näher · zwei Schälchen
 "SchokoMousse": {"F": [s(0.05, 2.7, 6), s(2.9, 5.35, 8, "ganz"), s(5.55, 7.3, 12, AN), s(6.0, 7.3, 14, AN, NAH), s(7.5, 9.75, 17, AN), s(9.95, 12.4, 20, AN), s(0.4, 2.7, 25, AN, NAH), s(12.65, 14.95, ENDE, AN)]},
 # F: Teller mit Gabel · Fleisch brät an · Paprika gleitet in den Topf · Reis rieselt · Topf fertig mit Kochlöffel · Teller näher · Teller unten
 "Reisfleisch": {"F": [s(0.05, 3.9, 6, AN), s(4.15, 6.2, 8, E), s(6.45, 7.82, 10, AN, PAPRIKA), s(8.4, 10.0, 13, AN), s(10.15, 12.7, 18, AN), s(0.4, 3.9, 23, E, NAH), s(12.95, 14.95, ENDE, AN)]},
 # F: Pfanne fertig · Brett mit Maultaschen · Streifen und Zwiebeln braten · Ei läuft darüber · Ei gestockt mit Schnittlauch · Pfanne näher · Teller
 "MaultaschenPfanne": {"F": [s(0.05, 2.9, 6), s(3.1, 5.15, 9, AN), s(5.35, 7.35, 13, AN), s(7.7, 10.0, 18, AN), s(10.25, 12.05, 20, AN), s(0.4, 2.9, 25, AN, NAH), s(12.3, 14.95, ENDE, AN)]},
 # F: Schälchen mit Brezel · Camembert mit Anschnitt · zerdrückter Camembert mit Gabel · Frischkäse, Zwiebel, Paprikapulver · verrührt · Schälchen näher · Schälchen unten mit Brezeln und Radieschen (die Wörter laufen dem Bild eine Szene voraus)
 "Obatzda": {"F": [s(0.05, 2.9, 5), s(3.1, 4.9, 10, AN), s(5.1, 7.2, 11, AN), s(7.4, 9.35, 14, AN), s(9.55, 11.75, 15, AN), s(0.4, 2.9, 21, AN, NAH), s(11.95, 14.95, ENDE, AN)]},
}
ERST = {"RacletteKaesenudeln": {"D": "Käse schmilzt in Milch"}, "Geschnetzeltes": {"D": "Fleisch brät an"}, "ChipsHaehnchen": {"D": "Airfryer-Zeitraffer"}, "Shakshuka": {"D": "Ei gleitet in die Soße"},
        "KaiserschmarrnBlech": {"D": "Ofen-Zeitraffer"}, "Amerikaner": {"F": "fertige Amerikaner"}, "SchokoMousse": {"F": "Schälchen mit fertiger Mousse"}, "Reisfleisch": {"F": "Teller mit Reisfleisch"},
        "MaultaschenPfanne": {"F": "Pfanne mit fertigen Maultaschen"}, "Obatzda": {"F": "Schälchen mit Brezel"}}
def roh(n):
    r = ROH.get(n, n)
    return [HF + f"testreels0101/roh/{x}.mp4" for x in r] if isinstance(r, list) else HF + f"testreels0101/roh/{r}.mp4"
def jobs(namen=None):
    T = json.load(open(HIER + "/tr0101_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": roh(n), "voice": None, "text": T[n]["sprecher"], "ziel": "testreels0101",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__":
    T = json.load(open(HIER + "/tr0101_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
