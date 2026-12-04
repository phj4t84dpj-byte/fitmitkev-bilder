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
# 2) Süßer Lotus-Langos (Kev 4.12.2026, 10:26: „Wegen Langos - lass dir verschiedene Varianten einfallen z.b Süßer Lotus Langos mit Lotus Creme“).
#    Anlass: Langos ohne Fritteuse war am Do 3.12. der stärkste Beitrag; das Original darf wegen der 14-Tage-Regel erst ab 17.12. wieder, Varianten zählen als neu.
#    Teig wie beim Langos vom 3.12. (tools/g91/g91_data.py), auf 250 g Mehl gerechnet. Vergleich: frittierter Langos mit Karamellkeks-Creme vom Stand, rund 750 kcal.
#    Kein Erythrit im Rezept, deshalb keine Zucker-Zeile. Im Bild keine Schrift auf den Keksen (kein Logo).
NUT.setdefault('karamellkekscreme',(584,2.9,57,38)); PIECE.setdefault('karamellkeks',(7.8,(38,0.4,5.7,1.5)))
NEU['LotusLangos']=dict(key='LotusLangos', suess=True, hook='Ohne Fritteuse:', titel=['SÜSSER','LOTUS-LANGOS'], portion='pro Stück', anzahl=4, vs=750,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('325 g','Skyr (Teig und Creme)','skyr','skyr',325), Z('1 Päckchen','Backpulver','backpulver','backpulver',0),
           Z('50 g','Karamellkeks-Creme (Lotus)','spekulatiuscreme','karamellkekscreme',50), Z('4 Stück','Karamellkekse','karamellkekse','karamellkeks',st=4),
           Z('1 EL','Öl','oel','oel',10)],
  ex=['80 ml lauwarmes Wasser','Prise Salz'], exnut=[],
  intro='Langos gibt es auf dem Weihnachtsmarkt längst auch in süß: mit Karamellkeks-Creme und Keksbröseln. Hier ohne Fritteuse: Der Teig aus Skyr wird in der Pfanne mit ganz wenig Öl knusprig, obendrauf kommt eine Creme aus Skyr und Lotus-Creme. {k} kcal und {p} g Eiweiß pro Langos statt rund 750 für den frittierten vom Stand!',
  schritte=['Mehl, 125 g Skyr, Backpulver, eine Prise Salz und 80 ml lauwarmes Wasser zu einem glatten Teig kneten, in 4 Stücke teilen und jedes dünn zu einem Fladen ausrollen.',
            'Eine beschichtete Pfanne mit wenig Öl stark erhitzen und die Fladen je 2–3 Minuten pro Seite backen, bis sie Blasen werfen und goldbraun sind.',
            '200 g Skyr mit 30 g Karamellkeks-Creme glatt rühren und auf die warmen Fladen streichen.',
            'Die restlichen 20 g Karamellkeks-Creme kurz erwärmen und darüberträufeln. Je einen Karamellkeks darüber bröseln und sofort servieren.'],
  frage='Langos: lieber süß oder herzhaft mit Knoblauch und Käse?', tags='#langos #lotus #karamellkeks #weihnachtsmarkt #fitmitkev',
  prompt="A white plate with one round golden brown crispy Hungarian langos flatbread with puffy bubbly edges, spread with a thick layer of pale caramel-colored cream, drizzled with thin lines of melted caramel-brown speculoos cookie butter and sprinkled with crumbled caramelized biscuits, two whole plain rectangular caramelized biscuits with a smooth surface without any lettering or logo lying next to the langos on the plate, seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, one piece of the langos torn off in front showing a soft fluffy inside, plain and simple, nothing else on the table."+P_END)
for _k,_r in NEU.items(): _r['kurz']=['–','–','–']
import suesse; suesse.wahl(NEU)   # „Erythrit oder … g Zucker“ auf Kachel und im Kommentar (Kev 4.12., 00:10 „Ok“), Modul liegt in tools/g112/
R=list(NEU.values())
ALLE=dict(NEU)
PLURAL=set()
NAME={'GluehweinKaese':GW_NAME,'LotusLangos':'Süßer Lotus-Langos ohne Fritteuse'}
MENGE={'GluehweinKaese':GW_MENGE,'LotusLangos':'4 Stück'}
EMO={'GluehweinKaese':GW_EMO,'LotusLangos':'🤤'}
ORDER={'GluehweinKaese':GW_ORDER,'LotusLangos':[0,1,2,3,5,4]}   # „Öl“ in der Pfeil-Reihe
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
