# -*- coding: utf-8 -*-
# Test-Reels Di 29.12.2026 (T131–T140, Instagram fitmitkevclips): Rezepte und Texte für 10 verschiedene neue Gerichte.
# Wie am So 27.12. und Mo 28.12. (Kev 23.12., 17:45): jedes Gericht nur EINMAL, 10 am Tag, 5 morgens und 5 abends; kurze Frage oben, Stimme, Untertitel; je Gericht EIN Muse-Rohvideo (15 s).
# Kevs Wunsch vom 24.12., 12:16: „Nudelsalate können wir mal demnächst als Bild und Testreel testen / Geht immer mega für Weihnachten und silvester /
#   + silvester snacks wie die Käsepuffs, sowas wird als idee schnell gespeichert und an freunde geteilt“
#   → ein Nudelsalat (Tortellini-Salat) und sechs Snacks für den Silvesterabend (Käse-Chips, Pumpernickel-Häppchen, Ofen-Feta, Mini-Paprika, Quesadilla, Neujahrsbrezel).
# In den Sprechertexten steht nirgends „Skyr“ (die Stimme spricht es wie „Skier“, Mo 28.12.).
# Nährwerte über die gemeinsame Tabelle (NUT), dazu ein paar Lebensmittel nur hier (je 100 g).
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
for k,v in {'pumpernickel':(190,5,37,1),'rucola':(25,2.6,2,0.7),'joghurt':(50,4,5,1.5),'baguette':(270,9,55,1.5)}.items(): NUT.setdefault(k,v)
R={}
R['KaeseChips']=dict(key='KaeseChips',titel='Käse-Chips aus dem Ofen',portion='pro Portion',anzahl=3,vs=270,menge='12 Chips (3 Portionen)',
  zutaten=[Z('100 g','Parmesan (am Stück)','','parmesan',100),Z('150 g','Skyr','','skyr',150)],
  ex=['½ Bund Schnittlauch','1 TL Paprikapulver (wer mag)','Salz, Pfeffer'],exnut=[],
  intro='Für diese Chips brauchst du genau eine Zutat: Käse. Kleine Häufchen geriebener Parmesan schmelzen im Ofen zu hauchdünnen Talern und werden beim Abkühlen so knusprig wie Chips aus der Tüte. Zum Knabbern auf dem Sofa, zum Anstoßen an Silvester oder als Topping auf dem Salat. Dazu passt ein schneller Kräuter-Dip: {k} kcal und {p} g Eiweiß pro Portion (4 Chips mit Dip) statt 270 für eine halbe Tüte Kartoffelchips!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein Blech mit Backpapier belegen. Den Parmesan fein reiben.',
            'Mit einem Esslöffel 12 kleine Häufchen mit viel Abstand auf das Blech setzen und mit dem Löffelrücken flach drücken. Wer mag, streut etwas Paprikapulver darüber.',
            '5–7 Minuten backen, bis die Taler goldbraun sind und Blasen werfen. Bleib dabei, sie werden schnell zu dunkel.',
            'Auf dem Blech ganz abkühlen lassen, erst dann werden sie knusprig. Den Skyr mit Schnittlauch, Salz und Pfeffer verrühren und dazu reichen.'],
  schluss='',hook='Chips aus nur einer Zutat? Nimm Käse 🧀',frage='Chips: lieber pur oder mit Paprika?',igtags='#käsechips #parmesanchips #silvestersnack #fingerfood #fitmitkev',
  sprecher='Chips aus nur einer Zutat? Nimm Käse. Kleine Häufchen Parmesan aufs Blech setzen, flach drücken und goldbraun backen. Eine Portion hat nur {k} Kalorien.')
