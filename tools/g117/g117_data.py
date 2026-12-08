# -*- coding: utf-8 -*-
# G117 – Zusatz Mi 9.12.2026 auf Kevs Wunsch (Di 8.12., 23:24 „Bitte diese Ideen für morgen erstellen und planen“):
#   10:20 Protein-Pizzabrötchen (Idee „5-Minuten Protein-Pizza-Brötchen, unter 400 kcal“, Hook „Pizza ohne Reue?“, 300 kcal gespart gegenüber dem Bäcker)
import sys, os
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4, BLECH, BRETT, TELLER
SERIE='G117'
NUT.setdefault('mozzarella_light',(165,18,1,10)); NUT.setdefault('passierte',(24,1.4,3.5,0.2))
HOLZ=" seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, "
NEU=dict(
 PizzaBroetchen=dict(key='PizzaBroetchen', suess=False, hook='Pizza ohne Reue?', titel=['PROTEIN-','PIZZABRÖTCHEN'], portion='pro Portion', anzahl=4, vs=620,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('250 g','Skyr','skyr','skyr',250), Z('1 Päckchen','Backpulver','backpulver','backpulver',0),
           Z('100 g','Passierte Tomaten','passierte_tomaten','passierte',100), Z('100 g','Mozzarella light','mozzarella_light','mozzarella_light',100),
           Z('40 g','Salami','salami','salami',40), Z('1 TL','Pizza-Kräuter','pizza_kraeuter','oregano',0)],
  ex=['½ TL Salz'], exnut=[],
  intro='Pizza ohne Reue: fluffige Brötchen aus nur zwei Teig-Zutaten, Mehl und Skyr, aufgeschnitten und mit Tomatensoße, Salami und Mozzarella überbacken. Der Teig ist in 5 Minuten geknetet, den Rest macht der Ofen. 2 Pizzabrötchen: {k} kcal und {p} g Eiweiß statt 620 für zwei Pizzabrötchen vom Bäcker, also rund 300 kcal gespart!',
  schritte=['Mehl, Skyr, Backpulver und Salz zu einem glatten Teig kneten, in 8 Stücke teilen, zu Brötchen formen und auf ein Backblech mit Backpapier setzen.',
            'Bei 200 °C Ober-/Unterhitze 15 Minuten backen und kurz abkühlen lassen.',
            'Die Brötchen halbieren, die passierten Tomaten mit den Pizza-Kräutern verrühren und auf die Schnittflächen streichen. Mit Salami und Mozzarella belegen.',
            'Weitere 8–10 Minuten backen, bis der Käse geschmolzen und leicht goldbraun ist.'],
  frage='Pizzabrötchen: mit Salami, Schinken oder nur mit Käse?', tags='#pizzabrötchen #pizza #highprotein #fitmitkev',
  prompt="A light wooden board"+HOLZ+"with eight halved fluffy golden bread rolls topped with a thin layer of tomato sauce, slices of salami and bubbling golden melted mozzarella cheese with a few dried herbs, close-up of the two front halves clearly showing the fluffy white crumb at the cut edge and the cheese pulling slightly, a small bowl of tomato sauce beside the board, no fresh basil leaves, no whole pizza."+P_END),
)
NEU['PizzaBroetchen']['kurz']=['–','–','–']
ALLE=dict(NEU); R=list(ALLE.values())
NAME={'PizzaBroetchen':'Protein-Pizzabrötchen'}; MENGE={'PizzaBroetchen':'8 Brötchen = 4 Portionen'}; EMO={'PizzaBroetchen':'🍕'}
ORDER={}; PLURAL=set()
if __name__=='__main__':
    for r in R: print(r['key'],macros4(r))
