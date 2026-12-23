# -*- coding: utf-8 -*-
# Schnittplan So 27.12.2026 für tools/testreels/fassungen.py: 10 Probe-Reels T111–T120.
# Neu (Kev 23.12., 17:45, nach dem Trial-Reels-Playbook): 10 verschiedene Gerichte, jedes nur EINMAL (eine Fassung, kein zweiter Durchlauf).
#   5× D (Handlung oder Hitze zuerst) · 5× F (fertiges Gericht zuerst), alle mit Stimme, Untertiteln und kurzer Frage oben.
# „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt. Stimm-Links stehen in einer privaten Datei (nicht im Repo).
#   python3 plan2712.py > plan_2712.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
# Was ich in den Rohvideos weglasse (geprüft auf Großbögen und mit der Lupe, „Keine KI-Fehler“ und „kein Markenschriftzug“):
#   BrotChips        erstes Video verworfen (dicke Scheiben, Schüssel sah nach Kartoffelchips aus, Zeichen auf dem Messer) → BrotChips2. Dort Dip-Szene nur bis 14,1 (danach gezackter Dip-Rand).
#   Apfelringe       Messer-Szene: Zeichen auf der Klinge (rechts) und Brandstempel im Brett (unten rechts) → Ausschnitt APF. Teig-Rühren nicht gebraucht.
#   QuetschKartoffeln Ofen: Schriftzug unten rechts → Ausschnitt OFQ. Schluss-Szene hat bei 13,29 einen Schnitt → zwei Teile.
#   BlumenkohlWings  Messer-Szene ganz weg (Zeichen auf der Klinge), der Sprecher braucht sie nicht.
#   RotkohlFlammkuchen 8,0–8,6 Finger am oberen Rand → erst ab 8,65 und näher; Anschnitt (12,5–15) weg: der Boden sieht dort aus wie dicker Blätterteig, gesprochen wird „Wrap“.
#   RaclettePizza    Schüssel-Szene weg (darin liegt ein Eigelb, im Rezept ist kein Ei); Glas nur bis 6,42 (danach klebt der Teig am Glas und kippt);
#                    Soße/Belag: Fingerspitzen am oberen Rand → OBW; Heber: Finger unten links bis 9,6 → ab 9,9 und HEB; Glas: Fingerspitzen ganz oben → GLA.
#   GefuellteEier    Ei halbieren: Fingerspitze am oberen Rand bei 3,6 → näher (NAH). Anfang: Fingerspitzen am Sieb ganz oben rechts → EIA (erst auf dem Großbogen des fertigen Reels gesehen).
#   BlechFrikadellen Schüssel: Fingerspitzen links unten und rechts → FRI (enger als NAH; mit NAH blieb bei 4,7 s im Reel eine Fingerspitze am rechten Rand). Platt drücken nicht gebraucht.
#   MandarinenQuark  Anfangsszene nur bis 1,4 (danach Loch mit regelmäßigem Punktmuster); Unterheben nur bis 11,3 (danach rötliche Schlieren).
#   Zwiebelringe     Dip-Szene nur 12,1–13,4 (danach hängt der Dip in Zacken am Ring).
# Gewählte Stimm-Fassungen (stimmen_pruefen.py, Ähnlichkeit zu Kevs Probe): BrotChips c 0,874 · Apfelringe c 0,873 · QuetschKartoffeln a 0,896 · BlumenkohlWings c 0,871 · RotkohlFlammkuchen a 0,906 ·
#   RaclettePizza a 0,860 · GefuellteEier a 0,902 · BlechFrikadellen c 0,901 · MandarinenQuark a 0,863 · Zwiebelringe a 0,883 (alle Wörter richtig; bei BrotChips b hörte Whisper „Macht“ → c).
# Am Schluss fehlt oft Material für den Nachlauf (1,5 s): dort stehen feste Dauern (d=…) und ein Schlussbild aus einer schon gezeigten Szene, näher herangeholt.
import json, sys, os
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
HIER = os.path.dirname(os.path.abspath(__file__))
def s(a, b, bis=None, halt="ganz", crop=None, d=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("d", d), ("halt", halt), ("crop", crop)):
        if v is not None: p[k] = v
    return p
