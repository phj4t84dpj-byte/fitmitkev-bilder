# -*- coding: utf-8 -*-
# Test-Reels Mo 28.12.2026 (T121–T130, Instagram fitmitkevclips): Rezepte und Texte für 10 verschiedene neue Gerichte.
# Wie am So 27.12. (Kev 23.12., 17:45): jedes Gericht nur EINMAL, 10 am Tag, 5 morgens und 5 abends; kurze Frage oben, Stimme, Untertitel; je Gericht EIN Muse-Rohvideo (15 s).
# Schwerpunkt Silvester (Auswertung nach 48 Stunden am Mi 30.12., Gewinner können noch vor Silvester auf Facebook laufen) und Klassiker für den Januar.
# Rouladentopf: Kevs Ja vom 24.12., 09:55 („Ja bau als test reel“). Mitternachtssuppe: bewusster Test, ob eine Suppe als Reel läuft (als Bild laufen Suppen nicht).
# Nährwerte über die gemeinsame Tabelle (NUT), dazu ein paar Lebensmittel nur hier (je 100 g).
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
for k,v in {'bacon':(330,14,0.5,30),'tortillachips':(480,7,62,22),'salsa':(35,1.5,6,0.3)}.items(): NUT.setdefault(k,v)
R={}
R['MaisPuffer']=dict(key='MaisPuffer',titel='Mais-Puffer aus der Pfanne',portion='pro Stück',anzahl=8,vs=140,menge='8 Stück',
  zutaten=[Z('1 Dose','Mais (285 g abgetropft)','','mais',285),Z('2 Stück','Eier','','ei',st=2),Z('60 g','Dinkelmehl','','dinkelmehl',60),Z('2 Stück','Frühlingszwiebeln','','zwiebeln',30),Z('2 TL','Öl zum Braten','','oel',8),Z('150 g','Skyr','','skyr',150)],
  ex=['½ TL Backpulver','1 TL Paprikapulver','½ Bund Schnittlauch','etwas Petersilie','Salz, Pfeffer'],exnut=[],
  intro='Eine Dose Mais steht fast in jedem Vorratsschrank und wartet auf ihren Einsatz. Hier ist er: Mit Ei, etwas Mehl und Frühlingszwiebeln werden daraus in wenigen Minuten goldbraune Puffer, außen knusprig und innen saftig. Dazu ein Kräuter-Dip aus Skyr. Als Snack für den Silvesterabend oder als schnelles Abendessen: {k} kcal und {p} g Eiweiß pro Stück mit Dip statt 140 für einen Kartoffelpuffer aus dem Fett!',
  schritte=['Den Mais gut abtropfen lassen. Die Frühlingszwiebeln in feine Ringe schneiden.',
            'Eier, Mehl, Backpulver, Paprikapulver, Salz und Pfeffer zu einem dicken Teig verrühren. Mais und Frühlingszwiebeln unterheben.',
            'Wenig Öl in einer beschichteten Pfanne erhitzen. Je einen gehäuften Esslöffel Teig hineinsetzen, etwas flach drücken und bei mittlerer Hitze von jeder Seite 3 Minuten goldbraun braten.',
            'Den Skyr mit Schnittlauch, Salz und Pfeffer verrühren und zu den Puffern servieren. Wer mag, garniert mit Petersilie.'],
  schluss='',hook='Dose Mais im Schrank? Mach Puffer daraus 🌽',frage='Was steht bei dir immer im Vorratsschrank?',igtags='#maispuffer #mais #schnellerezepte #vorratsküche #fitmitkev',
  sprecher='Dose Mais im Schrank? Mach Puffer draus. Mais, Ei und Mehl verrühren, in wenig Öl goldbraun braten. Dazu Kräuter-Dip. Ein Puffer hat nur {k} Kalorien.')
