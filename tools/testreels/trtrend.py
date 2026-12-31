# -*- coding: utf-8 -*-
# Drei Test-Reels aus dem Trend-Radar vom Do 31.12.2026 plus Gyros-Nudelsalat neu ohne Lichterkette (Kev 31.12., 11:40: „Ja passt alles“). Prüfungen und Textaufbau wie trbrot.py.
import json
T='/home/claude/fitmitkev-bilder/tools/testreels/'
q=open(T+'trbrot.py').read()
exec(q[:q.index("R={}")])
R={}
R['NudelnRoh']=dict(key='NudelnRoh',titel='Nudelauflauf mit Hähnchen und Brokkoli, Nudeln roh in die Form',portion='pro Portion',anzahl=4,vs=780,menge='4 Portionen, Auflaufform 30 × 20 cm',
  zutaten=[Z('240 g','Penne (roh)','','nudeln',240),Z('400 g','Hähnchenbrust','','haehnchen',400),Z('400 g','Brokkoli','','brokkoli',400),Z('100 g','Frischkäse light','','frischkaese',100),Z('300 ml','Milch (1,5 %)','','milch',300),Z('80 g','Reibekäse light','','reibekaese',80)],
  ex=['500 ml heiße Gemüsebrühe','1 Knoblauchzehe','1 TL Paprikapulver','Salz, Pfeffer, Muskat'],exnut=[],
  intro='Kein Nudeltopf, kein Abgießen: Die Nudeln kommen roh in die Form und garen im Ofen direkt in der cremigen Soße. Hähnchen und Brokkoli liegen gleich mit drin, am Ende wird nur die eine Form gespült: {k} kcal und {p} g Eiweiß pro Portion statt 780 für Nudelauflauf mit Sahne!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Das Hähnchen in kleine Würfel (2 cm) schneiden, den Brokkoli in kleine Röschen teilen.',
            'Die rohen Penne in die Auflaufform geben, Hähnchen und Brokkoli darauf verteilen und mit Salz, Pfeffer und Paprikapulver würzen.',
            'Heiße Brühe, Milch, Frischkäse, gepressten Knoblauch und Muskat glatt rühren und darübergießen. Die Nudeln müssen bedeckt sein.',
            'Mit Alufolie abdecken und 30 Minuten backen, dann einmal umrühren.',
            'Den Käse darüberstreuen und ohne Folie 12–15 Minuten goldbraun backen. Das Hähnchen muss innen ganz durch sein. 5 Minuten ruhen lassen, dann wird die Soße cremig.'],
  schluss='',hook='Nudeln roh in die Form? Ja, das geht 😳',frage='Nudelauflauf: Nudeln vorkochen oder roh hinein?',tags='#nudelauflauf #ofengericht #hähnchen #brokkoli #fitmitkev',
  oben=['Nudeln roh in die Form?','Ja, das geht!'],anfang='D',
  sprecher='Nudeln roh in die Form? Ja, das geht. Hähnchen und Brokkoli dazu, cremige Brühe darüber, Käse darauf und backen. Eine Portion hat nur {k} Kalorien.')