R['TortelliniSalat']=dict(key='TortelliniSalat',titel='Tortellini-Salat für Silvester',portion='pro Portion',anzahl=6,vs=550,menge='6 Portionen',
  zutaten=[Z('500 g','Tortellini (Kühlregal, mit Käsefüllung)','','tortellini',500),Z('250 g','Kirschtomaten','','tomate',250),Z('1 Stück','Gelbe Paprika','','paprika_st',st=1),Z('125 g','Mini-Mozzarella light','','mozzarella',125),Z('80 g','Rucola','','rucola',80),Z('200 g','Joghurt (1,5 %)','','joghurt',200),Z('2 EL','Tomatenmark','','tomatenmark',30),Z('1 EL','Olivenöl','','oel',12)],
  ex=['2 EL heller Balsamico-Essig','1 TL Honig','1 TL getrocknete italienische Kräuter','einige Blätter Basilikum','Salz, Pfeffer'],exnut=[[22,0,5.6,0]],
  intro='Kein Buffet ohne Nudelsalat, und an Silvester darf er ruhig etwas Besonderes sein: Tortellini statt Nudeln, dazu Kirschtomaten, Paprika, Mini-Mozzarella und Rucola. Das Dressing aus Joghurt und Tomatenmark macht ihn cremig, ganz ohne Mayonnaise. Du bereitest ihn am Nachmittag vor, nur der Rucola kommt erst kurz vor dem Servieren dazu: {k} kcal und {p} g Eiweiß pro Portion statt 550 für Tortellini-Salat mit Mayonnaise und Salami!',
  schritte=['Die Tortellini nach Packungsangabe kochen, abgießen, kalt abschrecken und abkühlen lassen.',
            'Die Kirschtomaten halbieren, die Paprika klein würfeln und den Mozzarella abtropfen lassen.',
            'Joghurt, Tomatenmark, Öl, Essig, Honig und Kräuter verrühren und mit Salz und Pfeffer kräftig abschmecken.',
            'Tortellini, Tomaten, Paprika und Mozzarella mit dem Dressing mischen und im Kühlschrank durchziehen lassen. Kurz vor dem Servieren Rucola und Basilikum unterheben.'],
  schluss='',hook='Nudelsalat für Silvester? Mit Tortellini 🥗',frage='Nudelsalat: mit Mayo oder mit Joghurt-Dressing?',igtags='#tortellinisalat #nudelsalat #silvester #partysalat #fitmitkev',
  sprecher='Nudelsalat für Silvester? Mit Tortellini. Kochen, abkühlen lassen, Tomaten, Paprika und Mozzarella dazu, Joghurt-Dressing drüber, am Ende Rucola unterheben. Eine Portion hat nur {k} Kalorien.')
R['Huehnerfrikassee']=dict(key='Huehnerfrikassee',titel='Hühnerfrikassee in leicht',portion='pro Portion',anzahl=4,vs=700,menge='4 Portionen',
  zutaten=[Z('500 g','Hähnchenbrustfilet','','haehnchen',500),Z('250 g','Champignons','','champignons',250),Z('200 g','Erbsen (TK)','','erbsen',200),Z('2 Stück','Möhren','','karotten',160),Z('20 g','Butter','','butter',20),Z('30 g','Dinkelmehl','','dinkelmehl',30),Z('200 ml','Milch (1,5 %)','','milch',200),Z('200 g','Reis','','reis',200)],
  ex=['500 ml Hühnerbrühe','1 Lorbeerblatt','1 EL Zitronensaft','Muskat','etwas Petersilie','Salz, Pfeffer'],exnut=[],
  intro='Hühnerfrikassee gab es bei vielen sonntags, mit einer Soße aus Butter, Sahne und Eigelb. Diese Version wird genauso cremig, aber die Soße besteht aus Brühe und Milch, gebunden mit einer kleinen Mehlschwitze. Zartes Hähnchen, Champignons, Erbsen und Möhren, dazu Reis: {k} kcal und {p} g Eiweiß pro Portion mit Reis statt 700 für Frikassee mit Sahnesoße!',
  schritte=['Die Brühe mit dem Lorbeerblatt aufkochen. Das Hähnchen hineinlegen und bei kleiner Hitze 15 Minuten gar ziehen lassen. Herausnehmen, in mundgerechte Stücke schneiden und die Brühe aufheben. Den Reis nach Packungsangabe kochen.',
            'Die Butter in einem großen Topf schmelzen, das Mehl einrühren und kurz anschwitzen. 400 ml der Brühe und die Milch nach und nach mit dem Schneebesen einrühren.',
            'Die Möhren in dünne Scheiben und die Champignons in Scheiben schneiden. Beides in die Soße geben und 8 Minuten leise köcheln lassen. Dann die Erbsen und das Hähnchen dazugeben und 3 Minuten erwärmen.',
            'Mit Zitronensaft, Muskat, Salz und Pfeffer abschmecken, mit Petersilie bestreuen und mit dem Reis servieren.'],
  schluss='',hook='Frikassee ohne Sahne? So wird es trotzdem cremig 😍',frage='Hühnerfrikassee: mit Reis oder mit Kartoffeln?',igtags='#hühnerfrikassee #frikassee #hausmannskost #klassiker #fitmitkev',
  sprecher='Frikassee ohne Sahne? So wird es cremig. Mehl in Butter anschwitzen, Brühe und Milch dazu, Hähnchen und Gemüse hinein. Eine Portion hat nur {k} Kalorien.')
