# -*- coding: utf-8 -*-
# T3 – Test „Fakt-Einstieg“ Reel 4 (Do 17.12.2026, 14:00): Wissen „Knoblauch erst zerdrücken, dann 10 Minuten warten“.
# Fakt geprüft 15.12.: Beim Zerdrücken bildet das Enzym Alliinase aus Alliin das Allicin. Hitze zerstört das Enzym; lässt man zerdrückten Knoblauch
# vor dem Erhitzen 10 Minuten stehen, bleibt die Wirkung zu einem großen Teil erhalten (Song K, Milner JA: „The influence of heating on the anticancer
# properties of garlic“, Journal of Nutrition 2001, PubMed 11238815). Keine Heilversprechen formulieren.
import sys, os, glob
for _d in sorted(glob.glob('/home/claude/fitmitkev-bilder/tools/g*')):
    if _d not in sys.path: sys.path.append(_d)
from g111_data import NUT, PIECE, nut, Z
from g111_data import macros4
R=[
 dict(key='KnoblauchPfanne', suess=False, portion='pro Portion', anzahl=4, vs=None,
  zutaten=[Z('600 g','Hähnchenbrust','haehnchen','haehnchen',600), Z('500 g','Champignons','champignons','champignons',500),
           Z('6 Zehen','Knoblauch','knoblauch','knoblauch',18), Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200),
           Z('150 ml','Milch (1,5 %)','milch','milch',150), Z('200 g','Reis (roh)','reis','reis',200), Z('1 EL','Öl','oel','oel',10)],
  ex=['½ Bund Petersilie','Salz, Pfeffer'], exnut=[(10,1,1,0)],
  intro='Knoblauch-Champignon-Pfanne mit Hähnchen und Reis: cremige Soße mit richtig viel Knoblauch, ganz ohne Sahne. Der Trick: Den Knoblauch zuerst zerdrücken und 10 Minuten liegen lassen, erst dann in die Pfanne. {k} kcal und {p} g Eiweiß pro Portion.',
  schritte=['Den Knoblauch schälen, mit einer Gabel oder der Knoblauchpresse zerdrücken und 10 Minuten liegen lassen. In der Zeit den Reis nach Packungsangabe garen.',
            'Das Hähnchen in Würfel schneiden, salzen, pfeffern und im Öl in einer großen Pfanne rundherum goldbraun braten, herausnehmen.',
            'Die Champignons in Scheiben schneiden und in derselben Pfanne 5 Minuten braten. Den Knoblauch dazugeben und 1 Minute mitbraten.',
            'Milch und Frischkäse einrühren, 2 Minuten köcheln lassen, das Hähnchen zurück in die Soße geben, mit Salz und Pfeffer abschmecken, mit gehackter Petersilie bestreuen und mit dem Reis servieren.'],
  frage='Team viel Knoblauch oder Team wenig Knoblauch?', tags='#knoblauch #hähnchen #fitmitkev'),
]
if __name__=='__main__':
    for r in R: print(r['key'],macros4(r))
