# -*- coding: utf-8 -*-
# Schnittplan Januar-Test-Reels, Paket J08 (für Mo 11.1.2027) für tools/testreels/fassungen.py: 10 Probe-Reels, jedes Gericht nur EINMAL.
#   10× D (Hitze oder Handlung zuerst), alle mit Stimme, Untertiteln und zwei kurzen Zeilen oben.
# „bis“ = Nummer des Sprecher-Worts (ab 0 gezählt), bei dem die nächste Szene beginnt; „zeit“ = Sekunde im fertigen Reel, an der der Teil endet. Stimm-Links stehen in einer privaten Datei (nicht im Repo).
#   python3 plan_j08.py > plan_j08.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
# Rohvideos: HF trjan/roh/<Name>.mp4 (alle auf dem 60er-Bogen gesichtet, am Fr 1.1. noch einmal vor dem Texten).
# Was ich weglasse („Keine KI-Fehler“):
#   MaulwurfKuchen      Teig nur bis 4,3 (danach wird der Strahl rötlich)
#   Buchteln            Soße über die Form nur 0,05–0,55 und 1,3–2,3 (dazwischen wandert der Strahl) · Pinsel nur 5,05–6,3
#   RigatoniTorte       Soße nur 2,55–3,8 und 4,3–4,8 (bei 4,05 springt der Topf) · Gabel nur 12,55–13,8 (ab 14,3 ein fremdes Bild)
#   Nusskuchen          Gabel nur bis 14,05
#   SchlemmerHaehnchen  Gabel nur 0,05–1,8
#   SchokoKirschKuchen  Kakao nur bis 4,3 (danach verschwindet die Schale in einem Bild) · Teig nur 5,3–6,8 (danach Strahl rötlich) · Heber nur 10,3–11,3 (danach sieht die Frucht wie eine Himbeere aus) · Gabel nur 12,55–14,05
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
P = {
 # MaulwurfKuchen (Stimme b): Krümel fallen auf die Creme · Teig in die Form · Ofen · Bananen · Creme · Krümel näher · Stück weit · Stück näher
 "MaulwurfKuchen": {"D": [s(0.05, 2.3, zeit=2.6), s(2.55, 4.3, 10), s(6.55, 7.3, 11), s(7.8, 9.55, 15), s(10.05, 11.8, 17), s(0.3, 2.05, 19, crop=NAH),
                          s(12.55, 14.8, zeit=10.8), s(12.8, 14.8, ENDE, crop=NAH)]},
 # Buchteln (Stimme a): Soße fließt über zwei Buchteln auf dem Teller · Gabel zieht eine Buchtel (nah) · Milch zu Quark und Mehl · Pinsel · Ofen · Soße über die Form (zwei Teile) · Gabel weit · Teller näher
 "Buchteln": {"D": [s(12.55, 14.8, zeit=1.9), s(10.8, 12.05, 7, crop=NAH), s(2.55, 4.8, 12), s(5.05, 6.3, 16), s(9.05, 9.8, 17), s(0.05, 0.55, zeit=7.55), s(1.3, 2.3, 19, crop=NAH),
                    s(10.05, 12.3, zeit=10.5), s(12.8, 14.8, ENDE, crop=NAH)]},
 # RigatoniTorte (Stimme a): Heber hebt ein Tortenstück, Käse zieht Fäden · Gabel am Stück · Soße über die stehenden Nudeln (zwei Teile) · Käse · Ofen · Basilikum · Stück weit · Stück näher
 "RigatoniTorte": {"D": [s(0.05, 2.3, 3), s(12.55, 13.8, zeit=3.6), s(2.55, 3.8, zeit=5.3), s(4.3, 4.8, zeit=5.95, crop=NAH), s(5.05, 7.3, 15), s(8.8, 9.8, 16), s(10.3, 12.05, 18),
                         s(0.05, 2.3, zeit=11.7), s(0.3, 2.3, ENDE, crop=NAH)]},
 # Nusskuchen (Stimme a): Klinge schneidet eine Scheibe ab · Gabel · gemahlene Nüsse in den Teig · Teig in die Kastenform · gehackte Nüsse · Ofen · Scheibe weit · Gabel näher
 "Nusskuchen": {"D": [s(0.3, 2.3, zeit=2.5), s(12.55, 14.05, 7), s(2.55, 4.8, 12), s(5.3, 7.05, 16), s(7.8, 9.8, 19), s(11.05, 12.3, 20),
                      s(0.3, 2.3, zeit=11.8), s(12.55, 14.05, ENDE, crop=NAH)]},
 # BiftekiBlech (Stimme a): Gabel öffnet ein Bifteki, Feta läuft heraus · dasselbe näher · Kartoffeln und Paprika aufs Blech · Pinsel · Ofen · Petersilie · Tzatziki · Blech · Gabel näher
 "BiftekiBlech": {"D": [s(0.05, 2.3, zeit=2.6), s(1.05, 2.3, 7, crop=NAH), s(2.55, 4.8, 12), s(5.05, 6.3, 14), s(9.05, 9.8, 15), s(10.05, 11.8, 17), s(12.8, 14.55, 19),
                        s(10.55, 12.3, zeit=11.7), s(0.3, 2.3, ENDE, crop=NAH)]},
 # SchlemmerHaehnchen (Stimme b): Gabel öffnet ein Filet · Heber hebt ein Filet · Kräuterbrösel · Brühe · Ofen · Petersilie · Heber näher · Gabel näher
 "SchlemmerHaehnchen": {"D": [s(0.05, 1.8, zeit=2.2), s(10.55, 12.3, 9), s(2.55, 4.8, 13), s(5.3, 7.05, 17), s(9.3, 10.3, 18), s(12.8, 14.55, 20),
                              s(10.55, 12.3, zeit=11.7, crop=NAH), s(0.05, 1.8, ENDE, crop=NAH)]},
 # PideSchiffchen (Stimme c): Pide wird angehoben, Käse zieht Fäden · leere Schiffchen, Hack hinein · Käse · Ofen · Petersilie · Pide weit · Pide näher
 "PideSchiffchen": {"D": [s(0.05, 2.3, zeit=2.6), s(2.55, 4.8, 14), s(5.3, 6.8, 16), s(11.55, 12.3, 17), s(12.8, 14.55, 19),
                          s(0.05, 2.3, zeit=9.9), s(0.3, 2.3, ENDE, crop=NAH)]},
 # SchokoKirschKuchen (Stimme a): Kirschen fallen auf den Teig · Heber · Kakao zum Mehl · Teig in die Form · Kirschen näher · Ofen · Heber näher · Gabel weit · Gabel näher
 "SchokoKirschKuchen": {"D": [s(0.05, 2.3, 6), s(10.3, 11.3, 8), s(2.8, 4.3, 12), s(5.3, 6.8, 17), s(0.55, 2.05, 19, crop=NAH), s(9.05, 10.05, 20),
                              s(10.3, 11.3, zeit=9.6, crop=NAH), s(12.55, 14.05, zeit=11.2), s(12.55, 14.05, ENDE, crop=NAH)]},
 # KnoblauchKaeseBrot (Stimme b): Nachdreh N1 (+15,0): Quark gleitet auf Mehl 15,8–18,3 · Knoblauchbutter fließt auf den rohen Teig 20,3–24,8. Pinsel im Rohvideo nur 4,3–5,05 (davor springt er), Ofen erst ab 8,55 (7,8–8,05 Störbild).
 #   Die Butter-Szene aus N1 bleibt weg (Blech sieht dort anders aus als im Rohvideo).
 #   Gabel zieht einen Streifen · Quark zu Mehl · Pinsel · Käse · Ofen · Petersilie · Dip · Streifen weit · Dip näher
 "KnoblauchKaeseBrot": {"D": [s(0.05, 1.8, 3), s(15.8, 18.3, 8), s(4.3, 5.05, zeit=5.78), s(5.3, 6.8, 13), s(9.05, 9.8, 14), s(10.3, 12.05, 16), s(12.8, 14.3, 19),
                              s(0.05, 1.8, zeit=13.0), s(12.8, 14.3, ENDE, crop=NAH)]},
 # ApfelkuchenBlech (Stimme c): Nachdreh N1 (+15,0): Gabel nimmt einen Bissen 15,05–17,3 (danach wechselt das Bild) · Heber hebt ein Stück 20,8–22,55, hält es ruhig 22,55–24,8.
 #   Im Rohvideo: Stück nur 0,05–1,3 (danach gleitet es von allein) · Teig nur bis 6,8 · Äpfel nur 9,05–9,8.
 #   Der fertige Kuchen kommt nur aus N1 (das Stück im Rohvideo sieht etwas anders aus).
 #   Heber hebt ein Stück · Gabel · Milch zu Mehl und Eiern · Teig in die Form · Äpfel · Zimt · Ofen · Heber näher · Stück ruhig auf dem Heber
 "ApfelkuchenBlech": {"D": [s(20.8, 22.55, 3), s(15.05, 17.3, 7), s(2.55, 4.8, 12), s(5.55, 6.8, 15), s(9.05, 9.8, 17), s(10.3, 11.8, 19), s(13.55, 14.8, 20),
                            s(20.8, 22.55, zeit=10.3, crop=NAH), s(22.55, 24.8, ENDE)]},
}
ERST = {"MaulwurfKuchen": {"D": "Krümel fallen auf die Creme"}, "Buchteln": {"D": "Vanillesoße fließt über die Buchteln"}, "RigatoniTorte": {"D": "Heber hebt ein Tortenstück, Käse zieht Fäden"},
        "KnoblauchKaeseBrot": {"D": "Gabel zieht einen Streifen, Käse zieht Fäden"}, "Nusskuchen": {"D": "Klinge schneidet eine Scheibe ab"}, "BiftekiBlech": {"D": "Gabel öffnet ein Bifteki, Feta läuft heraus"},
        "SchlemmerHaehnchen": {"D": "Gabel öffnet ein Filet"}, "PideSchiffchen": {"D": "Pide wird angehoben, Käse zieht Fäden"}, "ApfelkuchenBlech": {"D": "Heber hebt ein Stück heraus"},
        "SchokoKirschKuchen": {"D": "Kirschen fallen auf den Teig"}}
ROH2 = {"KnoblauchKaeseBrot": "trjan/roh/KnoblauchKaeseBrot_N1.mp4", "ApfelkuchenBlech": "trjan/roh/ApfelkuchenBlech_N1.mp4"}
def jobs(namen=None):
    T = json.load(open(HIER + "/trj08_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j08",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj08_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
