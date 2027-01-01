# -*- coding: utf-8 -*-
# Schnittplan Januar-Test-Reels, Paket J09 (für Di 12.1.2027) für tools/testreels/fassungen.py: 10 Probe-Reels, jedes Gericht nur EINMAL.
#   10× D (Hitze oder Handlung zuerst), alle mit Stimme, Untertiteln und zwei kurzen Zeilen oben.
# „bis“ = Nummer des Sprecher-Worts (ab 0 gezählt), bei dem die nächste Szene beginnt; „zeit“ = Sekunde im fertigen Reel, an der der Teil endet. Stimm-Links stehen in einer privaten Datei (nicht im Repo).
#   python3 plan_j09.py > plan_j09.json   (ohne Stimmen; die Links kommen beim HF-Job über env STIMMEN)
# Rohvideos: HF trjan/roh/<Name>.mp4, Nachdrehs <Name>_N1.mp4 (im Plan +15,0 s), alle auf dem 60er-Bogen gesichtet.
# Was ich weglasse („Keine KI-Fehler“):
#   TacoAuflauf, Calzone, Moussaka, ZwiebelSahneHaehnchen, SpiegeleiKuchen, HeidelbeerMuffins: fertiges Gericht nur aus N1 (im Rohvideo verschwindet der Heber oder die Gabel dreht sich)
#   Calzone                N1 Heber nur bis 1,55 (danach taucht hinten eine zweite Hälfte auf)
#   Moussaka               Käse nur ab 11,3 (davor springt die Menge) · Gabel N1 nur bis 7,3
#   Eierlikoerkuchen       Guss und Gabel nur aus N1 (im Rohvideo wirkt der Guss grünlich)
#   SpaghettieisSchnitten  Erdbeersoße nur 1,3–2,3 (davor springt der Strahl) · Gabel nur 12,55–14,05
#   Streuseltaler          Gabel nur 12,55–13,8 (danach ein anderes Werkzeug)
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
ENDE = "ende"
NAH = [0.10, 0.16, 0.90, 0.96]      # zweite Verwendung einer Szene, näher heran
P = {
 # Löffel hebt eine Portion, Käse zieht Fäden · Gabel auf dem Teller · Hacksoße · Käse · Chips · Ofen · Frühlingszwiebeln · Löffel weit · Gabel näher
 "TacoAuflauf": {"D": [s(15.05, 17.3, zeit=2.4), s(21.05, 22.3, 5), s(2.8, 4.8, 11), s(5.55, 6.55, 13), s(7.8, 9.3, 15), s(10.55, 11.3, 16), s(12.8, 14.3, 18),
                       s(16.3, 18.3, zeit=12.15), s(21.3, 23.3, ENDE, crop=NAH)]},
 # Heber hebt eine Hälfte, Käse zieht Fäden · Gabel · Teig und Tomatensoße · Schinken · Käse · Pinsel · Ofen · Heber näher · Gabel weit
 "Calzone": {"D": [s(15.05, 16.55, zeit=1.9), s(20.05, 21.3, zeit=3.3), s(2.55, 4.55, 10), s(5.05, 5.8, 12), s(8.05, 9.3, 16), s(10.05, 11.05, 19), s(13.55, 14.3, 20),
                   s(15.3, 16.55, zeit=10.95, crop=NAH), s(22.55, 24.55, ENDE)]},
 # Löffel hebt eine Portion, Käse zieht Fäden · dasselbe näher · Nudeln · Schinken · Eiermilch · Käse · Ofen · Löffel weit · Löffel näher
 "MakkaroniAuflauf": {"D": [s(0.05, 2.3, 4), s(1.05, 2.3, 7, crop=NAH), s(3.3, 4.55, 11), s(5.3, 6.3, 13), s(7.8, 9.3, 16), s(10.3, 11.3, 18), s(13.55, 14.55, 19),
                            s(0.05, 2.3, zeit=11.9), s(0.55, 2.05, ENDE, crop=NAH)]},
 # Heber hebt ein Stück mit allen Schichten · Gabel · Pinsel auf Auberginen · Hacksoße · helle Soße · Käse · Ofen · Stück auf dem Heber · Gabel näher
 "Moussaka": {"D": [s(15.05, 17.05, zeit=2.0), s(20.3, 21.3, 6), s(2.55, 4.3, 10), s(5.3, 6.8, 12), s(7.8, 9.55, 16), s(11.3, 12.3, 18), s(13.55, 14.55, 19),
                    s(16.05, 18.05, zeit=11.7), s(20.8, 22.3, ENDE, crop=NAH)]},
 # Löffel hebt ein Filet aus der Soße · Gabel auf dem Teller mit Reis · Zwiebelringe · Soße · Käse · Ofen · Petersilie · Löffel weit · Gabel näher
 "ZwiebelSahneHaehnchen": {"D": [s(15.05, 17.3, zeit=2.5), s(21.05, 22.3, 6), s(3.05, 4.8, 10), s(5.3, 7.05, 13), s(7.8, 8.8, 15), s(10.55, 11.3, 16), s(12.8, 14.3, 18),
                                 s(16.05, 18.05, zeit=12.35), s(21.3, 23.3, ENDE, crop=NAH)]},
 # Heber hebt ein Stück · Gabel · Teig · Ofen · Quarkcreme · Aprikosen · Guss · Heber näher · Gabel weit
 "SpiegeleiKuchen": {"D": [s(15.05, 17.05, 4), s(20.05, 21.55, 7), s(2.8, 4.05, 11), s(6.55, 7.3, 12), s(7.8, 9.3, 15), s(31.8, 33.3, 17), s(37.25, 38.5, 19),
                           s(15.3, 17.05, zeit=11.35, crop=NAH), s(20.8, 22.3, ENDE)]},
 # Guss läuft über den Gugelhupf · Gabel · Eierlikör · Mehl · Teig in die Form · Ofen · Guss näher · Gabel weit · Guss weit
 "Eierlikoerkuchen": {"D": [s(15.05, 17.3, 3), s(20.3, 21.55, 6), s(2.8, 4.3, 10), s(5.55, 6.55, 12), s(7.8, 8.8, 16), s(10.8, 11.55, 17), s(18.0, 19.25, 19, crop=NAH),
                            s(22.8, 24.05, zeit=10.5), s(17.3, 19.3, ENDE)]},
 # Erdbeersoße fließt auf die Creme · weiße Schokolade · Gabel · Teig · Ofen · Creme · Erdbeersoße näher · weiße Schokolade · Gabel weit · Gabel näher
 "SpaghettieisSchnitten": {"D": [s(1.3, 2.3, zeit=1.3), s(10.3, 11.3, 3), s(12.55, 14.05, 6), s(2.8, 4.05, 10), s(6.55, 7.3, 11), s(7.8, 9.3, 13), s(1.3, 2.3, 15, crop=NAH),
                                 s(10.55, 12.05, 18), s(12.55, 14.05, zeit=12.0), s(12.8, 14.05, ENDE, crop=NAH)]},
 # Guss läuft über die Streuseltaler · Gabel · Milch zu Quark und Mehl · Pinsel · Streusel · Ofen · Guss näher · Gabel weit · Guss weit
 "Streuseltaler": {"D": [s(0.05, 2.3, 4), s(12.55, 13.55, 7), s(2.8, 4.55, 12), s(5.3, 6.3, 14), s(8.05, 9.3, 16), s(10.3, 11.05, 17), s(0.3, 1.55, 19, crop=NAH),
                         s(12.55, 13.8, zeit=11.15), s(0.3, 2.3, ENDE)]},
 # Löffel hebt einen Muffin aus dem Blech · Gabel nimmt einen Bissen · Joghurt zu Mehl und Eiern · Beeren in den Teig · Teig ins Förmchen · Ofen · Gabel · Löffel näher
 "HeidelbeerMuffins": {"D": [s(21.05, 22.8, zeit=1.95), s(15.05, 16.3, 5), s(3.3, 4.8, 10), s(5.55, 6.55, 14), s(7.8, 8.8, 18), s(13.05, 14.05, 19),
                             s(15.3, 17.05, zeit=10.1), s(21.05, 22.8, ENDE, crop=NAH)]},
}
ERST = {"TacoAuflauf": {"D": "Löffel hebt eine Portion, Käse zieht Fäden"}, "Calzone": {"D": "Heber hebt eine Hälfte, Käse zieht Fäden"}, "MakkaroniAuflauf": {"D": "Löffel hebt eine Portion, Käse zieht Fäden"},
        "Moussaka": {"D": "Heber hebt ein Stück mit allen Schichten"}, "ZwiebelSahneHaehnchen": {"D": "Löffel hebt ein Filet aus der Soße"}, "SpiegeleiKuchen": {"D": "Heber hebt ein Stück"},
        "Eierlikoerkuchen": {"D": "Guss läuft über den Gugelhupf"}, "SpaghettieisSchnitten": {"D": "Erdbeersoße fließt auf die Creme"}, "Streuseltaler": {"D": "Guss läuft über die Taler"},
        "HeidelbeerMuffins": {"D": "Löffel hebt einen Muffin aus dem Blech"}}