R['PizzaBowl']=dict(key='PizzaBowl',titel='Pizza-Bowl nur für dich',portion='die ganze Bowl',anzahl=1,vs=850,menge='1 Bowl, kleine Auflaufform 15 × 10 cm',
  zutaten=[Z('150 g','körniger Frischkäse','','huettenkaese',150),Z('1 Stück','Ei','','ei',st=1),Z('30 g','zarte Haferflocken','','haferflocken',30),Z('60 g','passierte Tomaten','','passiert',60),Z('40 g','Mozzarella light (gerieben)','','mozzarella',40),Z('20 g','Geflügelsalami','','salami',20)],
  ex=['½ TL Backpulver','1 TL Oregano','Salz, Pfeffer','etwas Basilikum'],exnut=[],
  intro='Eine Pizza nur für dich, direkt aus der Form gelöffelt. Der Boden besteht aus Hüttenkäse, Ei und Haferflocken, ganz ohne Hefe und ohne Kneten. Darauf Tomatensoße, Salami und Käse, der Fäden zieht: {k} kcal und {p} g Eiweiß die ganze Bowl statt 850 für eine Salamipizza!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und eine kleine Auflaufform (15 × 10 cm) einfetten.',
            'Körnigen Frischkäse, Ei, Haferflocken, Backpulver, Salz und Pfeffer verrühren, in die Form streichen und 15 Minuten vorbacken.',
            'Die passierten Tomaten mit Oregano, Salz und Pfeffer verrühren und auf den Boden streichen. Mozzarella und Salami darauf verteilen.',
            'Weitere 10–12 Minuten backen, bis der Käse goldbraun ist. Mit Basilikum bestreuen und warm löffeln.'],
  schluss='',hook='Pizzaboden aus Hüttenkäse? Ja, das klappt 🍕',frage='Pizza: mit Salami, Schinken oder nur mit Käse?',tags='#pizzabowl #pizza #hüttenkäse #nurfürdich #fitmitkev',
  oben=['Pizzaboden aus','Hüttenkäse?'],anfang='D',
  sprecher='Pizzaboden aus Hüttenkäse? Ja, das klappt. Mit Ei und Haferflocken verrühren, vorbacken, Tomatensoße, Salami und Käse darauf. Die ganze Bowl hat nur {k} Kalorien.')
R['PuereeHack']=dict(key='PuereeHack',titel='Hackbällchen auf Kartoffelpüree, überbacken',portion='pro Portion',anzahl=4,vs=750,menge='4 Portionen, Auflaufform 30 × 20 cm',
  zutaten=[Z('700 g','Kartoffeln (mehlig)','','kartoffeln',700),Z('150 ml','Milch (1,5 %)','','milch',150),Z('500 g','Rinderhack (mager)','','hack',500),Z('1 Stück','Ei','','ei',st=1),Z('30 g','Semmelbrösel','','semmelbroesel',30),Z('1 Stück','Zwiebel','','zwiebeln',80),Z('400 g','passierte Tomaten','','passiert',400),Z('80 g','Reibekäse light','','reibekaese',80)],
  ex=['1 TL Öl','1 TL Senf','1 TL Paprikapulver','Salz, Pfeffer, Muskat','etwas Petersilie'],exnut=[(45,0,0,5)],
  intro='Kartoffelpüree vom Vortag übrig? Ab in die Form damit. Darauf saftige Hackbällchen, Tomatensoße und Käse, und der Ofen macht den Rest. Alles, was zum Sattwerden dazugehört, liegt in einer Form: {k} kcal und {p} g Eiweiß pro Portion statt 750 für Hackbällchen mit Sahnepüree!',
  schritte=['Die Kartoffeln schälen, in Salzwasser 20 Minuten weich kochen und mit warmer Milch, Salz und Muskat stampfen (oder rund 800 g fertiges Püree vom Vortag nehmen). In eine Auflaufform streichen.',
            'Das Hack mit Ei, Semmelbröseln, fein gewürfelter Zwiebel, Senf, Paprikapulver, Salz und Pfeffer verkneten und 16 Bällchen formen.',
            'Das Öl in einer beschichteten Pfanne erhitzen und die Bällchen rundum 5 Minuten anbraten.',
            'Die Bällchen in das Püree setzen, die gewürzten passierten Tomaten darüber verteilen und mit dem Käse bestreuen.',
            'Bei 200 °C Ober-/Unterhitze 20 Minuten goldbraun überbacken, bis die Bällchen innen ganz durch sind. Mit Petersilie bestreuen.'],
  schluss='',hook='Kartoffelpüree übrig? Ab in die Form 🥔',frage='Hackbällchen: mit Püree, Nudeln oder Reis?',tags='#hackbällchen #kartoffelpüree #auflauf #hausmannskost #fitmitkev',
  oben=['Kartoffelpüree übrig?','Ab in die Form!'],anfang='D',
  sprecher='Kartoffelpüree übrig? Ab in die Form. Hackbällchen formen, anbraten und hineinsetzen, Tomatensoße und Käse darüber, goldbraun überbacken. Eine Portion hat nur {k} Kalorien.')
exec(q[q.index("VERBOTEN="):].replace('trbrot_texte','trtrend_texte'))
