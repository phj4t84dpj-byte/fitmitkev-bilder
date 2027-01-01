# -*- coding: utf-8 -*-
# Schnittplan Januar-Test-Reels, Paket J07 (für So 10.1.2027) für tools/testreels/fassungen.py: 10 Probe-Reels, jedes Gericht nur EINMAL.
#   10× D (Hitze oder Handlung zuerst), alle mit Stimme, Untertiteln und zwei kurzen Zeilen oben.
# „bis“ = Nummer des Sprecher-Worts (ab 0 gezählt), bei dem die nächste Szene beginnt; „zeit“ = Sekunde im fertigen Reel, an der der Teil endet. Stimm-Links stehen in einer privaten Datei (nicht im Repo).
#   python3 plan_j07.py > plan_j07.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
# Rohvideos: HF trjan/roh/<Name>.mp4 (alle auf dem 60er-Bogen gesichtet, am Fr 1.1. noch einmal vor dem Texten).
# Was ich weglasse („Keine KI-Fehler“):
#   SkyrBrownies           Gabel nur 12,55–13,8 (danach verformt sich das Stück)
#   WindbeutelDessert      Soße nur 0,05–0,55 oder 1,3–2,3 (dazwischen setzt der Strahl aus) · Creme 5,3–6,3 und 6,8–7,55 (bei 6,55 springt der Strahl) · Löffel nur 10,55–11,55 · Schale 12,8–14,3
#   QuarkBagels            Gabel nur 0,05–1,55 · Pinsel nur 5,05–6,3
#   WrapAuflauf            Löffel nur 0,05–1,05 (bei 1,3–1,55 wirkt er durchsichtig)
#   KokosButtermilchKuchen Teig 0,3–2,05 (danach zwei Strahlen) · Kokos nur 5,3–6,55 (bei 6,8 springt die Schale) · Heber 10,8–12,05 · Gabel 12,55–14,3
# Erste Einstellung höchstens 2–3 s und Bewegung ab dem ersten Bild (Kev 29.12.); keine Szene über 1,4-fach gedehnt; Schluss immer das fertige Gericht.
# Zwei Teile nacheinander OHNE Wechsel des Ausschnitts dürfen sich im Rohvideo nicht überlappen (Prüfung unten).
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
OB88 = [0.06, 0.0, 0.94, 0.88]      # unten 12 % weg
L80 = [0.0, 0.10, 0.80, 0.90]      # rechter Rand 20 % weg
P = {
 # Creme-Guss · Stücke näher · Limo in den Teig · Teig in die Form · Ofen · Creme-Guss näher · Mandarinen · Stücke weit · Stücke näher
 "FantaKuchen": {"D": [s(0.05, 1.8, 3), s(12.3, 14.05, 6, crop=NAH), s(2.8, 4.55, 11), s(5.55, 7.05, 15), s(8.05, 9.05, 16), s(0.3, 2.05, 18, crop=NAH), s(10.3, 12.05, 20),
                       s(12.3, 14.8, zeit=11.03), s(12.55, 14.8, ENDE, crop=NAH)]},
 # Heber schiebt ein Stück · Gabel · Kakao · Teig in die Form · Schokodrops · Ofen · Stück näher · Gabel näher
 "SkyrBrownies": {"D": [s(0.05, 2.3, 4), s(12.55, 13.8, 6), s(2.8, 4.8, 12), s(5.55, 7.3, 16), s(7.8, 9.55, 18), s(10.3, 11.55, 19), s(0.05, 2.3, zeit=11.51, crop=NAH),
                        s(12.55, 13.8, ENDE, crop=NAH)]},
 # Heber zieht ein Stück heraus · Ofen · Milch zu Quark und Mehl · Butterflöckchen · Mandeln · Ofen · Milch tränken · Stück weit · Stück näher
 "ButterkuchenBlech": {"D": [s(0.05, 2.3, 3), s(10.8, 12.3, 5), s(3.05, 5.05, 10), s(5.3, 7.3, 14), s(7.8, 9.3, 16), s(10.05, 10.8, 17), s(12.8, 14.55, 20),
                             s(0.05, 2.3, zeit=11.08), s(0.3, 2.3, ENDE, crop=NAH)]},
 # Kirschsoße fließt · Löffel · Schale · Windbeutel in die Form · Creme (zwei Teile) · Topf · Soße näher · Löffel näher · Schale weit · Schale näher
 "WindbeutelDessert": {"D": [s(1.3, 2.3, 1), s(10.55, 11.55, 4), s(12.8, 14.3, 7), s(3.05, 4.8, 11), s(5.3, 6.3, zeit=5.75), s(6.8, 7.55, 13), s(8.05, 10.05, 16),
                             s(1.3, 2.3, 18, crop=NAH), s(10.55, 11.55, zeit=10.42, crop=NAH), s(12.8, 14.3, zeit=11.8), s(12.8, 14.3, ENDE, crop=NAH)]},
 # Gabel öffnet einen Bagel · Ofen · Mehl zum Frischkäse · rohe Ringe im Ofen · Pinsel · Sesam · Ofen · Schnittlauch weit · Schnittlauch näher
 "QuarkBagels": {"D": [s(0.05, 1.55, 3), s(10.3, 12.3, 6), s(2.8, 4.8, 11), s(10.05, 10.8, 13, crop=NAH), s(5.05, 6.3, 16), s(8.05, 9.55, 18), s(10.8, 12.3, 20),
                       s(12.55, 14.8, zeit=12.31), s(12.8, 14.8, ENDE, crop=NAH)]},
 # Ofen · Löffel zieht Käsefäden · Hack auf den Wrap · Tomatensoße über die Rollen · Käse · Ofen näher · Frühlingszwiebeln · Frühlingszwiebeln näher · Löffel näher
 "WrapAuflauf": {"D": [s(10.3, 12.3, zeit=1.62), s(0.05, 1.05, 6), s(3.05, 4.8, 11), s(5.05, 7.3, 14), s(7.8, 9.55, 16), s(10.05, 11.05, 17, crop=NAH), s(12.55, 14.8, zeit=10.8),
                       s(13.05, 14.8, zeit=13.15, crop=NAH), s(0.05, 1.05, ENDE, crop=NAH)]},
 # Teig fließt in die Form · Gabel · Buttermilch zu Mehl und Eiern · Teig näher · Kokosraspel · Ofen · Heber zieht ein Stück · Gabel näher
 "KokosButtermilchKuchen": {"D": [s(0.3, 2.05, 3), s(12.55, 14.3, 7), s(2.8, 4.8, 13), s(0.8, 2.05, 16, crop=NAH), s(5.3, 6.55, 18), s(8.05, 9.3, 19), s(10.8, 12.05, zeit=11.1),
                                  s(12.55, 14.3, ENDE, crop=NAH)]},
 # BigMacRolle (Stimme b): Anfang und Schluss aus dem Nachdreh N2 (Rolle MIT Soße und Sesam; erst ab 16,3, davor wird aus dem Messer ein Heber).
 #   Der Teller aus N2 (20–25) zeigt Salat, der nicht im Rezept steht → nicht verwenden.
 "BigMacRolle": {"D": [s(16.3, 18.2, 4), s(7.8, 8.95, 8), s(2.85, 4.6, 14), s(5.1, 6.0, 15), s(9.4, 10.2, 16), s(10.6, 12.0, 18), s(12.85, 14.1, 20),
                       s(17.6, 19.8, zeit=11.4), s(17.8, 19.8, ENDE, crop=NAH)]},
 # HonigSenfHaehnchen (Stimme c): Marinade fließt zuerst; Blech nah bei „Alles auf ein Blech“; Pinsel in Echtzeit, der Ofen kommt etwas vor „backen“.
 "HonigSenfHaehnchen": {"D": [s(0.15, 2.4, zeit=2.9), s(10.8, 12.28, 7, crop=NAH), s(2.65, 4.55, 12), s(5.3, 7.4, zeit=8.4), s(7.65, 8.75, 17), s(10.03, 11.4, 19),
                              s(12.4, 14.9, zeit=13.2), s(12.9, 14.9, ENDE, crop=NAH)]},
 # BlechDoener (Stimme a): 3,3–3,6 im Rohvideo ist fehlerhaft (Fleisch wächst plötzlich) → davor und danach getrennt; Schluss aus dem Nachdreh N1 (Gabel hebt Streifen, dann ruhig nah).
 "BlechDoener": {"D": [s(0.15, 1.9, 3), s(2.55, 3.25, zeit=2.44), s(3.8, 4.8, 8), s(5.2, 5.85, 9), s(8.4, 9.65, 12), s(0.3, 2.05, 16, crop=NAH), s(10.45, 11.9, 18), s(12.6, 13.9, 20),
                       s(15.3, 17.6, zeit=12.0), s(20.3, 22.4, ENDE)]},
}
ERST = {"FantaKuchen": {"D": "Creme fließt über den Boden"}, "SkyrBrownies": {"D": "Heber schiebt ein Stück heraus"}, "ButterkuchenBlech": {"D": "Heber zieht ein Stück heraus"},
        "WindbeutelDessert": {"D": "Kirschsoße fließt über die Creme"}, "QuarkBagels": {"D": "Gabel öffnet einen Bagel"}, "WrapAuflauf": {"D": "Ofen"},
        "KokosButtermilchKuchen": {"D": "Teig fließt in die Form"}, "BigMacRolle": {"D": "Scheibe fällt, Käse zieht Fäden"}, "HonigSenfHaehnchen": {"D": "Marinade fließt über die Keulen"},
        "BlechDoener": {"D": "Fleischstreifen gleiten aufs Fladenbrot"}}
ROH2 = {"BigMacRolle": "trjan/roh/BigMacRolle_N2.mp4", "BlechDoener": "trjan/roh/BlechDoener_N1.mp4"}
def jobs(namen=None):
    T = json.load(open(HIER + "/trj07_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j07",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj07_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