ROH2 = {n: f"trjan/roh/{n}_N1.mp4" for n in ("TacoAuflauf", "Calzone", "Moussaka", "ZwiebelSahneHaehnchen", "SpiegeleiKuchen", "HeidelbeerMuffins", "Eierlikoerkuchen")}
ROH3 = {"SpiegeleiKuchen": "trjan/roh/SpiegeleiKuchen_N3.mp4"}      # Zeiten im dritten Video + 30,0 (Aprikosen mit dem Löffel, glatter Guss)
def jobs(namen=None):
    T = json.load(open(HIER + "/trj09_texte.json", encoding="utf-8"))
    return [{"name": n, "titel": f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}", "roh": ([HF + f"trjan/roh/{n}.mp4", HF + ROH2[n]] + ([HF + ROH3[n]] if n in ROH3 else []) if n in ROH2 else HF + f"trjan/roh/{n}.mp4"), "voice": None, "text": T[n]["sprecher"], "ziel": "trjan/j09",
             "fassungen": {x: {"teile": t, "hook": "|".join(T[n]["oben"]), "art": f"{ERST[n][x]} zuerst · zwei Zeilen oben + Stimme"} for x, t in f.items()}} for n, f in P.items() if not namen or n in namen]
def pruefe():
    for n, f in P.items():
        for x, t in f.items():
            for i in range(1, len(t)):
                a, b = t[i - 1], t[i]
                if a.get("crop") == b.get("crop") and a["q"][0] < b["q"][1] and b["q"][0] < a["q"][1]: raise SystemExit(f"Überlappung ohne Ausschnitt-Wechsel: {n} {x} Teil {i - 1}/{i}")
if __name__ == "__main__":
    T = json.load(open(HIER + "/trj09_texte.json", encoding="utf-8"))
    for n, f in P.items(): assert list(f) == [T[n]["anfang"]], (n, list(f), T[n]["anfang"])
    pruefe()
    print(json.dumps(jobs(sys.argv[1].split(",") if len(sys.argv) > 1 else None), ensure_ascii=False))
