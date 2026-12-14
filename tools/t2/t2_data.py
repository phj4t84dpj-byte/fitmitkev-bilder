# -*- coding: utf-8 -*-
# T2 – Test „Fakt-Einstieg“ Reel 3 (Di 15.12.2026, 14:00): Wissen „Kiwi macht Fleisch zart“.
# Fakt geprüft 14.12.: Kiwi enthält das eiweißspaltende Enzym Actinidin, das Fleischeiweiß aufspaltet und deshalb als Zartmacher wirkt
# (Wikipedia „Actinidin“; Studie: „Kinetic study of the effect of kiwi fruit actinidin on various proteins of chicken meat“, Food Sci. Technol., SciELO).
# Zu lange mariniert wird das Fleisch mehlig → 30 Minuten reichen.
import sys, os, glob
for _d in sorted(glob.glob('/home/claude/fitmitkev-bilder/tools/g*')):
    if _d not in sys.path: sys.path.append(_d)
from g111_data import NUT, PIECE, nut, Z
from g111_data import macros4
NUT.setdefault('kiwi',(61,1.1,11,0.5))
R=[
 dict(key='KiwiHaehnchen', suess=False, portion='pro Portion', anzahl=4, vs=None,
  zutaten=[Z('600 g','Hähnchenbrust','haehnchen','haehnchen',600), Z('2 Stück','Kiwis (reif)','kiwi','kiwi',150),
           Z('3 EL','Sojasauce','sojasauce','sojasauce',45), Z('1 Stück','Rote Paprika','paprika','paprika',150),
           Z('240 g','Reis (roh)','reis','reis',240), Z('1 EL','Öl','oel','oel',10)],
  ex=['2 Zehen Knoblauch','3 Frühlingszwiebeln','1 TL Sesam'], exnut=[(15,1,2,0),(30,1,0,3)],
  intro='Zartes Kiwi-Hähnchen mit Paprika und Reis: Die Kiwi kommt nicht als Deko drauf, sondern als Marinade. Nach 30 Minuten wird selbst magere Hähnchenbrust butterzart. {k} kcal und {p} g Eiweiß pro Portion.',
  schritte=['Reis nach Packungsangabe garen.',
            'Die Kiwis schälen und mit einer Gabel fein zerdrücken, mit Sojasauce und gepresstem Knoblauch verrühren. Das Hähnchen in Streifen schneiden, in der Kiwi-Marinade wenden und 30 Minuten ziehen lassen (nicht länger, sonst wird es mehlig).',
            'Das Öl in einer großen Pfanne stark erhitzen, das Hähnchen mit der Marinade darin 5–6 Minuten braten, die Paprika in Streifen dazugeben und 3 Minuten mitbraten.',
            'Mit Frühlingszwiebel-Ringen und Sesam bestreuen und mit dem Reis servieren.'],
  frage='Team Kiwi-Marinade oder Team klassisch?', tags='#kiwi #hähnchen #fitmitkev'),
]
if __name__=='__main__':
    for r in R: print(r['key'],macros4(r))