R['PumpernickelHaeppchen']=dict(key='PumpernickelHaeppchen',titel='Party-Häppchen auf Pumpernickel',portion='pro Stück',anzahl=24,vs=95,menge='24 Stück',
  zutaten=[Z('250 g','Pumpernickel-Taler (rund)','','pumpernickel',250),Z('200 g','Frischkäse light','','frischkaese',200),Z('100 g','Magerquark','','quark',100),Z('½ Stück','Salatgurke','','gurke_fr',150),Z('100 g','Kochschinken (dünn geschnitten)','','kochschinken',100)],
  ex=['1 Bund Schnittlauch','1 TL Zitronensaft','Salz, Pfeffer'],exnut=[],
  intro='Diese Häppchen stehen in zehn Minuten auf dem Tisch und sehen aus wie vom Partyservice: runde Pumpernickel-Taler, darauf eine Creme aus Frischkäse und Schnittlauch, eine Scheibe Gurke und ein Röllchen Schinken. Das kräftige Brot macht satt, und nichts weicht durch, auch wenn die Platte schon eine Stunde steht: {k} kcal und {p} g Eiweiß pro Stück statt 95 für ein Häppchen mit Butter und Salami!',
  schritte=['Frischkäse, Quark und Zitronensaft glatt rühren. Den Schnittlauch in feine Röllchen schneiden, zwei Drittel davon unterrühren und mit Salz und Pfeffer abschmecken.',
            'Die Gurke in dünne Scheiben schneiden. Den Schinken in 24 Streifen schneiden und jeden Streifen locker aufrollen.',
            'Auf jeden Pumpernickel-Taler einen Teelöffel Creme geben, eine Gurkenscheibe darauflegen und ein Schinkenröllchen daraufsetzen.',
            'Mit dem restlichen Schnittlauch bestreuen und bis zum Servieren kalt stellen.'],
  schluss='',hook='Häppchen für Gäste? Nimm Pumpernickel 🎉',frage='Was liegt bei euch an Silvester auf der Platte?',igtags='#häppchen #pumpernickel #silvester #fingerfood #fitmitkev',
  sprecher='Häppchen für Gäste? Nimm Pumpernickel. Frischkäse mit Schnittlauch verrühren, auf die Taler geben, Gurke und Schinken drauf. Ein Häppchen hat nur {k} Kalorien.')