R['Senfeier']=dict(key='Senfeier',titel='Senfeier mit Kartoffeln',portion='pro Portion',anzahl=4,vs=600,menge='4 Portionen',
  zutaten=[Z('8 Stück','Eier (Größe M)','','ei',st=8),Z('800 g','Kartoffeln','','kartoffeln',800),Z('15 g','Butter','','butter',15),Z('25 g','Dinkelmehl','','dinkelmehl',25),Z('300 ml','Milch (1,5 %)','','milch',300),Z('3 EL','Senf (mittelscharf)','','senf',45)],
  ex=['200 ml Gemüsebrühe','1 TL Zitronensaft','½ Bund Schnittlauch','Salz, Pfeffer'],exnut=[],
  intro='Senfeier kamen auf den Tisch, wenn am Monatsende nicht mehr viel im Kühlschrank war, und trotzdem hat sich jeder darauf gefreut. Die Soße wird hier mit Milch und nur wenig Butter gekocht, den kräftigen Geschmack bringt der Senf. Mit Kartoffeln ein Essen, das satt macht und fast nichts kostet: {k} kcal und {p} g Eiweiß pro Portion statt 600 mit Sahnesoße!',
  schritte=['Die Kartoffeln schälen und in Salzwasser etwa 20 Minuten gar kochen. Die Eier 8–9 Minuten kochen, abschrecken und pellen.',
            'Die Butter in einem Topf schmelzen, das Mehl einrühren und kurz anschwitzen. Milch und Brühe nach und nach mit dem Schneebesen einrühren und 5 Minuten leise kochen lassen.',
            'Den Senf einrühren und die Soße mit Zitronensaft, Salz und Pfeffer abschmecken. Sie soll jetzt nicht mehr kochen.',
            'Die Eier halbieren, in die Soße legen und mit Schnittlauch bestreuen. Mit den Kartoffeln servieren.'],
  schluss='',hook='Senfeier wie bei Oma, nur in leicht 🥚',frage='Senfeier: mit Salzkartoffeln oder mit Kartoffelpüree?',igtags='#senfeier #omasrezepte #hausmannskost #eier #fitmitkev',
  sprecher='Lust auf Senfeier? Wie bei Oma, nur in leicht. Mehl in Butter anschwitzen, Milch und Senf einrühren, halbe Eier hinein. Eine Portion hat nur {k} Kalorien.')
R['Rouladentopf']=dict(key='Rouladentopf',titel='Rouladentopf ohne Wickeln',portion='pro Portion',anzahl=4,vs=750,menge='4 Portionen',
  zutaten=[Z('500 g','Rinderrouladen (dünne Scheiben)','','rind',500),Z('100 g','Magere Schinkenwürfel','','kochschinken',100),Z('2 Stück','Zwiebeln','','zwiebel',st=2),Z('4 Stück','Gewürzgurken','','gurken',120),Z('2 EL','Senf (mittelscharf)','','senf',30),Z('1 EL','Tomatenmark','','tomatenmark',15),Z('1 EL','Öl','','oel',12),Z('800 g','Kartoffeln','','kartoffeln',800)],
  ex=['500 ml Rinderbrühe','2 EL Gurkenwasser','1 EL Speisestärke','1 Lorbeerblatt','etwas Petersilie','Salz, Pfeffer'],exnut=[[35,0,8.6,0]],
  intro='Rouladen liebt jeder, aber das Wickeln, Feststecken und Anbraten kostet Nerven. Hier kommt alles, was in eine Roulade gehört, einfach in einen Topf: Rindfleisch in Streifen, Zwiebeln, Schinken, Senf und Gewürzgurken. Die Soße schmeckt wie vom Sonntagstisch, und niemand muss Zahnstocher aus dem Fleisch ziehen: {k} kcal und {p} g Eiweiß pro Portion mit Kartoffeln statt 750 für eine Roulade mit Soße und Klößen!',
  schritte=['Das Fleisch in fingerbreite Streifen schneiden, die Zwiebeln würfeln, die Gewürzgurken in Scheiben schneiden.',
            'Das Öl in einem Schmortopf erhitzen und das Fleisch darin in zwei Portionen kräftig anbraten. Zwiebeln und Schinkenwürfel dazugeben und 3 Minuten mitbraten.',
            'Senf und Tomatenmark einrühren, mit der Brühe und dem Gurkenwasser ablöschen. Lorbeerblatt und Gurken dazugeben und zugedeckt bei kleiner Hitze schmoren, bis das Fleisch weich ist (etwa 75 Minuten).',
            'Die Stärke mit etwas kaltem Wasser anrühren, einrühren und kurz aufkochen. Mit Salz und Pfeffer abschmecken und mit Salzkartoffeln und Petersilie servieren.'],
  schluss='',hook='Rouladen ohne Wickeln: alles in einen Topf 😍',frage='Rouladen: klassisch gewickelt oder einfach aus dem Topf?',igtags='#rouladen #rouladentopf #omasrezepte #hausmannskost #fitmitkev',
  sprecher='Rouladen ohne Wickeln? Alles in einen Topf. Fleisch in Streifen anbraten, Zwiebeln, Schinken, Senf und Gurken dazu, in Brühe schmoren. Eine Portion hat nur {k} Kalorien.')
