# -*- coding: utf-8 -*-
# R8 – drei „Wusstest du“-Reels (Nr. 3–5) nach der Felixgesund-Analyse vom 20.12.2026 (Kev 18:28: „Mach das so wie du denkst“).
#   HaehnchenMilch   Hähnchen in Milch geschmort, in leicht (Di 29.12. 14:00)
#   KartoffelsuppeBK Kartoffelsuppe mit halb Blumenkohl (Sa 2.1. 14:00)
#   ApfelHaferTaler  Apfel-Hafer-Taler aus 4 Zutaten (Mo 4.1. 14:00, Start der 30-Tage-Challenge)
# Regeln: Hauptgericht ≤ 500 kcal, Vergleichswert über den eigenen Kalorien, kein „ohne Zucker“, kein „abnehmen“. Erst nach Kevs Go einplanen.
import sys, os, glob
for _d in sorted(glob.glob('/home/claude/fitmitkev-bilder/tools/g*')):
    if _d not in sys.path: sys.path.append(_d)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
NUT.setdefault('blumenkohl',(25,2,2.3,0.3))       # Blumenkohl roh (BLS/fddb-Mittel)
NUT.setdefault('salbei',(0,0,0,0))
R=[
 dict(key='HaehnchenMilch', suess=False, hook='Wusstest du das?', titel=['HÄHNCHEN IN','MILCH GESCHMORT'], portion='pro Portion', anzahl=4, vs=850,
  name='Hähnchen in Milch geschmort', menge='4 Portionen, Bräter oder ofenfester Topf', emo='🍗',
  zutaten=[Z('800 g','Hähnchenoberkeulen (ohne Haut und Knochen)','haehnchen','haehnchenkeule',800), Z('500 ml','Milch (1,5 %)','milch','milch',500),
           Z('800 g','Kartoffeln','kartoffeln','kartoffeln',800), Z('10 Zehen','Knoblauch','knoblauch','knoblauch',0),
           Z('1 Stück','Bio-Zitrone (Abrieb)','zitrone','zitrone',0), Z('8 Blätter','Salbei','salbei','salbei',0)],
  ex=['1 TL Öl','Salz, Pfeffer'], exnut=[(45,0,0,5)],
  intro='Der Trick aus Italien: Hähnchen in Milch schmoren. Die Milch flockt beim Garen aus und wird zusammen mit Knoblauch, Zitrone und Salbei zu einer goldenen, nussigen Soße, das Fleisch wird butterzart. Ohne Butter, ohne Sahne, ohne Haut: {k} kcal und {p} g Eiweiß pro Portion mit Kartoffeln statt 850 für die Variante mit Haut, Butter und Vollmilch!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Die Hähnchenkeulen salzen und pfeffern und in einem Bräter im Öl von beiden Seiten goldbraun anbraten.',
            'Die Knoblauchzehen ungeschält andrücken und mit dem Salbei und dem Zitronenabrieb dazugeben. Die Milch angießen, bis das Fleisch zur Hälfte bedeckt ist.',
            'Den Deckel schräg auflegen und 60 Minuten im Ofen schmoren, nach 30 Minuten einmal wenden. Die Milch wird dabei goldbraun und flockig – genau so soll es sein.',
            'In der Zwischenzeit die Kartoffeln in Salzwasser 20 Minuten kochen. Hähnchen mit der Soße und den Kartoffeln servieren.'],
  frage='Hättest du gedacht, dass aus Milch so eine Soße wird? 😄', tags='#hähnchen #schmorgericht #familienessen #sonntagsessen #fitmitkev'),
 dict(key='KartoffelsuppeBK', suess=False, hook='Wusstest du das?', titel=['KARTOFFELSUPPE','MIT BLUMENKOHL'], portion='pro Teller', anzahl=4, vs=450,
  name='Kartoffelsuppe mit Blumenkohl', menge='4 Teller', emo='🥔',
  zutaten=[Z('400 g','Kartoffeln','kartoffeln','kartoffeln',400), Z('500 g','Blumenkohl','blumenkohl','blumenkohl',500), Z('2 Stück','Möhren','karotten','karotten',200),
           Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('1 l','Gemüsebrühe','bruehe','bruehe',0), Z('100 g','Frischkäse light','frischkaese','frischkaese',100),
           Z('4 Stück','Geflügel-Wiener (200 g)','wiener','gefl_wiener',200)],
  ex=['1 TL Öl','Salz, Pfeffer, Majoran, Muskat'], exnut=[(45,0,0,5)],
  intro='Der Trick: Die Hälfte der Kartoffeln durch Blumenkohl ersetzen. Püriert schmeckt man ihn nicht heraus, die Suppe wird genauso cremig wie bei Oma – mit Frischkäse statt Sahne und Geflügelwürstchen statt Speck: {k} kcal und {p} g Eiweiß pro Teller statt 450 für Kartoffelsuppe mit Speck und Sahne!',
  schritte=['Kartoffeln und Möhren schälen und würfeln, die Zwiebel fein hacken, den Blumenkohl in Röschen teilen.',
            'Die Zwiebel im Öl glasig dünsten. Kartoffeln, Möhren und Blumenkohl dazugeben, mit der Brühe aufgießen und 20 Minuten köcheln, bis alles weich ist.',
            'Den Frischkäse dazugeben und alles mit dem Stabmixer cremig pürieren. Mit Salz, Pfeffer, Majoran und Muskat abschmecken.',
            'Die Würstchen in Scheiben schneiden, in der Suppe 5 Minuten heiß werden lassen und servieren.'],
  frage='Hättest du gemerkt, dass da Blumenkohl drin ist? 😄', tags='#kartoffelsuppe #blumenkohl #suppe #omasrezepte #fitmitkev'),
 dict(key='ApfelHaferTaler', suess=True, hook='Wusstest du das?', titel=['APFEL-HAFER-TALER','AUS 4 ZUTATEN'], portion='pro Taler', anzahl=12, vs=150,
  name='Apfel-Hafer-Taler aus 4 Zutaten', menge='12 Taler', emo='🍎',
  zutaten=[Z('2 Stück','Äpfel','apfel','apfel',st=2), Z('2 Stück','Eier','eier','ei',st=2), Z('120 g','Zarte Haferflocken','haferflocken','haferflocken',120),
           Z('1 TL','Zimt','zimt','zimt',0)],
  ex=[], exnut=[],
  intro='Für diese Kekse brauchst du nur Äpfel, Eier, Haferflocken und Zimt. Kein Mehl, keine Butter, die Süße kommt allein aus dem Apfel. Außen goldbraun, innen saftig wie ein kleiner Apfelkuchen: {k} kcal pro Taler statt 150 für einen Haferkeks vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Blech mit Backpapier auslegen.',
            'Die Äpfel entkernen und mit Schale in kleine Würfel schneiden. Mit den Eiern, den Haferflocken und dem Zimt in einer Schüssel gut verrühren und 5 Minuten quellen lassen.',
            'Mit einem Esslöffel 12 Häufchen auf das Blech setzen und etwas flach drücken.',
            '20 Minuten goldbraun backen und auf dem Blech abkühlen lassen.'],
  frage='Apfel und Zimt: zum Frühstück oder als Snack am Nachmittag?', tags='#apfeltaler #haferkekse #apfelzimt #backen #fitmitkev'),
]
ALLE={r['key']:r for r in R}
if __name__=='__main__':
    for r in R:
        m=macros4(r); print(r['key'],m,'vs',r['vs'],len(r['zutaten']),'Zutaten')
        assert len(r['zutaten'])<=8 and m[0]<r['vs'] and (r['suess'] or m[0]<=500)