R['OfenRisotto']=dict(key='OfenRisotto',titel='Ofen-Risotto ohne Rühren',portion='pro Portion',anzahl=4,vs=650,menge='4 Portionen',
  zutaten=[Z('300 g','Risotto-Reis','','reis',300),Z('400 g','Champignons','','champignons',400),Z('1 Stück','Zwiebel','','zwiebel',st=1),Z('150 g','Erbsen (TK)','','erbsen',150),Z('100 g','Frischkäse light','','frischkaese',100),Z('40 g','Parmesan','','parmesan',40),Z('1 EL','Öl','','oel',12)],
  ex=['900 ml heiße Gemüsebrühe','2 Knoblauchzehen','etwas Petersilie','Salz, Pfeffer'],exnut=[],
  intro='Risotto schmeckt herrlich, aber wer hat schon Lust, die ganze Zeit am Herd zu stehen und zu rühren? Hier erledigt der Ofen die Arbeit: Reis, Pilze und heiße Brühe kommen in die Form, und du hast die Hände frei. Am Ende mischst du nur noch Erbsen, Frischkäse und Parmesan unter, und es wird so cremig wie aus dem Topf: {k} kcal und {p} g Eiweiß pro Portion statt 650 für Risotto mit Butter, Wein und viel Parmesan!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Champignons in Scheiben schneiden, Zwiebel und Knoblauch fein würfeln.',
            'Das Öl in einer Pfanne erhitzen und Pilze, Zwiebel und Knoblauch darin 5 Minuten kräftig anbraten. Mit dem Reis in eine große Auflaufform geben.',
            'Die heiße Brühe darübergießen und die Form mit Alufolie fest verschließen. 25 Minuten im Ofen garen.',
            'Die Folie entfernen, Erbsen, Frischkäse und Parmesan untermischen und weitere 5 Minuten offen in den Ofen stellen. Mit Salz und Pfeffer abschmecken und mit Petersilie bestreuen.'],
  schluss='',hook='Risotto ohne Rühren? Ab in den Ofen 😍',frage='Risotto: mit Pilzen oder mit Gemüse?',igtags='#risotto #ofenrisotto #ofengericht #pilzrisotto #fitmitkev',
  sprecher='Risotto ohne Rühren? Ab in den Ofen. Reis und Pilze in die Form, heiße Brühe drüber, am Ende Parmesan dazu. Eine Portion hat nur {k} Kalorien.')
R['OfenFeta']=dict(key='OfenFeta',titel='Ofen-Feta mit Tomaten und Honig',portion='pro Portion',anzahl=4,vs=560,menge='4 Portionen',
  zutaten=[Z('2 Stück','Feta light (à 180 g)','','feta',360),Z('400 g','Kirschtomaten','','tomate',400),Z('1 Stück','Rote Zwiebel','','zwiebel',st=1),Z('1 EL','Olivenöl','','oel',12),Z('1 EL','Honig','','honig',20),Z('200 g','Baguette','','baguette',200)],
  ex=['2 Knoblauchzehen','1 TL getrockneter Oregano','Chiliflocken nach Geschmack','Pfeffer'],exnut=[],
  intro='Feta, ein paar Tomaten und ein heißer Ofen: Mehr braucht es nicht für die Vorspeise, um die sich an Silvester alle versammeln. Der Feta wird im Ofen weich und cremig, die Tomaten platzen auf, und der Löffel Honig bringt genau die Mischung aus salzig und süß, bei der keiner aufhören kann. Dazu knuspriges Baguette zum Dippen: {k} kcal und {p} g Eiweiß pro Portion mit Brot statt 560 mit normalem Feta und viel Öl!',
  schritte=['Den Ofen auf 200 °C Umluft vorheizen. Die Zwiebel in schmale Spalten schneiden, den Knoblauch in Scheiben.',
            'Den Feta in eine Auflaufform legen. Tomaten, Zwiebel und Knoblauch rundherum verteilen.',
            'Öl und Honig über Feta und Tomaten träufeln und mit Oregano, Chili und Pfeffer würzen.',
            'Etwa 20 Minuten backen, bis die Tomaten aufplatzen und der Feta an den Rändern goldbraun wird. Das Baguette in Scheiben schneiden, die letzten 5 Minuten mit in den Ofen legen und zum Dippen servieren.'],
  schluss='',hook='Feta aus dem Ofen? Mit Tomaten und Honig 😍',frage='Ofen-Feta: mit Honig oder lieber scharf?',igtags='#ofenfeta #feta #silvester #vorspeise #fitmitkev',
  sprecher='Feta aus dem Ofen? Mit Tomaten und Honig. Feta in die Form, Tomaten drumherum, Honig drüber und goldbraun backen. Eine Portion hat nur {k} Kalorien.')
