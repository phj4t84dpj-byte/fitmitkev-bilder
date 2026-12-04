# -*- coding: utf-8 -*-
# X1 – Einzel-Beiträge außer der Reihe (Wünsche von Kev), gleiche Werkzeuge wie US1 (prep, enger, foodcut, render, plan).
# 1) Glühwein-Skyr-Käsekuchen mit Spekulatius-Boden für So 6.12.2026 (Vorschlag 09:00).
#    Kev 4.12.2026, 00:57: „Bitte plan am Wochenende noch ein: Glühwein Skyr Käsekuchen mit Spekulatius Boden, wenn er gut läuft bitte direkt 1 Tag später auch als reel“
#    Kev 4.12.2026, 01:04: „Zusätzlich bitte“ → läuft ZUSÄTZLICH zum Glühkirsch-Skyr-Kuchen vom Sa 5.12., 17:00, deshalb mit NEUEM Foto (kein Bild läuft zweimal).
#    Rezept, Titel und Text liegen in tools/g112/vorrat_gluehwein.py (Kev hat sie am 4.12. um 01:00 gesehen).
import sys, os
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4, BRETT, TELLER
from vorrat_gluehwein import GLUEHWEIN_KAESE, GW_NAME, GW_MENGE, GW_EMO, GW_ORDER
NEU=dict(GluehweinKaese=GLUEHWEIN_KAESE)
for _k,_r in NEU.items(): _r['kurz']=['–','–','–']
import suesse; suesse.wahl(NEU)   # „Erythrit oder … g Zucker“ auf Kachel und im Kommentar (Kev 4.12., 00:10 „Ok“), Modul liegt in tools/g112/
R=list(NEU.values())
ALLE=dict(NEU)
PLURAL=set()
NAME={'GluehweinKaese':GW_NAME}
MENGE={'GluehweinKaese':GW_MENGE}
EMO={'GluehweinKaese':GW_EMO}
ORDER={'GluehweinKaese':GW_ORDER}
TILES='/home/claude/fitmitkev-bilder/tools/tiles_orig'

if __name__=='__main__':
    for r in R:
        k,p,c,f=macros4(r); assert r['vs']>k and len(r['zutaten'])<=8 and k<=500, (r['key'],k,r['vs'])
        txt=r['intro']+' '.join(r['schritte'])+r['frage']+r['tags']
        for w in ('abnehm','esn ','melly','gta','miracel','ohne zucker','#gesundbacken','höflich'): assert w not in txt.lower(), (r['key'],w)
        for z in r['zutaten']:
            if not os.path.exists(f"{TILES}/{z['tile']}.png"): print('   KACHEL FEHLT:',r['key'],z['tile'])
            assert len(z['name'])<=32, z['name']
        print(f"{r['key']:16s} {k:4d} kcal {p:3d}P {str(c):>4}K {str(f):>3}F {r['portion']} × {r['anzahl']} vs {r['vs']} | {r['hook']} {' '.join(r['titel'])}")
        for z in r['zutaten']: print('    ',z['menge'],z['name'])
    print('ok', len(R))
