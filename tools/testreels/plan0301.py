# -*- coding: utf-8 -*-
# Schnittplan So 3.1.2027 für tools/testreels/fassungen.py: 10 Probe-Reels T181–T190 (jedes Gericht nur EINMAL).
#   5× D (Handlung oder Hitze zuerst) · 5× F (fertiges Gericht zuerst), alle mit Stimme, Untertiteln und zwei kurzen Zeilen oben.
# „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt. Stimm-Links stehen in einer privaten Datei (nicht im Repo).
#   python3 plan0301.py > plan_0301.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
# Rohvideos am Mo 28.12. geprüft: Bögen mit 60 Bildern je Video, sprung_pruefen.py 0 Funde, Lupen der heiklen Stellen.
# Was ich beschneide („Keine KI-Fehler“): CremeBrulee – Fingerspitze oben rechts beim Löffel → ohne das obere Fünftel · WrapStrudel – Überblendung bei 3,55 ausgelassen · KohlrabiPommes – Blech von oben (7,6–10,6) weggelassen, einzelne Stücke sehen aus wie Kartoffelspalten mit Schale.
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
OHNE_OBEN = [0.10, 0.20, 0.90, 1.00]   # ohne das obere Fünftel (Kännchen, Finger am oberen Rand)
P = {
 # D: Waffeleisen öffnet sich · Croissants · Deckel geht zu · Waffeleisen näher · Creme · Beeren fallen · Teller näher · Teller
 "CroissantWaffeln": {"D": [s(1.0, 3.85, 3), s(4.05, 6.4, 6, AN), s(6.52, 7.72, 8, AN), s(1.4, 3.85, 15, "ganz", NAH), s(8.6, 10.35, 17, AN), s(10.6, 12.8, 20, AN), s(13.05, 14.95, 24, AN, NAH), s(13.05, 14.95, ENDE, E)]},
 # F: Eigelb läuft · Eischnee · Schinken und Käse fallen · rohe Wolken · Ofen-Zeitraffer · Eigelb näher · Teller
 "Eierwolken": {"F": [s(0.05, 3.85, 5, AN), s(4.15, 6.1, 8, AN), s(6.3, 8.35, 12, AN), s(8.55, 10.8, 15, AN), s(11.0, 12.85, 21), s(1.2, 3.85, 25, E, NAH), s(13.05, 14.95, ENDE, AN)]},
 # F: Wraps im Anschnitt · Hüttenkäse und Eier · näher · Teig läuft aufs Blech · Ofen · belegt · Anschnitt näher · Teller
 "HuettenkaeseWrap": {"F": [s(0.05, 2.85, 3, AN), s(3.1, 5.2, 8, AN), s(3.6, 5.2, 12, E, NAH), s(5.4, 7.6, 16, AN), s(7.9, 10.3, 18), s(10.5, 12.6, 21, AN), s(0.6, 2.85, 25, AN, NAH), s(12.85, 14.95, ENDE, AN)]},
 # D: Rösti in der Pfanne · Teller · geriebene Kartoffeln · Zwiebeln fallen · Bräunen (Zeitraffer) · Pfanne näher · Spiegelei · Teller näher · Teller
 "RoestiEi": {"D": [s(0.05, 2.55, 3, AN), s(12.2, 14.95, 6, AN), s(2.75, 4.65, 8, AN), s(4.9, 7.1, 10, AN), s(7.3, 9.35, 15), s(0.6, 2.55, 17, AN, NAH), s(9.55, 11.95, 20, AN), s(12.3, 14.95, 24, AN, NAH), s(12.2, 14.95, ENDE, E)]},
 # D: Ofen-Zeitraffer · Käsefäden · Thunfisch und Ei · flache Böden · Käse fällt · Ofen näher · Käsefäden näher · Teller
 "ThunfischPizza": {"D": [s(0.05, 3.4, 4), s(11.1, 12.95, 7, AN), s(3.6, 5.7, 10, AN), s(5.95, 7.95, 13, AN), s(8.2, 10.85, 17, AN), s(1.6, 3.4, 19, E, NAH), s(11.1, 12.95, 23, AN, NAH), s(13.2, 14.95, ENDE, AN)]},
 # F: Dip ganz nah · Kohlrabi-Stifte · Paprika rieselt · Ofen-Zeitraffer · Dip näher · Teller näher · Teller
 "KohlrabiPommes": {"F": [s(10.75, 12.5, 3, AN), s(2.85, 5.35, 8, AN), s(5.6, 7.5, 14, AN), s(0.05, 2.65, 18), s(11.0, 12.5, 21, AN, NAH), s(12.75, 14.95, 25, AN, NAH), s(12.75, 14.95, ENDE, E)]},
 # D: Ofen-Zeitraffer · Anschnitt · Äpfel in der Pfanne · Äpfel näher · Äpfel auf dem Wrap · rohe Rollen · Ofen näher · Anschnitt näher · Teller
 "WrapStrudel": {"D": [s(0.05, 2.4, 2), s(9.85, 11.7, 5, AN), s(2.58, 3.42, 8, AN), s(3.75, 4.65, 10, AN, NAH), s(4.9, 7.1, 15, AN), s(7.3, 9.6, 17, AN), s(0.4, 2.4, 19, "ganz", NAH), s(10.0, 11.7, 24, AN, NAH), s(11.95, 14.95, ENDE, AN)]},
 # F: Stück mit Beeren und Saft · Zwieback · Pudding läuft · Schicht · Beeren fallen · Stück näher · Teller
 "ZwiebackKuchen": {"F": [s(0.05, 2.9, 6, AN), s(3.1, 4.85, 8, AN), s(5.1, 7.3, 11, AN), s(7.6, 9.35, 13, AN), s(9.6, 11.2, 18, AN), s(0.5, 2.9, 22, AN, NAH), s(11.85, 14.95, ENDE, AN)]},
 # D: Ofen-Zeitraffer · auseinandergezogen · Teig · Käse fällt · verdrehte rohe Stangen · Ofen näher · auseinandergezogen näher · Teller
 "Kaesestangen": {"D": [s(0.05, 3.9, 4), s(10.95, 12.7, 7, AN), s(4.1, 6.15, 9, AN), s(6.4, 8.35, 12, AN), s(8.6, 10.65, 16, AN), s(1.6, 3.9, 21, "ganz", NAH), s(11.1, 12.7, 25, AN, NAH), s(12.95, 14.95, ENDE, AN)]},
 # F: Löffel knackt die Kruste (ohne oberes Fünftel) · Eigelb und Frischkäse · Creme läuft in die Förmchen · Zucker rieselt · Kruste wird braun · Förmchen näher · Förmchen
 "CremeBrulee": {"F": [s(0.05, 2.9, 4, AN, OHNE_OBEN), s(3.1, 4.85, 9, AN), s(5.1, 6.9, 13, AN), s(7.1, 8.9, 15, AN), s(9.1, 11.1, 17), s(1.0, 2.9, 20, E, [0.16, 0.30, 0.86, 1.00]), s(11.35, 14.95, 23, AN, NAH), s(11.35, 14.95, ENDE, E)]},
}
ERST = {"CroissantWaffeln": {"D": "Waffeleisen geht auf"}, "Eierwolken": {"F": "Eigelb läuft"}, "HuettenkaeseWrap": {"F": "Wraps im Anschnitt"}, "RoestiEi": {"D": "Rösti in der Pfanne"},
        "ThunfischPizza": {"D": "Ofen-Zeitraffer"}, "KohlrabiPommes": {"F": "Pommes im Dip"}, "WrapStrudel": {"D": "Ofen-Zeitraffer"}, "ZwiebackKuchen": {"F": "Kuchenstück mit Beeren"},
        "Kaesestangen": {"D": "Ofen-Zeitraffer"}, "CremeBrulee": {"F": "Löffel knackt die Kruste"}}
ROH = {"ZwiebackKuchen": "ZwiebackKuchen2"}   # zweites Rohvideo: im ersten sah eine halbierte Blaubeere wie ein Gesicht aus
def roh(n): return HF + f"testreels0301/roh/{ROH.get(n, n)}.mp4"
def jobs(namen=None):
    T = json.load(open(HIER + "/tr0301_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": roh(n), "voice": None, "text": T[n]["sprecher"], "ziel": "testreels0301",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__":
    T = json.load(open(HIER + "/tr0301_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
