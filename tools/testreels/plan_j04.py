# -*- coding: utf-8 -*-
# Schnittplan Januar-Test-Reels, Paket J04 (für Do 7.1.2027) für tools/testreels/fassungen.py: 10 Probe-Reels, jedes Gericht nur EINMAL.
#   9× D (Hitze oder Handlung zuerst) · 1× F (fertiges Gericht zuerst), alle mit Stimme, Untertiteln und zwei kurzen Zeilen oben.
# „bis“ = Nummer des Sprecher-Worts (ab 0 gezählt), bei dem die nächste Szene beginnt; „zeit“ = Sekunde im fertigen Reel. Stimm-Links stehen in einer privaten Datei (nicht im Repo).
#   python3 plan_j04.py > plan_j04.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
# Rohvideos: HF trjan/roh/<Name>.mp4 (alle am Do 31.12.2026 auf dem 60er-Bogen gesichtet). Was ich weglasse („Keine KI-Fehler“):
#   PizzaSchnecken         Belag mit oben 12 % weg (Schüsselrand/Rosa oben) · zwischen Rühren und Teig harter Schnitt
#   FlammkuchenWrap        Schinkenwürfel mit oben 10 % weg (rosa Fingerkuppen) · Schnittlauch erst ab 13,3 (davor rote Fingerkuppen)
#   ToastHawaiiAuflauf     Eiermilch nur 0,05–1,3 (danach wird aus dem Kännchen eine Schüssel) · Gabel nur 12,55–13,05 und 14,05–14,8
#   EierReisPfanne         Ei nur 0,05–1,05 (danach wandert das Kännchen) · Sojasoße nur bis 12,05 (Löffel in der Ecke) · Schluss nur Bilder mit Frühlingszwiebel
#   CurrywurstBlech        Wurstscheiben nur 7,8–9,05 (danach verschmiert)
#   CevapciciBlech         Wender nur 1,3–2,3 (davor fliegt ein Röllchen) · Mischen nur 2,8–4,05 (rosa Finger) · Schluss aus dem Nachdreh N1 (Gabel dippt)
#   CheeseburgerKartoffeln Gurkenwürfel erst ab 12,8 (davor Rot am oberen Rand) · Gurken-Szene nur der untere Teil (oben graue Wand)
#   QuarkKloesschen        zwischen Rühren und glattem Teig harter Schnitt
#   OfenDonuts             Teig nur als Schneebesen-Szene 2,8–4,05
#   SuesserNudelauflauf    Löffel nur 12,3–13,05 (danach bewegt sich die Portion ohne Löffel) · Schluss aus dem Nachdreh N1 (Portion auf dem Teller, Gabel)
# Erste Einstellung höchstens 2–3 s und Bewegung ab dem ersten Bild (Kev 29.12.); keine Szene über 1,3-fach gedehnt; Schluss immer das fertige Gericht.
# Zwei Teile nacheinander OHNE Wechsel des Ausschnitts dürfen sich im Rohvideo nicht überlappen (Prüfung unten). Zweites Rohvideo (Nachdreh): Zeiten + 15.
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
O12 = [0.06, 0.12, 0.94, 1.0]       # oben 12 % weg
O10 = [0.05, 0.10, 0.95, 1.0]       # oben 10 % weg
U76 = [0.12, 0.24, 0.88, 1.0]       # unterer Teil (oben 24 % weg: graue Wand über dem Blech)
U64 = [0.18, 0.36, 0.82, 1.0]       # unterer Teil, näher
P = {
 # Ofen · Käsefäden näher · rühren · Teig · Teig näher · Soße verstreichen · Schinken und Käse · Ofen näher · Wender kippt Schnecke an · Gabel zieht auf
 "PizzaSchnecken": {"D": [s(10.3, 12.3, 2), s(1.2, 2.3, 3, crop=NAH), s(2.8, 3.55, zeit=3.2), s(3.8, 4.6, 7), s(3.8, 4.8, 9, crop=NAH), s(5.3, 7.3, 12), s(7.55, 9.8, 17, crop=O12),
                          s(10.6, 12.3, 19, crop=NAH), s(0.05, 2.3, d=1.9), s(12.55, 14.8, ENDE)]},
 # Ofen · Wender kippt Rand näher · Creme · Zwiebelringe · Schinkenwürfel · Ofen näher · Schnittlauch · Wender kippt Rand · Schnittlauch näher
 "FlammkuchenWrap": {"D": [s(10.05, 12.05, 4), s(0.8, 2.3, 7, crop=NAH), s(3.3, 5.05, 10), s(5.9, 7.05, 12), s(8.0, 9.8, 14, crop=O10), s(10.5, 12.05, 16, crop=NAH),
                           s(13.3, 14.8, 18), s(0.05, 2.3, d=2.0), s(13.3, 14.8, ENDE, crop=NAH)]},
 # Ofen · Löffel näher · Eiermilch · Eiermilch näher · Gabel legt Ananas (im Rohvideo NACH der Eiermilch) · Käse · Ofen näher · Löffel bricht an · Gabel auf dem Teller · Stück näher
 "ToastHawaiiAuflauf": {"D": [s(7.3, 9.55, 4), s(10.2, 11.8, 8, crop=NAH), s(0.05, 1.3, zeit=4.1), s(0.05, 1.3, zeit=5.0, crop=NAH), s(3.0, 4.4, 16), s(5.6, 7.05, 18),
                              s(7.8, 9.55, 21, crop=NAH), s(9.8, 11.8, d=2.5), s(12.55, 13.05, d=0.62), s(14.05, 14.8, ENDE, crop=NAH)]},
 # rühren (erst ab 8,5: davor springt der Pfannenwender) · Ei gießen · Ei näher · Reis · Erbsen und Möhren · rühren näher · Sojasoße · Frühlingszwiebeln · Frühlingszwiebeln näher
 "EierReisPfanne": {"D": [s(8.5, 9.8, 2), s(0.05, 1.05, 6), s(0.05, 1.05, 9, crop=NAH), s(3.4, 4.8, 11), s(5.7, 7.3, 14), s(8.6, 9.8, 15, crop=NAH), s(10.05, 12.05, 18), s(12.55, 14.8, zeit=10.6),
                          s(12.55, 14.8, ENDE, crop=NAH)]},
 # Ofen · Soße näher · Paprika rieselt · Pommes aufs Blech · Wurstscheiben · Ofen näher · Soße über die Wurst · Currypulver · Currypulver näher
 "CurrywurstBlech": {"D": [s(10.05, 12.3, 3), s(0.6, 2.3, 6, crop=NAH), s(3.0, 4.6, zeit=4.2), s(5.9, 7.3, 10), s(7.8, 9.05, 12), s(10.6, 12.3, 14, crop=NAH), s(0.05, 2.3, 18), s(12.55, 14.8, zeit=12.3),
                           s(12.55, 14.8, ENDE, crop=NAH)]},
 # Ofen · Wender schiebt · mischen · mischen näher · Paprika und Zwiebeln aufs Blech · Ofen näher · Ajvar ins Joghurt · Gabel dippt (N1) · Gabel nah (N1)
 "CevapciciBlech": {"D": [s(7.55, 10.05, 3), s(1.3, 2.3, 6), s(2.8, 4.05, zeit=4.55), s(2.8, 4.05, 12, crop=NAH), s(5.3, 7.3, 16), s(8.5, 10.05, 18, crop=NAH),
                          s(10.3, 11.55, zeit=9.85), s(16.0, 19.0, zeit=12.0), s(20.3, 21.8, ENDE)]},
 # Ofen · Soße näher · Stampfer · Hack · Cheddar · Ofen näher · Soße im Zickzack · Gurkenwürfel · Gurkenwürfel näher
 "CheeseburgerKartoffeln": {"D": [s(10.05, 11.8, 3), s(0.05, 1.8, 5, crop=NAH), s(2.55, 4.8, 9), s(6.2, 7.3, zeit=6.2), s(8.7, 9.8, 13), s(10.7, 11.8, 14, crop=NAH),
                                  s(0.05, 1.8, 17), s(12.8, 14.8, zeit=11.7, crop=U76), s(12.8, 14.8, ENDE, crop=U64)]},
 # in Bröseln wälzen · rühren · glatter Teig · Schaumkelle · Brösel rösten · Zimt · Beerensoße · Beerensoße näher · Gabel teilt · Hälften nah
 "QuarkKloesschen": {"D": [s(0.05, 2.3, 5), s(2.55, 3.8, zeit=3.75), s(4.05, 4.8, 10), s(5.05, 7.3, 14), s(8.0, 9.05, zeit=6.95), s(9.3, 10.05, 17), s(10.3, 12.3, 19),
                           s(10.3, 12.3, d=1.9, crop=NAH), s(12.55, 14.05, d=1.9), s(14.3, 14.8, ENDE, crop=NAH)]},
 # Schokolade läuft · Schneebesen · Schneebesen näher · Teig in die Form · Ofen · Schokolade näher · Haselnüsse · Haselnüsse näher · Gabel · Stück nah
 "OfenDonuts": {"F": [s(0.05, 2.05, 3), s(2.8, 4.05, zeit=3.45), s(2.8, 4.05, 8, crop=NAH), s(5.7, 7.3, 12), s(8.3, 10.05, 14), s(0.6, 2.05, zeit=7.85, crop=NAH), s(10.6, 12.3, 18),
                      s(10.9, 12.3, d=1.25, crop=NAH), s(12.55, 14.05, d=1.9), s(14.3, 14.8, ENDE, crop=NAH)]},
 # Ofen · Nudeln in die Form · Apfelwürfel · Quarkguss · Zimt · Ofen näher · Löffel bricht an · Gabel hebt Bissen (N1) · Bissen näher (N1)
 "SuesserNudelauflauf": {"D": [s(10.05, 12.05, 2), s(3.2, 4.8, 6), s(5.3, 7.3, 10), s(0.05, 2.3, 13), s(8.5, 9.8, 15), s(10.3, 12.05, 17, crop=NAH), s(12.3, 13.05, zeit=9.1),
                               s(15.05, 17.3, zeit=11.1), s(18.0, 19.8, ENDE, crop=NAH)]}}
ERST = {"PizzaSchnecken": {"D": "Ofen"}, "FlammkuchenWrap": {"D": "Ofen"}, "ToastHawaiiAuflauf": {"D": "Ofen"}, "EierReisPfanne": {"D": "Reis wird in der Pfanne gerührt"},
        "CurrywurstBlech": {"D": "Ofen"}, "CevapciciBlech": {"D": "Ofen"}, "CheeseburgerKartoffeln": {"D": "Ofen"}, "QuarkKloesschen": {"D": "Klößchen werden in Bröseln gewälzt"},
        "OfenDonuts": {"F": "Schokolade läuft über die Donuts"}, "SuesserNudelauflauf": {"D": "Ofen"}}
ROH2 = {"CevapciciBlech": "trjan/roh/CevapciciBlech_N1.mp4", "SuesserNudelauflauf": "trjan/roh/SuesserNudelauflauf_N1.mp4"}
def jobs(namen=None):
    T = json.load(open(HIER + "/trj04_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j04",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj04_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
