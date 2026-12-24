# -*- coding: utf-8 -*-
# Schnittplan Di 29.12.2026 für tools/testreels/fassungen.py: 10 Probe-Reels T131–T140 (jedes Gericht nur EINMAL, wie am So 27.12. und Mo 28.12.).
#   5× D (Handlung oder Hitze zuerst) · 5× F (fertiges Gericht zuerst), alle mit Stimme, Untertiteln und kurzer Frage oben.
# „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt. Stimm-Links stehen in einer privaten Datei (nicht im Repo).
#   python3 plan2912.py > plan_2912.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
# Was ich in den Rohvideos weglasse oder beschneide (60er-Bögen und Rand-Lupe „o“/„r“ auf den Rohvideos, „Keine KI-Fehler“):
#   KaeseChips        Löffel setzt Häufchen (4,4–4,9 s): Fingerkuppe am rechten Rand → RE8. Chip auf dem Pfannenwender nur bis 9,2 (danach steht er senkrecht auf der Kante).
#   TortelliniSalat   Tortellini fallen in den Topf (4,0–4,4): Finger am oberen Rand → OB14. Tomaten fallen (5,5–5,9): eine rote Hand voll Tomaten am oberen Rand → Szene erst ab 6,0, dazu OB8.
#   Huehnerfrikassee  Hähnchen fällt in die Soße (7,45–9,6): die Stücke am oberen Rand sehen aus wie Finger → Szene ganz weg; „Hähnchen und Gemüse hinein“ läuft über der Gemüse-Szene
#                     (dort kippt eine Schale Erbsen, Möhren und Pilze hinein). Endprüfung am fertigen Reel: wenn Möhren und Pilze fallen (roh ab 10,55), sind am oberen Rand hautfarbene Formen, auch mit OB14
#                     → nur der Anfang mit den Erbsen (9,75–10,45, OB14: Schalenrand und Erbsen, keine Hand); „Gemüse hinein“ läuft schon über dem Rühren im vollen Topf.
#   Pumpernickel      Schüssel mit Schnittlauch nur bis 4,5 (danach Finger am rechten Rand), dazu RE8. Schinken-Zange (10,7–10,9): Fingerkuppe am oberen Rand → OB8.
#                     Endprüfung: bei 11,1 s ist die Zange von einem Bild zum nächsten weg (Sprung im Rohvideo) → Zangen-Szene nur bis 11,0; Schnittlauch erst ab 11,45 und näher (NAH),
#                     so ist es ein normaler Schnitt auf eine nähere Einstellung, und die Fingerkuppen am oberen Rand (11,3–11,4) sind mit weg.
#   OfenFeta          Feta in die Form erst ab 3,05 (bei 2,8 schwebt der Block rechts oben, der Wender ist noch nicht im Bild). Tomaten fallen (5,2–6,4): Finger am oberen Rand → OB16.
#                     Endprüfung: bei 8,3 s zuckt der Honiglöffel in zwei Bildern aus dem Bild und der Honigfaden ist sofort weg → Honig-Szene nur 7,6–8,25 (leicht gedehnt).
#   MiniPaprika       Leere Hälften: nur 3,7–4,85 (orange Hälften vorn; die roten ganz vorn bei 2,6–3,4 sehen innen aus wie Grapefruit). Rühren nur 6,05–6,9 (ab 7,05 Hand rechts), dazu RE8.
#                     Schnittlauch streuen erst ab 10,2 (bei 9,75–9,95 Finger am oberen Rand), dazu OB8.
#                     Endprüfung: beim Rühren 6,5–6,6 doch eine Fingerkuppe ganz rechts → RE16. Leere Hälften: ab 4,5 schieben sich links wieder rote Hälften ins Bild, die innen wie Grapefruit
#                     aussehen → nur 3,7–4,45, links beschnitten (LI16); die Szene beginnt erst bei „halbieren,“, davor läuft die Nahaufnahme weiter.
#   Quesadilla        nichts beschnitten (Wender, Zange und Ränder sauber).
#   Neujahrsbrezel    nichts beschnitten. Mandeln streuen (10,05–11,1) nicht benutzt.
#   RoteGruetze       Köcheln (6,3 und 7,1 s): Fingerkuppe am rechten Rand → RE8. Die Schalen, aus denen Beeren und Stärke kommen, sind am oberen Rand zu sehen (ohne Hand) und bleiben.
#                     Endprüfung: bei 8,4 s ist die Stärke-Schale von einem Bild zum nächsten weg (das Rohvideo springt auf eine andere Einstellung) → Stärke-Szene nur 7,55–8,3.
# Abgleich mit den Stimm-Zeiten (zeiten2912.py, Do 24.12.): keine Szene über 1,4-fach gedehnt, keine unter 0,45 s. Ist die Frage länger als die erste Rohszene, bekommt die erste Szene
#   eine feste Dauer ("d") in Originalgeschwindigkeit und der Rest der Frage läuft über ein zweites Bild. Beim Risotto ist der Teller am Schluss zu kurz (2,05 s): er läuft einmal ganz
#   und danach noch einmal näher herangeholt (NAH).
# Sprecher (Wort-Nummern):
#   Chips      0 Chips aus nur einer Zutat? 5 Nimm Käse. 7 Kleine Häufchen Parmesan aufs Blech setzen, 13 flach drücken 15 und goldbraun backen. 18 Eine Portion hat nur 22 165 Kalorien.
#   Tortellini 0 Nudelsalat für Silvester? 3 Mit Tortellini. 5 Kochen, abkühlen lassen, 8 Tomaten, Paprika und Mozzarella 12 dazu, Joghurt-Dressing drüber, 15 am Ende Rucola unterheben. 19 Eine Portion hat nur 330 Kalorien.
#   Frikassee  0 Frikassee ohne Sahne? 3 So wird es cremig. 7 Mehl in Butter anschwitzen, 11 Brühe und Milch dazu, 15 Hähnchen und Gemüse hinein. 19 Eine Portion hat nur 23 460 Kalorien.
#   Häppchen   0 Häppchen für Gäste? 3 Nimm Pumpernickel. 5 Frischkäse mit Schnittlauch verrühren, 9 auf die Taler geben, 13 Gurke und 15 Schinken drauf. 17 Ein Häppchen hat nur 21 40 Kalorien.
#   Risotto    0 Risotto ohne Rühren? 3 Ab in den Ofen. 7 Reis und Pilze 10 in die Form, 13 heiße Brühe drüber, 16 am Ende Parmesan dazu. 20 Eine Portion hat nur 24 425 Kalorien.
#   Feta       0 Feta aus dem Ofen? 4 Mit Tomaten und Honig. 8 Feta in die Form, 12 Tomaten drumherum, 14 Honig drüber 16 und goldbraun backen. 19 Eine Portion hat nur 365 24 Kalorien.
#   Paprika    0 Fingerfood in fünf Minuten? 4 Gefüllte Mini-Paprika. 6 Paprika halbieren, 8 Frischkäse mit Feta 11 und Schnittlauch 13 verrühren, einfüllen, 15 fertig. Eine Hälfte hat nur 20 25 Kalorien.
#   Quesadilla 0 Quesadilla aus der Pfanne? 4 Außen knusprig, 6 innen Käse. 8 Tortilla mit Käse, 11 Mais und Bohnen belegen, 15 zuklappen und goldbraun braten. 19 Ein Stück hat nur 360 Kalorien.
#   Brezel     0 Neujahrsbrezel selber backen? 3 Geht ohne Hefe. 6 Quark, Öl und Mehl verkneten, 11 zur Brezel legen, 14 mit Eigelb bestreichen 17 und goldbraun backen. 20 Ein Stück hat nur 24 140 Kalorien.
#   Grütze     0 Lust auf Rote Grütze? 4 Mit Vanillesoße. 6 Beeren und Kirschen 9 aufkochen, 10 mit Stärke binden 13 und kalt stellen. 16 Eine Portion mit Soße hat nur 22 160 Kalorien.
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
 "KaeseChips": {"D": [s(0.05, 3.45, 7), s(3.55, 5.3, 13, "ganz", RE8), s(5.75, 6.9, 15), s(7.55, 9.2, 18, AN), s(10.6, 12.4, 22, AN), s(12.6, 14.95, ENDE, AN)]},
 "TortelliniSalat": {"F": [s(0.05, 3.1, 5), s(3.6, 5.4, 8, "ganz", OB14), s(6.0, 7.45, 12, "ganz", OB8), s(7.6, 9.45, 15), s(9.55, 11.45, 19), s(11.6, 14.95, ENDE, AN)]},
 "Huehnerfrikassee": {"D": [s(0.05, 2.75, None, "ganz", None, 2.7), s(12.3, 14.95, 7, AN, NAH), s(2.9, 4.95, 11), s(5.15, 7.3, 15, AN), s(9.75, 10.45, 17, "ganz", OB14), s(1.0, 2.75, 23, "ganz", NAH), s(12.3, 14.95, ENDE, AN)]},
 "PumpernickelHaeppchen": {"F": [s(0.05, 2.9, 5), s(3.05, 4.5, 9, "ganz", RE8), s(5.6, 7.4, 13, AN), s(8.05, 9.0, 15, AN), s(10.05, 11.0, 17, "ganz", OB8), s(11.45, 12.45, 21, "ganz", NAH), s(12.55, 14.95, ENDE, AN)]},
 "OfenRisotto": {"D": [s(0.1, 2.45, 3), s(7.6, 10.0, 7, AN), s(2.9, 4.9, 10, AN), s(5.3, 7.4, 13, AN), s(0.9, 2.45, 16, "ganz", NAH), s(10.15, 11.9, 20), s(11.9, 12.75, 24),
                       s(12.9, 14.95, None, "ganz", None, 2.05), s(13.3, 14.95, ENDE, AN, NAH)]},
 "OfenFeta": {"D": [s(0.05, 2.7, 8), s(3.05, 4.9, 12, AN), s(5.2, 7.4, 14, AN, OB16), s(7.6, 8.25, 16), s(1.2, 2.7, 19, "ganz", NAH), s(10.6, 12.3, 24), s(12.6, 14.95, ENDE, AN)]},
 "MiniPaprika": {"F": [s(0.05, 2.5, None, "ganz", None, 2.45), s(12.4, 14.8, 7, AN, NAH), s(3.7, 4.45, 8, "ganz", LI16), s(5.05, 5.9, 11), s(6.05, 6.9, 13, "ganz", RE16), s(7.6, 9.6, 15), s(10.2, 12.1, 20, "ganz", OB8),
                       s(12.35, 14.95, ENDE, AN)]},
 "Quesadilla": {"D": [s(0.05, 2.7, None, "ganz", None, 2.65), s(9.9, 11.6, 8), s(3.05, 4.9, 11, AN), s(5.3, 7.2, 15), s(7.45, 9.6, 19), s(12.2, 14.95, ENDE)]},
 "Neujahrsbrezel": {"F": [s(0.05, 3.95, 6), s(4.1, 6.1, 11), s(6.3, 8.35, 14, AN), s(8.55, 10.0, 17), s(11.3, 12.8, 20), s(13.05, 14.95, 24, AN), s(0.6, 3.9, ENDE, AN, NAH)]},
 "RoteGruetze": {"F": [s(0.05, 2.95, 6), s(3.05, 5.4, 9, AN), s(5.6, 7.45, 10, AN, RE8), s(7.55, 8.3, 13), s(10.5, 12.3, 16), s(0.9, 2.9, 22, "ganz", NAH), s(12.85, 14.95, ENDE, AN)]}}