R['Mitternachtssuppe']=dict(key='Mitternachtssuppe',titel='Mitternachtssuppe für Silvester',portion='pro Portion',anzahl=6,vs=450,menge='6 Portionen',
  zutaten=[Z('500 g','Rinderhack (5 % Fett)','','hack',500),Z('2 Stück','Paprika (rot und gelb)','','paprika_st',st=2),Z('2 Stück','Zwiebeln','','zwiebel',st=2),Z('1 Dose','Kidneybohnen (255 g abgetropft)','','kidney',255),Z('1 Dose','Mais (285 g abgetropft)','','mais',285),Z('800 g','Gehackte Tomaten (2 Dosen)','','tomaten',800),Z('2 EL','Tomatenmark','','tomatenmark',30),Z('1 EL','Öl','','oel',12),Z('6 EL','Schmand light','','schmand_light',90)],
  ex=['500 ml Rinderbrühe','2 Knoblauchzehen','2 TL Paprikapulver','1 TL Kreuzkümmel','Chili nach Geschmack','etwas Petersilie','Salz, Pfeffer'],exnut=[],
  intro='Um Mitternacht wird angestoßen, und eine halbe Stunde später haben alle wieder Hunger. Dafür steht diese Suppe schon fertig auf dem Herd: Hackfleisch, Paprika, Bohnen, Mais und Tomaten, kräftig gewürzt. Du kochst sie am Nachmittag vor, und sie wird mit jeder Stunde besser. Ein Klecks Schmand obendrauf, fertig: {k} kcal und {p} g Eiweiß pro Portion statt 450 für die Partysuppe mit Mettwurst und Sahne!',
  schritte=['Zwiebeln, Knoblauch und Paprika würfeln. Bohnen und Mais abtropfen lassen.',
            'Das Öl in einem großen Topf erhitzen und das Hackfleisch darin krümelig anbraten. Zwiebeln, Knoblauch und Paprika 3 Minuten mitbraten.',
            'Tomatenmark, Paprikapulver und Kreuzkümmel kurz mitrösten. Tomaten und Brühe angießen, Bohnen und Mais dazugeben und 25 Minuten leise köcheln lassen.',
            'Mit Salz, Pfeffer und Chili abschmecken. In Schalen füllen und je einen Klecks Schmand und etwas Petersilie daraufgeben.'],
  schluss='',hook='Gäste an Silvester? Dann koch Mitternachtssuppe 🎆',frage='Was gibt es bei euch um Mitternacht?',igtags='#mitternachtssuppe #silvester #partysuppe #silvesteressen #fitmitkev',
  sprecher='Gäste an Silvester? Koch Mitternachtssuppe. Hack anbraten, Paprika, Bohnen, Mais und Tomaten dazu, alles leise köcheln lassen. Ein Klecks Schmand drauf. Eine Portion hat nur {k} Kalorien.')
