# -*- coding: utf-8 -*-
# Schnittplan Fr 25.12.2026 für tools/testreels/fassungen.py: Probe-Reels T071 ff. (je Gericht EIN Rohvideo mit 6 Szenen, zwei Fassungen) und die drei öffentlichen Reels.
# Alle Fassungen haben Stimme, Untertitel und oben eine kurze Frage mit Antwort. Getestet wird nur der Anfang:
#   D Handlung oder Hitze zuerst (wie Fassung D vom 22.–24.12., damit sich die Zahlen zusammenrechnen lassen) · F fertiges Gericht zuerst (neu, sonst alles gleich)
# „bis“ = Nummer des Sprecher-Worts, bei dem die nächste Szene beginnt. Stimm-Links stehen in einer privaten Datei (nicht im Repo).
#   python3 plan2512.py > plan_2512.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
import json, sys, os
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
HIER = os.path.dirname(os.path.abspath(__file__))
def s(a, b, bis=None, halt="ganz", crop=None, d=None):
    p = {"q": [round(a, 3), round(b, 3)]}
    for k, v in (("bis", bis), ("d", d), ("halt", halt), ("crop", crop)):
        if v is not None: p[k] = v
    return p
E, ENDE = "ende", "ende"
NAH = [0.10, 0.16, 0.90, 0.96]   # zweite Verwendung einer Szene, näher heran
# Spaghetti-Pizza schneiden erst ab 10,85 s (davor ist oben am Messer eine Fingerspitze zu sehen).
# Sprecher (Wort-Nummern):
#   Puffer    0 Kartoffelpuffer ohne Fettspritzer. 3 Kartoffeln reiben, 5 Ei und Haferflocken dazu, 9 ab ins Waffeleisen. 12 Außen knusprig, 14 innen weich, 16 dazu Apfelmus. 18 Eine Waffel hat 21 nur 140 Kalorien.
#   Püree     0 Püree übrig? 2 Ei und Mehl dazu, 6 Mozzarella in die Mitte, 10 ab in die Pfanne. 14 Außen knusprig, 16 innen 17 zieht der Käse Fäden. 21 Ein Taler hat 24 nur 120 Kalorien.
#   Weihn.    0 Weihnachtsmann übrig? 2 Daraus wird ein Kuchen 6 aus nur zwei Zutaten. 10 Schokolade schmelzen, 12 Eier trennen, 14 Eischnee unterheben 16 und ab in den Ofen. 21 Ein Stück hat 24 nur 210 Kalorien.
#   Nudel     0 Nudeln übrig? 2 Mach Pizza draus. 5 Spaghetti mit Ei und Käse mischen, 11 ab in die Pfanne und knusprig braten. 18 Tomatensoße, 19 Schinken, Käse drauf. 22 Ein Stück hat 25 nur 325 27 Kalorien.
#   Fondue    0 Käsefondue ohne Topf. 3 Brot aushöhlen, 5 Frischkäse, Käse und Milch verrühren, 10 hinein damit und 13 ab in den Ofen. 17 Brotwürfel eintunken, fertig. 20 Eine Portion hat 23 nur 305 Kalorien.
#   Stollen   0 Stollen übrig? 2 Ab in die Pfanne. 6 Scheiben 7 in Eiermilch tunken, 10 goldbraun braten, 12 warme Vanillesoße darüber. 15 Innen weich, 17 außen knusprig. 19 Eine Scheibe hat 22 nur 23 320 Kalorien.
#   Milchreis 0 Milchreis als Kuchen? 3 Ja, das geht. 6 Milchreis kochen, 8 mit Skyr und Eiern verrühren, 13 ab in die Form. 17 Goldbraun backen, 19 Zimt drüber. 21 Ein Stück hat 24 nur 160 Kalorien.
#   Braten    0 Braten übrig? 2 Ab ins Brötchen. 5 Fleisch zupfen, 7 in der Soße erhitzen 11 und auf den Rotkohl legen. 16 Senfsoße mit 18 Skyr drüber, 20 Deckel drauf. 22 Ein Burger 24 hat nur 450 Kalorien.
P = {
 "PufferWaffeln": {
  "D": [s(0.05, 2.45, 3), s(2.55, 5.1, 9), s(5.25, 7.3, 12), s(7.6, 9.2, 14), s(1.0, 2.45, 16, E, NAH), s(10.5, 12.4, 21), s(12.55, 14.95, ENDE)],
  "F": [s(10.5, 12.4, 3), s(2.55, 5.1, 9), s(5.25, 7.3, 12), s(7.6, 9.2, 14), s(0.05, 2.45, 18), s(11.0, 12.4, 21, E, NAH), s(12.55, 14.95, ENDE)]},
 "PuereeTaler": {
  "D": [s(0.05, 2.45, 2), s(3.1, 4.7, 6), s(5.85, 7.4, 10), s(8.35, 10.4, 14), s(1.5, 2.85, 16, E, NAH), s(10.55, 12.7, 24), s(12.8, 14.97, ENDE)],
  "F": [s(10.55, 12.7, 2), s(3.1, 4.7, 6), s(5.85, 7.4, 10), s(8.35, 10.4, 14), s(0.05, 2.45, 17), s(10.9, 12.7, 24, "ganz", NAH), s(12.8, 14.97, ENDE)]},
 "WeihnachtsmannKuchen": {
  "D": [s(0.05, 1.9, 2), s(12.5, 13.9, 8), s(1.3, 2.45, 10, "ganz", NAH), s(2.6, 4.9, 12), s(5.6, 7.45, 14), s(7.6, 9.9, 16), s(10.3, 12.35, 24), s(12.55, 14.95, ENDE)],
  "F": [s(12.5, 14.95, 2), s(0.05, 2.45, 10), s(2.6, 4.9, 12), s(5.6, 7.45, 14), s(7.6, 9.9, 16), s(10.3, 12.35, 24), s(12.5, 14.95, ENDE, "ganz", NAH)]},
 "NudelPizza": {
  "D": [s(0.05, 2.45, 5), s(2.55, 4.95, 11), s(5.05, 7.3, 18), s(7.6, 8.9, 19), s(9.0, 10.15, 22), s(10.85, 11.9, 25), s(12.2, 14.95, ENDE)],
  "F": [s(13.0, 14.95, 5), s(2.55, 4.95, 11), s(5.05, 7.3, 18), s(7.6, 8.9, 19), s(9.0, 10.15, 22), s(0.4, 2.45, 25), s(10.85, 11.9, 27), s(12.1, 14.95, ENDE, "ganz", NAH)]},
 "FondueBrot": {
  "D": [s(0.05, 2.45, 3), s(3.3, 5.1, 5), s(5.3, 7.6, 10), s(7.9, 10.0, 13), s(1.0, 2.45, 17, "ganz", NAH), s(10.3, 12.35, 20), s(8.4, 9.4, 23, E, NAH), s(12.5, 14.95, ENDE)],
  "F": [s(12.5, 14.95, 3), s(3.3, 5.1, 5), s(5.3, 7.6, 10), s(7.9, 10.0, 13), s(0.05, 2.45, 17), s(10.3, 12.35, 20), s(8.4, 9.4, 23, E, NAH), s(12.55, 14.97, ENDE, "ganz", NAH)]},
 "StollenRitter": {
  "A": [s(2.75, 4.6, 2), s(0.1, 1.9, 6), s(7.8, 9.9, 10), s(1.3, 2.45, 12), s(10.48, 12.6, 17), s(1.3, 2.45, 19, E, NAH), s(11.3, 12.6, 23, E, NAH), s(12.75, 14.97, ENDE)]},
 "MilchreisKuchen": {
  "A": [s(0.05, 2.45, 3), s(12.9, 14.6, 6), s(2.6, 4.4, 8), s(5.3, 7.4, 13), s(7.55, 8.75, 17), s(1.0, 2.45, 19, E, NAH), s(10.05, 12.3, 24), s(12.5, 14.95, ENDE)]},
 "BratenBurger": {
  "A": [s(10.25, 12.4, 5), s(2.6, 4.4, 7), s(0.1, 2.3, 11), s(7.55, 10.05, 16), s(5.35, 6.35, 18), s(10.3, 12.4, 24, "ganz", NAH), s(12.55, 14.95, ENDE)]}}