R['MiniPaprika']=dict(key='MiniPaprika',titel='Gefüllte Mini-Paprika',portion='pro Stück',anzahl=24,vs=60,menge='24 Hälften',
  zutaten=[Z('12 Stück','Mini-Paprika (rot, gelb, orange)','','paprika',350),Z('200 g','Frischkäse light','','frischkaese',200),Z('100 g','Feta light','','feta',100)],
  ex=['1 Bund Schnittlauch','1 TL Paprikapulver','1 TL Zitronensaft','Pfeffer'],exnut=[],
  intro='Bunt, knackig und in fünf Minuten fertig: Diese kleinen Paprika-Schiffchen sind das Fingerfood, das auf jedem Buffet zuerst leer ist. Die Füllung aus Frischkäse und Feta rührst du mit einer Gabel zusammen, gekocht oder gebacken wird nichts. Du kannst sie schon am Vormittag füllen und bis zum Abend kalt stellen: {k} kcal und {p} g Eiweiß pro Hälfte statt 60 mit Doppelrahm-Frischkäse und Speck!',
  schritte=['Die Mini-Paprika waschen, längs halbieren und die Kerne entfernen.',
            'Den Feta mit einer Gabel fein zerdrücken und mit Frischkäse, Zitronensaft und Pfeffer cremig rühren. Den Schnittlauch in Röllchen schneiden und die Hälfte unterrühren.',
            'Die Creme mit einem Teelöffel in die Paprikahälften füllen.',
            'Mit Paprikapulver bestäuben, mit dem restlichen Schnittlauch bestreuen und bis zum Servieren kalt stellen.'],
  schluss='',hook='Fingerfood in 5 Minuten: gefüllte Mini-Paprika 🫑',frage='Mini-Paprika: kalt gefüllt oder aus dem Ofen?',igtags='#minipaprika #fingerfood #silvester #partysnack #fitmitkev',
  sprecher='Fingerfood in fünf Minuten? Gefüllte Mini-Paprika. Paprika halbieren, Frischkäse mit Feta und Schnittlauch verrühren, einfüllen, fertig. Eine Hälfte hat nur {k} Kalorien.')
R['Quesadilla']=dict(key='Quesadilla',titel='Quesadilla aus der Pfanne',portion='pro Stück',anzahl=4,vs=600,menge='4 Stück',
  zutaten=[Z('4 Stück','Weizen-Tortillas (à 60 g)','','tortilla',240),Z('120 g','Reibekäse light','','reibekaese',120),Z('150 g','Mais (Dose, abgetropft)','','mais',150),Z('150 g','Kidneybohnen (Dose, abgetropft)','','kidney',150),Z('1 Stück','Rote Paprika','','paprika_st',st=1),Z('2 Stück','Frühlingszwiebeln','','zwiebeln',30),Z('150 g','Skyr','','skyr',150)],
  ex=['1 TL Paprikapulver','½ TL Kreuzkümmel','1 TL Limettensaft','Salz, Pfeffer'],exnut=[],
  intro='Außen knusprig, innen zieht der Käse Fäden: Eine Quesadilla ist in fünf Minuten gebraten und macht richtig satt. Die Tortilla wird zur Hälfte mit Käse, Mais, Bohnen und Paprika belegt, zugeklappt und ohne Fett in der Pfanne gebräunt. In Ecken geschnitten ist sie auch ein Snack für den Silvesterabend, dazu ein kühler Dip: {k} kcal und {p} g Eiweiß pro Stück mit Dip statt 600 mit normalem Käse und Sour Cream!',
  schritte=['Die Paprika klein würfeln, die Frühlingszwiebeln in Ringe schneiden. Mais und Bohnen abtropfen lassen und alles mit Paprikapulver, Kreuzkümmel, Salz und Pfeffer mischen.',
            'Eine Hälfte jeder Tortilla mit etwas Käse bestreuen, die Füllung darauf verteilen, den restlichen Käse darübergeben und die Tortilla zuklappen.',
            'In einer beschichteten Pfanne ohne Fett bei mittlerer Hitze von jeder Seite 2–3 Minuten braten, bis die Tortilla goldbraun und der Käse geschmolzen ist.',
            'Den Skyr mit Limettensaft, Salz und Pfeffer verrühren. Die Quesadillas in Ecken schneiden und mit dem Dip servieren.'],
  schluss='',hook='Quesadilla aus der Pfanne: außen knusprig, innen Käse 🧀',frage='Quesadilla: mit Hähnchen oder mit Bohnen?',igtags='#quesadilla #pfannengericht #schnellerezepte #silvestersnack #fitmitkev',
  sprecher='Quesadilla aus der Pfanne? Außen knusprig, innen Käse. Tortilla mit Käse, Mais und Bohnen belegen, zuklappen und goldbraun braten. Ein Stück hat nur {k} Kalorien.')