R['BrokkoliGratin']=dict(key='BrokkoliGratin',titel='Kartoffelgratin mit Brokkoli',portion='pro Portion',anzahl=4,vs=520,menge='4 Portionen',
  zutaten=[Z('800 g','Kartoffeln (festkochend)','','kartoffeln',800),Z('400 g','Brokkoli','','brokkoli',400),Z('250 ml','Milch (1,5 %)','','milch',250),Z('100 g','Frischkäse light','','frischkaese',100),Z('80 g','Reibekäse light','','reibekaese',80)],
  ex=['1 Knoblauchzehe','1 TL Gemüsebrühe (Pulver)','Muskat','Salz, Pfeffer'],exnut=[],
  intro='Kartoffelgratin schwimmt normalerweise in Sahne. Dieses hier wird trotzdem cremig: Milch und Frischkäse ergeben die Soße, Brokkoli bringt Farbe auf den Tisch, und obendrauf wird der Käse goldbraun. Die hauchdünn geschnittenen Kartoffeln garen direkt im Ofen, vorkochen musst du nichts: {k} kcal und {p} g Eiweiß pro Portion statt 520 für Kartoffelgratin mit Sahne!',
  schritte=['Den Ofen auf 180 °C Umluft vorheizen. Die Kartoffeln schälen und in hauchdünne Scheiben schneiden oder hobeln. Den Brokkoli in kleine Röschen teilen.',
            'Die Kartoffelscheiben dachziegelartig in eine Auflaufform schichten und die Röschen dazwischenstecken.',
            'Milch, Frischkäse, gepressten Knoblauch, Brühpulver, Muskat, Salz und Pfeffer glatt rühren und darübergießen.',
            'Mit Alufolie abdecken und 30 Minuten backen. Die Folie entfernen, den Käse darüberstreuen und weitere 20 Minuten backen, bis das Gratin goldbraun ist.'],
  schluss='',hook='Kartoffelgratin ohne Sahne? Nimm Frischkäse 😍',frage='Kartoffelgratin: pur oder mit Gemüse?',igtags='#kartoffelgratin #brokkoli #auflauf #ofengericht #fitmitkev',
  sprecher='Gratin ohne Sahne? Nimm Frischkäse. Kartoffeln dünn schneiden, Brokkoli dazwischen, Soße aus Milch und Frischkäse drüber, mit Käse goldbraun backen. Eine Portion hat nur {k} Kalorien.')
R['NachosPfaennchen']=dict(key='NachosPfaennchen',titel='Nachos aus dem Raclette-Pfännchen',portion='pro Pfännchen',anzahl=8,vs=250,menge='8 Pfännchen',
  zutaten=[Z('120 g','Tortilla-Chips (natur)','','tortillachips',120),Z('160 g','Tomaten-Salsa','','salsa',160),Z('120 g','Reibekäse light','','reibekaese',120),Z('2 Stück','Frühlingszwiebeln','','zwiebeln',30),Z('150 g','Skyr','','skyr',150)],
  ex=['½ Bund Schnittlauch','1 TL Limettensaft','Salz, Pfeffer'],exnut=[],
  intro='Beim Raclette greifen alle zu Kartoffeln und Käse, bis keiner mehr kann. Diese Pfännchen bringen Abwechslung auf den Tisch und sind in zwei Minuten gefüllt: Tortilla-Chips, ein Löffel Salsa und etwas Käse, dann ab unter den Grill. Obendrauf kommt ein kühler Klecks Skyr-Dip. Die Kinder am Tisch lieben es, die Großen auch: {k} kcal und {p} g Eiweiß pro Pfännchen statt 250 für ein Pfännchen mit Raclettekäse und Speck!',
  schritte=['Den Skyr mit gehacktem Schnittlauch, Limettensaft, Salz und Pfeffer glatt rühren. Die Frühlingszwiebeln in feine Ringe schneiden.',
            'Je eine Handvoll Tortilla-Chips in ein Pfännchen geben und einen Esslöffel Salsa darauf verteilen.',
            'Mit Käse bestreuen und 3–4 Minuten unter den Raclette-Grill schieben, bis der Käse geschmolzen ist und Blasen wirft.',
            'Einen Klecks Dip daraufgeben, mit Frühlingszwiebeln bestreuen und sofort essen.'],
  schluss='',hook='Nachos beim Raclette? Ab ins Pfännchen 🧀',frage='Was kommt bei euch ins Raclette-Pfännchen?',igtags='#raclette #nachos #silvester #racletteideen #fitmitkev',
  sprecher='Nachos beim Raclette? Ab ins Pfännchen. Chips rein, Salsa und Käse drauf, ab unter den Grill. Dazu ein Klecks Dip. Ein Pfännchen hat nur {k} Kalorien.')