E, ENDE = "ende", "ende"
NAH = [0.10, 0.16, 0.90, 0.96]   # zweite Verwendung einer Szene, näher heran; schneidet auch Fingerspitzen am Rand weg
APF = [0.0, 0.01, 0.78, 0.79]    # Apfel schneiden: ohne Zeichen auf der Klinge und ohne Stempel im Brett
OFQ = [0.05, 0.08, 0.85, 0.88]   # Quetschkartoffeln im Ofen: ohne Schriftzug unten rechts
OBW = [0.08, 0.14, 0.92, 0.98]   # Raclette Soße/Belag: ohne den oberen Rand
HEB = [0.12, 0.10, 0.92, 0.90]   # Raclette Heber: ohne die Ecke unten links
GLA = [0.02, 0.04, 0.98, 1.0]    # Raclette Glas: Fingerspitzen ganz oben am Rand (6,1–6,3 s) weg
EIA = [0.03, 0.06, 0.97, 1.0]    # Eier-Platte: Fingerspitzen am Sieb ganz oben rechts (0,2–0,6 s) weg
FRI = [0.10, 0.16, 0.84, 0.90]   # Frikadellen-Schüssel: Fingerspitze am rechten Rand (roh etwa 4,2–4,35 s, x ab 0,88) weg
ROH = {"BrotChips": "BrotChips2"}  # zweites Rohvideo (das erste wurde verworfen)
# Sprecher (Wort-Nummern):
#   BrotChips   0 Brot zu hart? 3 Mach Chips draus. 6 Hauchdünn schneiden, 8 mit Öl und Paprika bepinseln, 13 im Ofen knusprig backen. 17 Dazu Kräuter-Dip. 19 Eine Portion hat 22 nur 185 Kalorien.
#   Apfelringe  0 Äpfel übrig? 2 Ab in den Teig. 6 In dicke Ringe schneiden, 10 durch Pfannkuchenteig ziehen, 13 in wenig Butter goldbraun backen. 18 Zimt drüber. 20 Ein Ring hat 23 nur 75 Kalorien.
#   Quetsch     0 Kartoffeln übrig? 2 Einfach platt drücken. 5 Kräuteröl drauf, 7 Käse drüber, 9 im Ofen knusprig backen. 13 Dazu ein Klecks Kräuterquark. 17 Eine Portion hat 20 nur 265 Kalorien.
#   Blumenkohl  0 Blumenkohl langweilig? 2 Mach Wings draus. 5 Röschen im Würzteig wenden, 9 im Ofen knusprig backen, 13 mit Honig-Glasur bepinseln. 16 Dazu Schnittlauch-Dip. 18 Eine Portion hat 21 nur 190 Kalorien.
#   Rotkohl     0 Rotkohl übrig? 2 Ab auf den Flammkuchen. 6 Schmand auf einen Wrap, 10 Rotkohl, 11 Zwiebeln und Feta drauf, 15 zehn Minuten in den Ofen. 20 Ein Flammkuchen hat 23 nur 380 Kalorien.
#   Raclette    0 Raclette mal anders? 3 Pizza ins Pfännchen. 6 Skyr-Teig platt drücken, 9 Tomate, 10 Schinken und Käse drauf, 14 ab unter den Grill. 18 Ein Pfännchen hat 21 nur 135 Kalorien.
#   Eier        0 Snack für Silvester? 3 Gefüllte Eier. 5 Eigelb mit Frischkäse und Senf 10 cremig rühren, 12 in die Hälften spritzen. 16 Paprika und Schnittlauch drauf. 20 Eine Hälfte hat 23 nur 60 Kalorien.
#   Frikadellen 0 Frikadellen für alle? 3 Ab aufs Blech. 6 Hack, Quark und Haferflocken verrühren, 11 Kugeln aufs Blech setzen, 15 im Ofen braun backen. 19 Eine Frikadelle hat 22 nur 75 Kalorien.
#   Quark       0 Quarkspeise ohne Sahne? 3 Nimm Sprudel. 5 Ein Schuss Mineralwasser in den Quark, 11 kräftig aufschlagen, 13 bis er cremig ist. 17 Mandarinen unterheben. 19 Eine Portion hat 22 nur 115 Kalorien.
#   Zwiebel     0 Zwiebelringe ohne Fritteuse? 3 Ab in den Ofen. 7 Dicke Ringe schneiden, 10 erst in Ei, 13 dann in Cornflakes wenden, 17 goldbraun backen. 19 Eine Portion hat 22 nur 225 Kalorien.
P = {
 "BrotChips": {      # D: Messer schneidet Baguette · näher · Pinsel · Ofen · Dip · Chip in den Dip · volle Schüssel
  "D": [s(0.05, 2.05, 5), s(0.6, 2.45, 8, "ganz", NAH), s(2.6, 4.95, 13), s(5.1, 7.45, 17), s(7.9, 9.7, 20), s(12.55, 14.15, 24), s(10.45, 12.45, ENDE)]},
 "Apfelringe": {     # F: Turm mit Zimt · Apfel schneiden · durch den Teig · Pfanne · Zimt näher · Ring aufbrechen
  "F": [s(10.3, 12.4, 6), s(3.3, 4.9, 10, "ganz", APF), s(8.2, 10.1, 13), s(0.05, 2.45, 18), s(10.5, 12.4, 24, "ganz", NAH), s(12.55, 14.95, ENDE)]},
 "QuetschKartoffeln": {  # D: Glas · Kräuteröl · Käse · Ofen · Quark · Gabel (zwei Teile) · Schlussbild Turm mit Quark
  "D": [s(0.05, 2.7, 5), s(5.2, 6.7, 7), s(6.7, 7.72, 9), s(7.85, 10.2, 13, "ganz", OFQ), s(10.35, 12.1, 17), s(12.3, 13.2, 21), s(13.35, 14.95, None, "ganz", None, 1.7),
        s(10.75, 12.1, ENDE, "ganz", NAH)]},
 "BlumenkohlWings": {    # F: Teller mit Dip · Ofen (gebräunt) · Würzteig · Ofen-Zeitraffer · Glasur · Dip näher · aufbrechen
  "F": [s(0.3, 2.45, 2), s(8.9, 10.3, 5, "ganz", NAH), s(5.1, 7.4, 9), s(7.6, 9.4, 13), s(10.5, 12.4, 16), s(0.05, 2.45, 22, "ganz", NAH), s(12.6, 14.95, ENDE)]},
 "RotkohlFlammkuchen": { # D: Ofen · Schmand · Rotkohl · Zwiebeln + Feta · Ofen näher · Honig
  "D": [s(0.05, 2.95, 6), s(3.95, 5.35, 10), s(6.0, 7.3, 12), s(8.65, 10.35, 17, "ganz", NAH), s(0.5, 2.95, None, "ganz", NAH, 2.45), s(10.46, 12.42, ENDE)]},
 "RaclettePizza": {      # D: Grill · Pizza aus dem Pfännchen · Glas drückt Teig · Soße · Belag · Grill näher · Käsefäden
  "D": [s(0.4, 2.4, 3), s(9.9, 11.5, 6, "ganz", HEB), s(5.05, 6.42, 9, "ganz", GLA), s(7.05, 7.95, None, "ganz", OBW, 0.9), s(8.05, 9.4, 14, "ganz", OBW), s(0.6, 2.4, 20, "ganz", NAH), s(11.9, 14.95, ENDE)]},
 "GefuellteEier": {      # F: volle Platte mit Paprika · Ei halbieren · Creme rühren · spritzen · Schnittlauch · eine Hälfte auf der Gabel
  "F": [s(0.05, 2.45, 4, "ganz", EIA), s(2.6, 4.7, 8, "ganz", NAH), s(5.4, 7.45, 12), s(7.7, 9.1, 16), s(10.2, 12.05, 21), s(12.2, 14.95, ENDE)]},
 "BlechFrikadellen": {   # D: Ofen · Schüssel · Kugeln aufs Blech · Ofen näher · Turm mit Senf · aufbrechen
  "D": [s(0.05, 2.45, 6), s(2.6, 4.95, 11, "ganz", FRI), s(5.2, 6.7, 15), s(0.6, 2.45, 19, "ganz", NAH), s(9.9, 12.0, 24), s(12.55, 14.95, ENDE)]},
 "MandarinenQuark": {    # F: Löffel hebt die Creme · Löffel taucht ein · Sprudel · aufschlagen · Mandarinen · unterheben · Löffel näher
  "F": [s(12.7, 14.95, 3), s(0.05, 1.4, 5), s(2.6, 4.95, 11), s(5.1, 7.7, 17), s(7.9, 10.0, 21), s(10.15, 11.3, 24), s(12.9, 14.95, ENDE, "ganz", NAH)]},
 "Zwiebelringe": {       # F: Turm mit Dip · Ofen · schneiden · Ei · Cornflakes · Ofen näher · Ring in den Dip · Turm näher
  "F": [s(9.75, 12.05, 3), s(0.05, 1.3, 7), s(2.9, 4.3, 10), s(5.9, 7.2, 13), s(7.5, 9.2, 17), s(1.3, 2.7, 19, "ganz", NAH), s(12.1, 13.4, None, "ganz", None, 1.38),
        s(9.75, 12.05, ENDE, "ganz", NAH)]}}
