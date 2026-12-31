# Von Hand gewählte Ergänzungen zu den Schnittplänen 2–23 auf Kevs Stimme (Do 31.12.2026): längere Ausschnitte nach den 60er-Bögen, damit nichts gedehnt werden muss.
#   Index = Szene im Plan aus plan_airfryer_2_20.job(n).
HAND = {
    5: {0: dict(q=[0.85, 2.15])},                                      # Korb auf nur bis 2,15: danach liegt der Aufkleber genau hinter „5 von 100“
    13: {6: dict(q=[18.10, 19.15]), 7: dict(q=[24.10, 25.30]), 8: dict(q=[27.35, 29.8])},   # Hähnchen nur bis 4,15 (bei 4,2 springt das Rohvideo: zweites Filet schwebt), Soße 9,1–10,3
    17: {6: dict(q=[18.30, 19.80])},                                     # Schinken erst ab 3,3 (bei 3,15 verschwinden die Hände in einem Bild)                                   # Schublade zu: bis 14,8 (zu, Hand am Griff, ruhig)
    19: {0: dict(d=2.1), 2: dict(q=[6.05, 8.85]), 3: dict(q=[9.05, 11.85])},   # Korb länger, Gabel und Teller in voller Länge
    20: {4: dict(q=[10.1, 13.6], crop=[0.15, 0.0, 0.85, 0.70]),       # Korb ruhig schon ab 10,1 – unterer Rand (Schrift am Schubladenrand) weggeschnitten
         9: dict(q=[26.35, 29.6])},                                   # Schublade zu: bis 14,6
}
RUHIG_EXTRA = {}