R['RacletteDips']=dict(key='RacletteDips',titel='Drei Raclette-Dips aus Skyr',portion='pro Portion',anzahl=12,vs=110,menge='3 Dips mit je 4 Portionen',
  zutaten=[Z('450 g','Skyr','','skyr',450),Z('150 g','Frischkäse light','','frischkaese',150),Z('1 EL','Tomatenmark','','tomatenmark',15),Z('1 TL','Honig','','honig',7)],
  ex=['½ Bund Schnittlauch und etwas Petersilie','1 kleine Knoblauchzehe','2 TL Currypulver','2 TL Paprikapulver','1 Spritzer Zitronensaft','Salz, Pfeffer'],exnut=[],
  intro='Zum Raclette und zum Fondue gehören Dips, und die meisten bestehen vor allem aus Mayonnaise. Diese drei rührst du in fünf Minuten aus einer Grundcreme an: Skyr und Frischkäse, einmal mit Kräutern und Knoblauch, einmal mit Curry und Honig, einmal mit Paprika und Tomate. Passt zu Kartoffeln, Fleisch und Gemüse: {k} kcal und {p} g Eiweiß pro Portion statt 110 für einen Dip mit Mayonnaise!',
  schritte=['Skyr und Frischkäse glatt rühren, mit Salz, Pfeffer und Zitronensaft würzen und auf drei Schälchen verteilen.',
            'Kräuter-Dip: gehackten Schnittlauch, Petersilie und den gepressten Knoblauch unterrühren.',
            'Curry-Dip: Currypulver und Honig unterrühren.',
            'Paprika-Dip: Tomatenmark und Paprikapulver unterrühren. Alle drei bis zum Essen kalt stellen.'],
  schluss='',hook='Dips zum Raclette ohne Mayo? Nimm Skyr 😍',frage='Welcher Dip darf bei euch nicht fehlen?',igtags='#raclette #dips #silvester #fondue #fitmitkev',
  sprecher='Dips ohne Mayo? Nimm Skyr. Mit Frischkäse glatt rühren und dritteln. Einmal Kräuter, einmal Curry mit Honig, einmal Paprika. Eine Portion hat nur {k} Kalorien.')
R['FlammkuchenMuffins']=dict(key='FlammkuchenMuffins',titel='Flammkuchen-Muffins',portion='pro Stück',anzahl=12,vs=220,menge='12 Stück',
  zutaten=[Z('200 g','Dinkelmehl','','dinkelmehl',200),Z('200 g','Magerquark','','quark',200),Z('2 Stück','Eier','','ei',st=2),Z('100 ml','Milch (1,5 %)','','milch',100),Z('100 g','Magere Schinkenwürfel','','kochschinken',100),Z('2 Stück','Rote Zwiebeln','','zwiebel',st=2),Z('60 g','Reibekäse light','','reibekaese',60),Z('100 g','Schmand light','','schmand_light',100)],
  ex=['1 Päckchen Backpulver','1 TL Salz','Pfeffer, Muskat','½ Bund Schnittlauch'],exnut=[],
  intro='Flammkuchen für viele Gäste heißt: Blech um Blech in den Ofen schieben, während die anderen feiern. Als Muffins backst du alle auf einmal, und jeder kann sie mit einer Hand essen. Der Teig aus Quark geht ohne Hefe und ohne Wartezeit, Schinken und Zwiebeln stecken schon drin, der Klecks Schmand kommt obendrauf: {k} kcal und {p} g Eiweiß pro Stück statt 220 für einen Flammkuchen-Muffin mit Blätterteig und Speck!',
  schritte=['Den Ofen auf 180 °C Umluft vorheizen und ein Muffinblech mit Papierförmchen auslegen. Eine Zwiebel fein würfeln, die andere in dünne Ringe schneiden.',
            'Mehl, Backpulver, Salz, Pfeffer und Muskat mischen. Quark, Eier und Milch dazugeben und zu einem dicken Teig verrühren. Schinkenwürfel, Zwiebelwürfel und Käse unterheben.',
            'Den Teig auf die 12 Förmchen verteilen. Auf jeden Muffin einen Teelöffel Schmand setzen und Zwiebelringe darauflegen.',
            '20–25 Minuten goldbraun backen und mit Schnittlauch bestreuen. Warm oder kalt servieren.'],
  schluss='',hook='Flammkuchen als Muffin? Ab ins Muffinblech 😍',frage='Flammkuchen: klassisch vom Blech oder als Muffin?',igtags='#flammkuchen #muffins #silvester #fingerfood #fitmitkev',
  sprecher='Flammkuchen als Muffin? Ab ins Muffinblech. Quarkteig mit Schinken und Zwiebeln verrühren, einfüllen, Schmand und Zwiebelringe drauf, goldbraun backen. Ein Muffin hat nur {k} Kalorien.')