HOOK = {"BrotChips": "Brot zu hart?|Mach Chips draus!", "Apfelringe": "Äpfel übrig?|Ab in den Teig!", "QuetschKartoffeln": "Kartoffeln übrig?|Einfach platt drücken!",
        "BlumenkohlWings": "Blumenkohl langweilig?|Mach Wings draus!", "RotkohlFlammkuchen": "Rotkohl übrig?|Ab auf den Flammkuchen!", "RaclettePizza": "Raclette mal anders?|Pizza ins Pfännchen!",
        "GefuellteEier": "Snack für Silvester?|Gefüllte Eier!", "BlechFrikadellen": "Frikadellen für alle?|Ab aufs Blech!", "MandarinenQuark": "Quarkspeise ohne Sahne?|Nimm Sprudel!",
        "Zwiebelringe": "Zwiebelringe ohne Fritteuse?|Ab in den Ofen!"}
ERST = {"BrotChips": {"D": "Baguette schneiden"}, "Apfelringe": {"F": "Turm mit Zimt"}, "QuetschKartoffeln": {"D": "Glas drückt die Kartoffel platt"}, "BlumenkohlWings": {"F": "Teller mit Dip"},
        "RotkohlFlammkuchen": {"D": "Ofen-Zeitraffer"}, "RaclettePizza": {"D": "Pfännchen unter dem Grill"}, "GefuellteEier": {"F": "volle Platte"}, "BlechFrikadellen": {"D": "Ofen-Zeitraffer"},
        "MandarinenQuark": {"F": "Löffel in die Quarkspeise"}, "Zwiebelringe": {"F": "Turm mit Dip"}}
def jobs(namen=None):
    T = json.load(open(HIER + "/tr2712_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": HF + f"testreels2712/roh/{ROH.get(n, n)}.mp4", "voice": None, "text": T[n]["sprecher"], "ziel": "testreels2712",
             "fassungen": {x: {"teile": t, "hook": HOOK[n], "art": f"{ERST[n][x]} zuerst · Frage oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__": print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