R['Neujahrsbrezel']=dict(key='Neujahrsbrezel',titel='Neujahrsbrezel ohne Hefe',portion='pro Stück',anzahl=12,vs=270,menge='1 große Brezel (12 Stücke)',
  zutaten=[Z('300 g','Dinkelmehl (Type 630)','','dinkelmehl',300),Z('150 g','Magerquark','','quark',150),Z('6 EL','Milch (1,5 %)','','milch',60),Z('4 EL','Öl','','oel',40),Z('60 g','Erythrit','','erythrit',60),Z('1 Stück','Eigelb','','eigelb',st=1),Z('15 g','Mandelblättchen','','mandelblaettchen',15)],
  ex=['1 Päckchen Backpulver','1 TL Vanilleextrakt','1 Prise Salz','1 EL Milch zum Bestreichen'],exnut=[],
  intro='Die Neujahrsbrezel soll Glück für das neue Jahr bringen, und in vielen Familien wird sie am Neujahrsmorgen zum Frühstück angeschnitten. Beim Bäcker ist sie aus schwerem Hefeteig mit viel Butter. Diese hier gelingt mit Quark-Öl-Teig: kein Warten, kein Gehenlassen, der Teig ist in fünf Minuten verknetet und sofort fertig zum Formen: {k} kcal und {p} g Eiweiß pro Stück statt 270 für ein Stück vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Quark, Milch, Öl, Süße, Vanille und Salz verrühren. Mehl und Backpulver mischen, dazugeben und alles zu einem glatten Teig verkneten.',
            'Den Teig auf wenig Mehl zu einer etwa 1 Meter langen Rolle formen, die an den Enden dünner wird. Auf einem Blech mit Backpapier zu einer großen Brezel legen und die Enden leicht andrücken.',
            'Das Eigelb mit 1 EL Milch verquirlen, die Brezel damit bestreichen und mit den Mandelblättchen bestreuen.',
            'Etwa 25 Minuten goldbraun backen und auf einem Gitter abkühlen lassen. Schmeckt pur oder mit etwas Butter und Marmelade.'],
  schluss='',hook='Neujahrsbrezel selber backen? Geht ohne Hefe 🥨',frage='Gibt es bei euch an Neujahr eine Brezel?',igtags='#neujahrsbrezel #neujahr #silvester #backenohnehefe #fitmitkev',
  sprecher='Neujahrsbrezel selber backen? Geht ohne Hefe. Quark, Öl und Mehl verkneten, zur Brezel legen, mit Eigelb bestreichen und goldbraun backen. Ein Stück hat nur {k} Kalorien.')
