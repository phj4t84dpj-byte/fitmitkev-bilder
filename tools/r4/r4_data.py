# -*- coding: utf-8 -*-
# R4 – Rezepte für das 4. Reel am Tag (Kev Sa 12.12.2026, 15:58: „lass uns ab Sonntag auf 4 Reels am Tag erhöhen bei Facebook und Instagram“).
# Hier stehen nur Rezepte, die es als Bildbeitrag schon gab und deren Daten in keinem *_data.py-Modul liegen (frühestens nach 14 Tagen wieder).
# Philadelphia-Torte: Bildbeitrag Sa 28.11.2026 18:15 (tools/g106/extra2811.py), Reel So 13.12.2026 10:30.
import sys, glob
for _d in sorted(glob.glob('/home/claude/fitmitkev-bilder/tools/g*')):
    if _d not in sys.path: sys.path.append(_d)
from g111_data import NUT, PIECE, nut, Z
from g111_data import macros4
PIECE.setdefault('goetterspeise_beutel', (12, (40, 9, 0.5, 0)))   # 1 Beutel Götterspeise-Pulver zum Kochen (für 500 ml), ohne Zucker: fast nur Gelatine
R=[
 dict(key='PhiladelphiaTorte', suess=True, portion='pro Stück', anzahl=12, vs=350,
  zutaten=[Z('150 g', 'Butterkekse', 'butterkekse', 'butterkeks', st=27), Z('50 g', 'Butter', 'butter', 'butter', 50), Z('400 g', 'Frischkäse light', 'frischkaese_light', 'frischkaese', 400),
           Z('500 g', 'Skyr', 'skyr', 'skyr', 500), Z('1 Beutel', 'Götterspeise Zitrone', 'goetterspeise', 'goetterspeise_beutel', st=1),
           Z('80 g', 'Erythrit', 'erythrit', 'erythrit', 80), Z('2 Stück', 'Zitronen', 'zitrone', 'zitrone', 100)],
  ex=['250 ml Wasser'], exnut=[],
  intro='Die Philadelphia-Torte, die früher auf keiner Feier gefehlt hat: knuspriger Keksboden, darauf eine zitronige Frischkäse-Creme, die im Kühlschrank von allein fest wird. Kein Ofen, 20 Minuten Arbeit, den Rest macht der Kühlschrank. Bei mir mit Skyr statt Sahne: {k} kcal und {p} g Eiweiß pro Stück statt 350 für das Original!',
  schritte=['Die Butterkekse fein zerbröseln, mit der geschmolzenen Butter mischen und als Boden in eine Springform (26 cm) mit Backpapier drücken. Kalt stellen.',
            'Das Götterspeise-Pulver (1 Beutel, reicht sonst für 500 ml) mit 250 ml Wasser und 40 g Erythrit verrühren, 5 Minuten quellen lassen und unter Rühren erhitzen (nicht kochen), bis sich alles gelöst hat. 15 Minuten abkühlen lassen.',
            'Frischkäse, Skyr, das restliche Erythrit und den Saft von 1½ Zitronen glatt rühren. Die lauwarme Götterspeise zügig unterrühren und die Creme auf den Keksboden gießen.',
            'Mindestens 4 Stunden, am besten über Nacht, kalt stellen. Die restliche halbe Zitrone in dünne Scheiben schneiden, die Torte damit garnieren und in 12 Stücke schneiden.'],
  frage='Philadelphia-Torte: mit Zitrone oder mit Mandarinen, wie kennst du sie?', tags='#philadelphiatorte #ohnebacken #kühlschranktorte #fitmitkev'),
]