R['DattelnSpeck']=dict(key='DattelnSpeck',titel='Datteln im Speckmantel aus dem Airfryer',portion='pro Stück',anzahl=16,vs=90,menge='16 Stück',
  zutaten=[Z('16 Stück','Datteln (entsteint)','','datteln',130),Z('8 Scheiben','Bacon (dünn geschnitten)','','bacon',110)],
  ex=['16 Zahnstocher','etwas Pfeffer'],exnut=[],
  intro='Datteln im Speckmantel sind auf jeder Party als Erstes weg: süß, salzig und knusprig in einem Bissen. Du brauchst nur zwei Zutaten und zehn Minuten. Im Airfryer wird der Speck rundherum kross, ganz ohne Fett in der Pfanne, und eine halbe Scheibe pro Dattel reicht völlig aus: {k} kcal pro Stück statt 90 mit Mandelfüllung und einer ganzen Scheibe Speck!',
  schritte=['Die Baconscheiben quer halbieren.',
            'Jede Dattel in eine halbe Scheibe wickeln und mit einem Zahnstocher feststecken.',
            'Mit der Naht nach unten in den Korb des Airfryers setzen und bei 190 °C 8–10 Minuten backen, bis der Speck knusprig ist. Im Ofen dauert es bei 200 °C Umluft etwa 15 Minuten.',
            'Kurz auf Küchenpapier abtropfen lassen und lauwarm servieren.'],
  schluss='',hook='Fingerfood aus nur 2 Zutaten: Datteln im Speckmantel 😍',frage='Datteln im Speckmantel: pur oder mit Mandel gefüllt?',igtags='#dattelnimspeckmantel #silvester #fingerfood #airfryer #fitmitkev',
  sprecher='Snack aus nur zwei Zutaten? Datteln im Speckmantel. Jede Dattel in eine halbe Scheibe Speck wickeln, im Airfryer knusprig backen. Ein Stück hat nur {k} Kalorien.')
R['SchokoLasagne']=dict(key='SchokoLasagne',titel='Schoko-Lasagne ohne Backen',portion='pro Stück',anzahl=12,vs=320,menge='12 Stücke',
  zutaten=[Z('150 g','Butterkekse','','butterkekse',150),Z('40 g','Butter','','butter',40),Z('500 ml','Milch (1,5 %)','','milch',500),Z('1 Päckchen','Schoko-Puddingpulver','','puddingpulver',37),Z('30 g','Backkakao','','kakao',30),Z('500 g','Magerquark','','quark',500),Z('250 g','Skyr','','skyr',250),Z('70 g','Erythrit','','erythrit',70)],
  ex=['1 TL Vanilleextrakt'],exnut=[],
  intro='Diese Lasagne kommt ganz ohne Nudeln und ohne Ofen aus: unten ein Boden aus Keksbröseln, darauf dicker Schokopudding, darüber eine helle Quarkcreme und obendrauf Kakao. Du bereitest sie am Vortag zu, stellst sie in den Kühlschrank und hast am Silvesterabend ein Dessert für zwölf: {k} kcal und {p} g Eiweiß pro Stück statt 320 mit Sahne und Frischkäse!',
  schritte=['Die Butterkekse fein zerbröseln, mit der geschmolzenen Butter und 1 EL Kakao mischen und in einer Auflaufform (etwa 20 × 30 cm) mit einem Löffelrücken fest andrücken.',
            'Das Puddingpulver mit 1 EL Kakao, gut der Hälfte der Süße und 6 EL der Milch glatt rühren. Die übrige Milch aufkochen, das Pulver einrühren und 1 Minute kochen lassen. Lauwarm auf den Boden gießen und glatt streichen.',
            'Quark, Skyr, die restliche Süße und Vanille cremig rühren und vorsichtig auf dem Pudding verstreichen.',
            'Mit dem restlichen Kakao bestäuben und mindestens 4 Stunden kalt stellen, am besten über Nacht.'],
  schluss='',hook='Dessert für Silvester? Schoko-Lasagne ohne Backen 🍫',frage='Welches Dessert gibt es bei euch an Silvester?',igtags='#schokolasagne #ohnebacken #silvesterdessert #dessert #fitmitkev',
  sprecher='Dessert für Silvester? Schoko-Lasagne ohne Backen. Keksboden andrücken, Schokopudding drauf, Quarkcreme drüber, mit Kakao bestäuben und kalt stellen. Ein Stück hat nur {k} Kalorien.')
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
    json.dump(out,open(T+'testreels/tr2812_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'statt',v['vs'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher'])