HOOK = {"KaeseChips": "Chips aus nur 1 Zutat?|Nimm Käse!", "TortelliniSalat": "Nudelsalat für Silvester?|Mit Tortellini!", "Huehnerfrikassee": "Frikassee ohne Sahne?|So wird es cremig!",
        "PumpernickelHaeppchen": "Häppchen für Gäste?|Nimm Pumpernickel!", "OfenRisotto": "Risotto ohne Rühren?|Ab in den Ofen!", "OfenFeta": "Feta aus dem Ofen?|Mit Tomaten und Honig!",
        "MiniPaprika": "Fingerfood in 5 Minuten?|Gefüllte Mini-Paprika!", "Quesadilla": "Quesadilla aus der Pfanne?|Außen knusprig, innen Käse!", "Neujahrsbrezel": "Neujahrsbrezel backen?|Geht ohne Hefe!",
        "RoteGruetze": "Lust auf Rote Grütze?|Mit Vanillesoße!"}
ERST = {"KaeseChips": {"D": "Ofen-Zeitraffer"}, "TortelliniSalat": {"F": "Schüssel mit fertigem Salat"}, "Huehnerfrikassee": {"D": "Frikassee blubbert im Topf"}, "PumpernickelHaeppchen": {"F": "Brett mit fertigen Häppchen"},
        "OfenRisotto": {"D": "heiße Brühe über Reis und Pilze"}, "OfenFeta": {"D": "Ofen-Zeitraffer"}, "MiniPaprika": {"F": "Platte mit gefüllten Paprika"}, "Quesadilla": {"D": "Wenden in der Pfanne"},
        "Neujahrsbrezel": {"F": "fertige Brezel"}, "RoteGruetze": {"F": "Schale mit Grütze, Soße läuft darüber"}}
def roh(n):
    r = ROH.get(n, n)
    return [HF + f"testreels2912/roh/{x}.mp4" for x in r] if isinstance(r, list) else HF + f"testreels2912/roh/{r}.mp4"
def jobs(namen=None):
    T = json.load(open(HIER + "/tr2912_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": roh(n), "voice": None, "text": T[n]["sprecher"], "ziel": "testreels2912",
             "fassungen": {x: {"teile": t, "hook": HOOK[n], "art": f"{ERST[n][x]} zuerst · Frage oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__": print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
