# -*- coding: utf-8 -*-
# T1 – Test „Fakt-Einstieg“ nach @ernahrungskueche (Kev Sa 12.12.2026, 12:11 und 12:24):
# herzhafte Kartoffel-Ei-Käse-Familie als Reel, Einstieg ist ein belegter Fakt statt Kalorienvergleich.
# Rezepte nach Kevs Datei (Projekt: claude/top10-ki-rezept-reels-higgsfield.md), Nährwerte über NUT gerechnet, Hauptgericht höchstens 500 kcal.
import sys, os, glob
for _d in sorted(glob.glob('/home/claude/fitmitkev-bilder/tools/g*')):
    if _d not in sys.path: sys.path.append(_d)
from g111_data import NUT, PIECE, nut, Z
from g111_data import macros4
NUT.setdefault('cheddar_light',(275,29,0.5,17))   # geriebener Cheddar light, je 100 g
R=[
 dict(key='KartoffelEiAuflauf', suess=False, portion='pro Portion', anzahl=3, vs=None,
  zutaten=[Z('350 g','Kartoffeln (gekocht, geschält)','kartoffeln','kartoffeln',350), Z('4 Stück','Eier','eier','ei',st=4),
           Z('100 g','Reibekäse light','reibekaese','reibekaese',100), Z('70 g','Feta light','feta','feta',70),
           Z('1 Stück','Paprika (halb rot, halb grün)','paprika','paprika',150), Z('50 g','Blattspinat (frisch)','spinat','spinat',50),
           Z('4 Stück','Cherrytomaten','tomate','tomate',50), Z('½ Stück','Rote Zwiebel','zwiebel','zwiebel',st=0.5)],
  ex=['1 EL Olivenöl','Salz, Pfeffer'], exnut=[(90,0,0,10)],
  intro='Kartoffel-Ei-Auflauf aus der Springform: unten ein Boden aus flach gedrückten Kartoffeln, darauf Paprika, Spinat, Tomaten, Ei und zwei Sorten Käse. Günstig, einfach und macht richtig satt: {k} kcal und {p} g Eiweiß pro Portion.',
  schritte=['Ofen auf 180 °C Ober-/Unterhitze vorheizen. Eine Springform (24 cm) mit Backpapier auslegen, die Kartoffeln hineinlegen und mit dem Boden eines Glases flach drücken. Mit dem Öl beträufeln, salzen, pfeffern und 15 Minuten vorbacken.',
            'Paprika würfeln, Zwiebel in feine Ringe schneiden, Tomaten halbieren. Zusammen mit dem Spinat auf dem Kartoffelboden verteilen.',
            'Eier verquirlen, mit Salz und Pfeffer würzen und darübergießen. Feta darüberbröseln, Reibekäse darauf verteilen und weitere 25–30 Minuten backen, bis der Käse goldbraun ist. In 6 Stücke schneiden, 2 Stücke sind eine Portion.'],
  frage='Team Kartoffel oder Team Nudeln?', tags='#kartoffelauflauf #fitmitkev'),
 dict(key='KartoffelEiOmelett', suess=False, portion='pro Portion', anzahl=1, vs=None,
  zutaten=[Z('1 Stück','Kartoffel (mittelgroß, ca. 150 g)','kartoffeln','kartoffeln',150), Z('2 Stück','Eier','eier','ei',st=2),
           Z('50 g','Cheddar light (gerieben)','reibekaese','cheddar_light',50), Z('5 Stück','Cherrytomaten','tomate','tomate',60)],
  ex=['1 TL Öl','Salz, Chiliflocken','etwas Petersilie'], exnut=[(45,0,0,5)],
  intro='Kartoffel-Ei-Omelett aus der Pfanne: goldbraune Kartoffelscheiben, Ei, geschmolzener Cheddar und Tomaten, einmal zusammengeklappt. In 15 Minuten fertig und kostet rund 2 Euro: {k} kcal und {p} g Eiweiß pro Portion.',
  schritte=['Kartoffel schälen und in sehr dünne Scheiben schneiden oder hobeln. Im Öl in einer beschichteten Pfanne bei mittlerer Hitze von beiden Seiten goldbraun braten und salzen.',
            'Eier mit Salz und Chiliflocken verquirlen und über die Kartoffeln gießen. Bei kleiner Hitze 2–3 Minuten stocken lassen.',
            'Cheddar auf eine Hälfte streuen, halbierte Tomaten und gehackte Petersilie darauf verteilen, zusammenklappen und noch 1 Minute ziehen lassen, bis der Käse geschmolzen ist.'],
  frage='Team Omelett oder Team Rührei?', tags='#omelett #fitmitkev'),
]