HOOK = {"PufferWaffeln": "Reibekuchen ohne Pfanne?|Ab ins Waffeleisen!", "PuereeTaler": "Püree übrig?|Mach Käse-Taler draus!", "WeihnachtsmannKuchen": "Weihnachtsmann übrig?|Ab in den Kuchen!",
        "NudelPizza": "Nudeln übrig?|Mach Pizza draus!", "FondueBrot": "Fondue ohne Topf?|Ab ins Brot!", "StollenRitter": "Stollen übrig?|Ab in die Pfanne!",
        "MilchreisKuchen": "Milchreis als Kuchen?|Ja, das geht!", "BratenBurger": "Braten übrig?|Ab ins Brötchen!"}
ERST = {"PufferWaffeln": {"D": "Waffeleisen geht auf", "F": "Stapel mit Apfelmus"}, "PuereeTaler": {"D": "Taler wenden", "F": "Käsefäden"}, "WeihnachtsmannKuchen": {"D": "Weihnachtsmann zerbricht", "F": "Kuchenstück"},
        "NudelPizza": {"D": "Käse schmilzt", "F": "Käsefäden"}, "FondueBrot": {"D": "Ofen-Zeitraffer", "F": "Käsefäden"}, "StollenRitter": {"A": "Stollen anschneiden"}, "MilchreisKuchen": {"A": "Ofen-Zeitraffer"},
        "BratenBurger": {"A": "Soße und Deckel drauf"}}
def jobs(namen=None):
    T = json.load(open(HIER + "/tr2512_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": HF + f"testreels2512/roh/{n}.mp4", "voice": None, "text": T[n]["sprecher"], "ziel": "testreels2512",
             "fassungen": {x: {"teile": t, "hook": HOOK[n], "art": f"{ERST[n][x]} zuerst · Frage oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
if __name__ == "__main__": print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