R['RoteGruetze']=dict(key='RoteGruetze',titel='Rote Grütze mit Vanillesoße',portion='pro Portion',anzahl=6,vs=260,menge='6 Portionen',
  zutaten=[Z('500 g','Beerenmischung (TK)','','beeren',500),Z('1 Glas','Sauerkirschen (350 g abgetropft)','','sauerkirschen_glas',350),Z('35 g','Speisestärke','','speisestaerke',35),Z('60 g','Erythrit','','erythrit',60),Z('400 ml','Milch (1,5 %)','','milch',400),Z('½ Päckchen','Vanille-Puddingpulver','','puddingpulver',18)],
  ex=['250 ml Saft aus dem Kirschglas','1 TL Vanilleextrakt'],exnut=[[125,0,30,0]],
  intro='Rote Grütze kennt jeder aus dem Becher im Kühlregal, dabei ist sie in zehn Minuten selbst gekocht und schmeckt dann nach echten Früchten. Beeren aus dem Tiefkühlfach und Sauerkirschen kochen kurz auf und werden mit etwas Stärke gebunden. Dazu gibt es eine helle Vanillesoße aus Milch. Ein Dessert, das du schon am Vortag in den Kühlschrank stellst: {k} kcal und {p} g Eiweiß pro Portion mit Soße statt 260 für Rote Grütze mit Sahnesoße!',
  schritte=['Die Kirschen abtropfen lassen und den Saft auffangen. 250 ml Saft abmessen, 5 EL davon mit der Speisestärke glatt rühren.',
            'Den übrigen Saft mit zwei Dritteln der Süße und der Vanille aufkochen. Die gefrorenen Beeren und die Kirschen dazugeben und wieder zum Kochen bringen.',
            'Die angerührte Stärke einrühren und 1 Minute unter Rühren kochen, bis die Grütze dick und glänzend wird. In eine Schüssel füllen und kalt stellen.',
            'Für die Soße das Puddingpulver mit der restlichen Süße und 4 EL Milch glatt rühren. Die übrige Milch aufkochen, das Pulver einrühren, einmal aufkochen und abkühlen lassen. Zur Grütze servieren.'],
  schluss='',hook='Lust auf Rote Grütze? Mit Vanillesoße 😍',frage='Rote Grütze: mit Vanillesoße oder mit Eis?',igtags='#rotegrütze #dessert #nachtisch #vanillesoße #fitmitkev',
  sprecher='Lust auf Rote Grütze? Mit Vanillesoße. Beeren und Kirschen aufkochen, mit Stärke binden und kalt stellen. Eine Portion mit Soße hat nur {k} Kalorien.')
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','kein zucker','zugesetzter zucker','xylit','kommentiere','konditor','im glas','wie früher','höfliche menschen','gta')
out={}
for key,r in R.items():
    A={key:r}; suesse.wahl(A); r=A[key]
    k,p,c,f=macros4(r); lab=r['portion']
    sp=r['sprecher'].format(k=k,p=p)
    assert '!' not in sp and 20<=len(sp.split())<=31, (key,len(sp.split()))
    zut="\n".join(f"• {x['menge']} {x['name']}" for x in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+(f"\n\n{r['schluss']}" if r['schluss'] else ''); zus=suesse.zeile(r,macros4)
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    ig=schutz.beitrag(f"{r['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}")[0:]+f"\n\n{r['igtags']}"
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"))
    low=(ig+fc+' '+r['titel']+' '+sp).lower()
    for w in VERBOTEN: assert w not in low,(key,w)
    for w in ('usa','esn'): assert not re.search(rf'\b{w}\b',low),(key,w)          # als ganzes Wort („zusammen“ enthält „usa“ nur als Buchstabenfolge)
    assert not re.search(r'wie bei oma(?!, nur in leicht)',low),(key,'wie bei Oma nur mit „in leicht“')
    assert '0' not in re.sub(r'https?://\S+|#\w+','',ig+fc), key
    assert len(ig)<=2200,(key,len(ig)); assert r['vs']>k
    assert r['portion']!='pro Portion' or k<=500, key
    assert 4<=len(r['igtags'].split())<=5 and '#abnehmen' not in r['igtags']
    out[key]=dict(titel=r['titel'],kcal=k,eiweiss=p,kh=c,fett=f,sprecher=sp,ig=ig,fc=fc,vs=r['vs'],portion=lab,hook=r['hook'],frage=r['frage'],igtags=r['igtags'])
if __name__=='__main__':
    json.dump(out,open(T+'testreels/tr2912_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'statt',v['vs'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher'])
