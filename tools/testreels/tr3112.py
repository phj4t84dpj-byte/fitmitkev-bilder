# -*- coding: utf-8 -*-
# Test-Reels Do 31.12.2026 (T151–T160, Instagram fitmitkevclips): Rezepte und Texte für 10 verschiedene neue Gerichte.
# Wie So 27.12. bis Mi 30.12.: jedes Gericht nur EINMAL, 10 am Tag; kurze Frage oben, Stimme, Untertitel; je Gericht EIN Muse-Rohvideo (15 s).
# Mischung nach dem Reel-Plan vom Sa 26.12. (Kevs „Ja go“ 16:44): Reste-Fragen, Klassiker in neuer Form, Kindheits-Klassiker herzhaft in leicht.
#   Am Do gibt es noch keine Reste von Silvester → drei Silvester-Snacks (Spinat-Feta-Puffs = Kevs Idee 2, Glückspilze, Wrap-Röllchen),
#   fünf Klassiker in leicht (Geflügelsalat, Milchnudeln, Bauerntopf, Schinkennudeln, Falscher Hase) und zwei Reste-Fragen (Würstchen, Lebkuchen).
#   Format-Test: Die fünf Klassiker tragen oben die Zeile „Klassiker in leicht“ + „n von 10: Gericht“ (durchgezählte Reihe bis 10), die anderen fünf nicht.
#   Kev Sa 26.12.2026, 20:16: „lass uns Reihenfolge lieber 1 von 10 machen, also möchte bis 10 die Reihe haben“ (vorher stand dort „Teil n: Gericht“).
# 14-Tage-Prüfung am Sa 26.12. (tools/laeufe.py, alle testreels_*.json, tools/reels07/reels_*.json): keines der zehn Gerichte lief seit dem 17.12. als Bild oder Reel.
#   Nicht genommen, weil zu nah oder schon getestet: Würzfleisch, Toast Hawaii, Eierlikörkuchen, Eiersalat, Königsberger Klopse, Ofen-Berliner, Schoko-Weihnachtsmann,
#   Kartoffelsalat- und Plätzchen-Reste, Fladenbrot aus 2 Zutaten, Pizzabrötchen, Buchteln (erst ab 1.1.), Kaiserschmarrn vom Blech (erst ab 1.1.), Imbiss-Aufläufe.
# In den Sprechertexten steht nirgends „Skyr“ (die Stimme spricht es wie „Skier“) und nicht „Erythrit“ (dafür „Süße“). „wie früher“ nur zusammen mit „nur in leicht“.
# Nährwerte über die gemeinsame Tabelle (NUT), dazu zwei Lebensmittel nur hier (je 100 g).
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
for k,v in {'joghurt':(50,4,5,1.5),'lebkuchen':(390,6,62,12)}.items(): NUT.setdefault(k,v)
R={}
R['SpinatFetaPuffs']=dict(key='SpinatFetaPuffs',titel='Spinat-Feta-Puffs aus dem Muffinblech',portion='pro Stück',anzahl=12,vs=190,menge='12 Puffs',
  zutaten=[Z('200 g','körniger Frischkäse','','huettenkaese',200),Z('3 Stück','Eier','','ei',st=3),Z('150 g','Feta light','','feta',150),Z('150 g','Blattspinat (TK, aufgetaut)','','spinat',150),
           Z('60 g','Dinkelmehl','','dinkelmehl',60),Z('1 TL','Backpulver','','backpulver',0),Z('50 g','Reibekäse light','','reibekaese',50),Z('1 TL','Öl (für das Blech)','','oel',5)],
  ex=['1 Knoblauchzehe','Salz, Pfeffer, Muskat'],exnut=[],
  intro='Die Käse-Puffs bekommen Verstärkung: Diese hier sind mit Spinat und Feta gemacht, außen goldbraun und innen luftig. Alles kommt in eine Schüssel, wird verrührt und im Muffinblech gebacken. Auf dem Silvester-Buffet schmecken sie warm und kalt: {k} kcal und {p} g Eiweiß pro Stück statt 190 für eine kleine Blätterteigtasche mit Spinat und Feta!',
  schritte=['Den Ofen auf 180 °C Umluft vorheizen und 12 Mulden eines Muffinblechs mit dem Öl einfetten. Den aufgetauten Spinat kräftig ausdrücken und grob hacken.',
            'Körnigen Frischkäse, Eier, Mehl, Backpulver und den gepressten Knoblauch verrühren. Spinat, zerbröselten Feta und die Hälfte vom Reibekäse unterheben, mit Salz, Pfeffer und Muskat würzen.',
            'Die Masse auf die 12 Mulden verteilen und den restlichen Käse darüberstreuen.',
            '20–22 Minuten backen, bis die Puffs aufgegangen und goldbraun sind. 5 Minuten im Blech abkühlen lassen, dann lösen sie sich leicht.'],
  schluss='',hook='Spinat-Feta-Puffs fürs Silvester-Buffet 🧀',frage='Spinat: mit Knoblauch oder ohne?',igtags='#spinat #feta #fingerfood #silvester #fitmitkev',
  oben=['Spinat-Feta-Puffs?','Fürs Silvester-Buffet!'],
  sprecher='Spinat-Feta-Puffs fürs Silvester-Buffet. Spinat, Feta, körnigen Frischkäse, Eier und etwas Mehl verrühren, ab ins Muffinblech und goldbraun backen. Ein Puff hat nur {k} Kalorien.')
R['Glueckspilze']=dict(key='Glueckspilze',titel='Glückspilze fürs Silvester-Buffet',portion='pro Stück',anzahl=6,vs=130,menge='6 Glückspilze',
  zutaten=[Z('6 Stück','Eier','','ei',st=6),Z('3 Stück','kleine Tomaten','','tomate',240),Z('30 g','Frischkäse light','','frischkaese',30)],
  ex=['1 Kästchen Kresse oder etwas Petersilie (als Wiese)','Salz'],exnut=[],
  intro='Der Glückspilz gehört zu Silvester wie das Kleeblatt und das Schweinchen. Diese hier sind in zehn Minuten gebaut und der Hingucker auf jedem Buffet: ein hart gekochtes Ei als Stiel, eine halbe Tomate als Hut und weiße Tupfen aus Frischkäse statt aus Mayonnaise. {k} kcal und {p} g Eiweiß pro Glückspilz statt 130 mit Mayonnaise!',
  schritte=['Die Eier in 10 Minuten hart kochen, abschrecken und pellen. Von jedem Ei unten eine dünne Scheibe abschneiden, damit es gerade steht.',
            'Die Tomaten halbieren und die Kerne mit einem Teelöffel herauslösen.',
            'Die Kresse oder Petersilie als Wiese auf einer Platte verteilen, die Eier daraufstellen, leicht salzen und je eine Tomatenhälfte als Hut aufsetzen.',
            'Den Frischkäse glatt rühren und mit einem Zahnstocher kleine weiße Tupfen auf die Hüte setzen.'],
  schluss='',hook='Glückspilze fürs Silvester-Buffet 🍄',frage='Tupfen: aus Frischkäse oder aus Mayo?',igtags='#glückspilz #silvester #partybuffet #fingerfood #fitmitkev',
  oben=['Glück fürs neue Jahr?','Glückspilze fürs Buffet!'],
  sprecher='Glückspilze fürs Silvester-Buffet. Eier hart kochen, unten gerade schneiden, eine halbe Tomate als Hut darauf und Tupfen aus Frischkäse. Ein Glückspilz hat nur {k} Kalorien.')
R['WrapRoellchen']=dict(key='WrapRoellchen',titel='Wrap-Röllchen mit Schinken und Frischkäse',portion='pro Röllchen',anzahl=32,vs=55,menge='32 Röllchen',
  zutaten=[Z('4 Stück','Weizen-Tortillas (à 60 g)','','tortilla',240),Z('200 g','Frischkäse light','','frischkaese',200),Z('150 g','Kochschinken (in dünnen Scheiben)','','kochschinken',150),Z('1 Stück','rote Paprika','','paprika_st',st=1)],
  ex=['2 EL Schnittlauch (in Röllchen)','Pfeffer'],exnut=[],
  intro='Wenn es schnell gehen muss, sind Wrap-Röllchen die Rettung: in zehn Minuten fertig, ganz ohne Backen, und auf der Platte sehen sie aus wie vom Partyservice. Frischkäse, Schinken und Paprika auf den Wrap, aufrollen, schneiden, fertig. Eine Stunde kalt gestellt lassen sie sich besonders sauber schneiden: {k} kcal pro Röllchen statt 55 mit Doppelrahm-Frischkäse und Salami!',
  schritte=['Die Paprika sehr fein würfeln. Die Wraps nebeneinanderlegen und bis zum Rand mit dem Frischkäse bestreichen, mit Pfeffer würzen.',
            'Mit dem Schinken belegen, Paprika und Schnittlauch darüberstreuen.',
            'Jeden Wrap so fest wie möglich aufrollen. Wer Zeit hat, wickelt die Rollen in Folie und stellt sie 1 Stunde kalt.',
            'Die Enden abschneiden und jede Rolle mit einem scharfen Messer in 8 Scheiben schneiden.'],
  schluss='',hook='Fingerfood in 10 Minuten: Wrap-Röllchen ohne Backen 🌯',frage='Füllung: mit Schinken oder mit Lachs?',igtags='#wraprollen #fingerfood #silvester #partyrezepte #fitmitkev',
  oben=['Noch kein Fingerfood?','In 10 Minuten fertig!'],
  sprecher='Fingerfood in zehn Minuten, ohne Backen. Wraps mit Frischkäse bestreichen, Schinken und Paprika darauf, aufrollen und in Scheiben schneiden. Ein Röllchen hat nur {k} Kalorien.')
R['Gefluegelsalat']=dict(key='Gefluegelsalat',titel='Geflügelsalat mit Mandarinen in leicht',portion='pro Portion',anzahl=4,vs=480,menge='4 Portionen',
  zutaten=[Z('400 g','Hähnchenbrust','','haehnchen',400),Z('1 kleine Dose','Mandarinen (175 g abgetropft)','','mandarinen',175),Z('150 g','Ananas in Stücken (Dose, abgetropft)','','ananas',150),
           Z('150 g','Joghurt (1,5 %)','','joghurt',150),Z('100 g','Magerquark','','quark',100),Z('1 TL','Senf','','senf',5),Z('1 TL','Honig','','honig',7),
           Z('20 g','Mandelblättchen','','mandelblaettchen',20),Z('1 TL','Öl','','oel',5)],
  ex=['1 TL Currypulver','1 EL Zitronensaft','Salz, Pfeffer'],exnut=[],
  intro='Geflügelsalat mit Mandarinen stand früher auf jedem Buffet, gleich neben den gefüllten Eiern. In leicht geht er so: saftiges Hähnchen, Mandarinen und Ananas, und statt Mayonnaise eine Creme aus Joghurt, Quark und Curry. Geröstete Mandeln geben den Biss. Am Vortag gemacht schmeckt er noch besser: {k} kcal und {p} g Eiweiß pro Portion statt 480 für die Portion mit Mayonnaise!',
  schritte=['Die Hähnchenbrust salzen und pfeffern und im Öl von jeder Seite 5–6 Minuten braten, bis sie durch ist. Abkühlen lassen und in kleine Würfel schneiden.',
            'Joghurt, Quark, Senf, Honig, Currypulver und Zitronensaft verrühren und mit Salz und Pfeffer abschmecken.',
            'Hähnchen, Mandarinen und Ananas mit der Creme mischen und mindestens 30 Minuten kalt stellen.',
            'Die Mandelblättchen in einer Pfanne ohne Fett goldbraun rösten und kurz vor dem Servieren darüberstreuen.'],
  schluss='',hook='Klassiker in leicht, Teil 1 von 10: Geflügelsalat mit Mandarinen 🍊',frage='Geflügelsalat: mit Mandarinen oder mit Ananas?',igtags='#geflügelsalat #partysalat #silvester #klassiker #fitmitkev',
  oben=['Klassiker in leicht','1 von 10: Geflügelsalat'],
  sprecher='Geflügelsalat wie vom Buffet, nur in leicht. Hähnchen, Mandarinen und Ananas mischen, statt Mayonnaise eine Creme aus Joghurt und Curry. Eine Portion hat nur {k} Kalorien.')
R['Milchnudeln']=dict(key='Milchnudeln',titel='Milchnudeln mit Zimt in leicht',portion='pro Portion',anzahl=2,vs=530,menge='2 Portionen',
  zutaten=[Z('500 ml','Milch (1,5 %)','','milch',500),Z('120 g','Fadennudeln oder kleine Suppennudeln','','nudeln',120),Z('20 g','Erythrit','','erythrit',20),Z('100 g','Apfelmark','','apfelmus',100)],
  ex=['1 TL Zimt','1 TL Vanilleextrakt','1 Prise Salz'],exnut=[],
  intro='Milchnudeln waren das süße Mittagessen unserer Kindheit: kleine Nudeln, in Milch weich gekocht, obendrauf Zimt. Mehr braucht es bis heute nicht. In leicht mit fettarmer Milch und ganz ohne Butter, dazu ein Klecks Apfelmark: {k} kcal und {p} g Eiweiß pro Portion statt 530 mit Vollmilch, Butter und Zucker!',
  schritte=['Die Milch mit einer Prise Salz, der Süße und der Vanille in einem Topf aufkochen.',
            'Die Nudeln einrühren und bei kleiner Hitze 6–8 Minuten köcheln lassen, dabei immer wieder umrühren, damit nichts ansetzt.',
            'Vom Herd nehmen und 2 Minuten ziehen lassen: Die Nudeln saugen die Milch auf und werden cremig.',
            'In tiefe Teller füllen, mit Zimt bestreuen und mit dem Apfelmark servieren.'],
  schluss='',hook='Klassiker in leicht, Teil 2 von 10: Milchnudeln mit Zimt 🥛',frage='Milchnudeln: mit Zimt oder mit Kakao?',igtags='#milchnudeln #kindheit #süßesmittagessen #klassiker #fitmitkev',
  oben=['Klassiker in leicht','2 von 10: Milchnudeln'],
  sprecher='Milchnudeln wie früher, nur in leicht. Milch aufkochen, kleine Nudeln darin weich köcheln, etwas Süße und Vanille dazu, obendrauf Zimt. Eine Portion hat nur {k} Kalorien.')
R['Bauerntopf']=dict(key='Bauerntopf',titel='Bauerntopf mit Hack und Kartoffeln in leicht',portion='pro Portion',anzahl=4,vs=520,menge='4 Portionen',
  zutaten=[Z('400 g','Rinderhack (mager)','','hack',400),Z('600 g','Kartoffeln','','kartoffeln',600),Z('2 Stück','Paprika (rot und gelb)','','paprika_st',st=2),Z('1 Stück','Zwiebel','','zwiebel',st=1),
           Z('2 EL','Tomatenmark','','tomatenmark',30),Z('400 g','stückige Tomaten (Dose)','','tomaten',400),Z('400 ml','Gemüsebrühe','','bruehe',400),Z('1 TL','Öl','','oel',5),Z('4 EL','Saure Sahne','','saure_sahne',60)],
  ex=['1 Knoblauchzehe','2 TL Paprikapulver (edelsüß)','1 TL Majoran','Salz, Pfeffer','etwas Petersilie'],exnut=[],
  intro='Bauerntopf ist Hausmannskost, wie sie sein soll: Hackfleisch, Kartoffeln und Paprika, alles in einem Topf, und am Ende bleibt nur dieser eine Topf zum Abwaschen. In leicht mit magerem Rinderhack und nur einem Teelöffel Öl. Aufgewärmt schmeckt er am nächsten Tag noch besser: {k} kcal und {p} g Eiweiß pro Portion statt 520 mit gemischtem Hack und Schmand!',
  schritte=['Kartoffeln schälen und in kleine Würfel schneiden, Paprika und Zwiebel würfeln, den Knoblauch fein hacken.',
            'Das Öl in einem großen Topf erhitzen und das Hackfleisch darin krümelig und braun braten. Zwiebel, Knoblauch und Tomatenmark 2 Minuten mitbraten.',
            'Kartoffeln, Paprika, Tomaten und Brühe dazugeben, mit Paprikapulver, Majoran, Salz und Pfeffer würzen und zugedeckt 20 Minuten köcheln lassen, bis die Kartoffeln weich sind.',
            'Abschmecken, auf Teller verteilen und mit je einem Löffel Saurer Sahne und Petersilie servieren.'],
  schluss='',hook='Klassiker in leicht, Teil 3 von 10: Bauerntopf mit Hack und Kartoffeln 🥘',frage='Bauerntopf: mit Paprika oder mit Möhren?',igtags='#bauerntopf #hackfleisch #hausmannskost #klassiker #fitmitkev',
  oben=['Klassiker in leicht','3 von 10: Bauerntopf'],
  sprecher='Bauerntopf wie früher, nur in leicht. Hackfleisch anbraten, Kartoffeln, Paprika und Tomaten dazu, alles in einem Topf weich köcheln. Eine Portion hat nur {k} Kalorien.')
R['Schinkennudeln']=dict(key='Schinkennudeln',titel='Schinkennudeln aus der Pfanne in leicht',portion='pro Portion',anzahl=3,vs=700,menge='3 Portionen',
  zutaten=[Z('210 g','Nudeln (z. B. Spirelli)','','nudeln',210),Z('200 g','Kochschinken (gewürfelt)','','kochschinken',200),Z('4 Stück','Eier','','ei',st=4),Z('1 Stück','Zwiebel','','zwiebel',st=1),
           Z('1 TL','Öl','','oel',5),Z('50 ml','Milch (1,5 %)','','milch',50)],
  ex=['2 EL Schnittlauch (in Röllchen)','1 TL Paprikapulver (edelsüß)','Salz, Pfeffer, Muskat'],exnut=[],
  intro='Schinkennudeln gab es immer dann, wenn vom Vortag Nudeln übrig waren: mit Schinken und Zwiebeln in die Pfanne, Eier darüber, fertig. Genau so mache ich sie heute noch, nur mit einem Teelöffel Öl statt Butter und Speck. Unten werden die Nudeln knusprig, oben bleibt das Ei saftig: {k} kcal und {p} g Eiweiß pro Portion statt 700 aus der Pfanne mit Butter und Speck!',
  schritte=['Die Nudeln nach Packungsangabe bissfest kochen und abgießen. Nudeln vom Vortag gehen genauso gut.',
            'Die Zwiebel würfeln. Das Öl in einer großen beschichteten Pfanne erhitzen und Zwiebel und Schinken darin 3 Minuten anbraten.',
            'Die Nudeln dazugeben, mit dem Paprikapulver bestäuben und 4–5 Minuten braten, bis sie am Boden leicht knusprig werden.',
            'Eier mit Milch, Salz, Pfeffer und Muskat verquirlen, über die Nudeln gießen und bei mittlerer Hitze stocken lassen, dabei nur ein- bis zweimal wenden. Mit Schnittlauch bestreuen.'],
  schluss='',hook='Klassiker in leicht, Teil 4 von 10: Schinkennudeln aus der Pfanne 🍳',frage='Schinkennudeln: mit Ketchup oder ohne?',igtags='#schinkennudeln #pfannengericht #kindheit #klassiker #fitmitkev',
  oben=['Klassiker in leicht','4 von 10: Schinkennudeln'],
  sprecher='Schinkennudeln wie früher, nur in leicht. Zwiebeln und Schinken anbraten, gekochte Nudeln dazu, Eier darüber und stocken lassen. Eine Portion hat nur {k} Kalorien.')
R['FalscherHase']=dict(key='FalscherHase',titel='Falscher Hase mit Ei in leicht',portion='pro Portion',anzahl=4,vs=520,menge='4 Portionen',
  zutaten=[Z('500 g','Rinderhack (mager)','','hack',500),Z('1 Stück','Brötchen vom Vortag','','broetchen_st',st=1),Z('100 g','Magerquark','','quark',100),Z('4 Stück','Eier (3 davon hart gekocht)','','ei',st=4),
           Z('1 Stück','Zwiebel','','zwiebel',st=1),Z('1 EL','Senf','','senf',15),Z('1 EL','Tomatenmark','','tomatenmark',15),Z('200 ml','Gemüsebrühe','','bruehe',200)],
  ex=['1 TL Paprikapulver','1 TL Majoran','Salz, Pfeffer','etwas Petersilie'],exnut=[],
  intro='Falscher Hase war der Sonntagsbraten, auf den sich alle gefreut haben, vor allem auf die Scheibe mit dem Ei in der Mitte. In leicht mit magerem Rinderhack und Quark statt Speck: Der Braten bleibt saftig und lässt sich sauber schneiden. Was übrig bleibt, schmeckt am nächsten Tag kalt auf Brot: {k} kcal und {p} g Eiweiß pro Portion statt 520 mit gemischtem Hack und Speckmantel!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. 3 Eier in 10 Minuten hart kochen, abschrecken und pellen. Das Brötchen in Wasser einweichen und gut ausdrücken, die Zwiebel fein würfeln.',
            'Hackfleisch, Brötchen, Quark, das rohe Ei, Zwiebel, Senf, Paprikapulver, Majoran, Salz und Pfeffer gründlich verkneten.',
            'Die Hälfte der Masse als längliches Bett in eine Auflaufform legen, die gekochten Eier hintereinander in die Mitte setzen und mit dem Rest zu einem Laib verschließen.',
            'Brühe und Tomatenmark verrühren und angießen. 45–50 Minuten backen, 10 Minuten ruhen lassen und in Scheiben schneiden.'],
  schluss='',hook='Klassiker in leicht, Teil 5 von 10: Falscher Hase mit Ei 🥚',frage='Falscher Hase: mit Ei in der Mitte oder ohne?',igtags='#falscherhase #hackbraten #sonntagsessen #klassiker #fitmitkev',
  oben=['Klassiker in leicht','5 von 10: Falscher Hase'],
  sprecher='Falscher Hase wie früher, nur in leicht. Hackfleisch würzen, gekochte Eier in die Mitte, zum Laib formen und backen. Eine Portion hat nur {k} Kalorien.')
R['Wuerstchengulasch']=dict(key='Wuerstchengulasch',titel='Würstchengulasch mit Nudeln',portion='pro Portion',anzahl=3,vs=680,menge='3 Portionen',
  zutaten=[Z('5 Stück','Wiener Würstchen (250 g)','','wiener',250),Z('180 g','Nudeln (z. B. Hörnchen)','','nudeln',180),Z('2 Stück','rote Paprika','','paprika_st',st=2),Z('1 Stück','Zwiebel','','zwiebel',st=1),
           Z('2 EL','Tomatenmark','','tomatenmark',30),Z('400 g','passierte Tomaten','','tomaten',400),Z('200 ml','Gemüsebrühe','','bruehe',200),Z('1 TL','Öl','','oel',5),Z('2 Stück','Gewürzgurken','','gurken',60)],
  ex=['2 TL Paprikapulver (edelsüß)','Salz, Pfeffer'],exnut=[],
  intro='Von Silvester sind Würstchen übrig? Dann gibt es an Neujahr den Klassiker aus der Schulküche: Würstchengulasch mit Nudeln. Die Würstchen kommen in Scheiben in eine würzige Tomaten-Paprika-Soße, Gewürzgurken geben die kleine Säure. In 20 Minuten steht alles auf dem Tisch: {k} kcal und {p} g Eiweiß pro Portion statt 680 mit Bockwurst und Sahne!',
  schritte=['Die Nudeln nach Packungsangabe kochen. Würstchen in Scheiben schneiden, Paprika und Zwiebel würfeln, die Gewürzgurken klein schneiden.',
            'Das Öl in einer großen Pfanne erhitzen und die Würstchen darin rundherum anbraten. Zwiebel und Paprika dazugeben und 4 Minuten mitbraten.',
            'Tomatenmark und Paprikapulver kurz mitrösten, mit passierten Tomaten und Brühe ablöschen und 8–10 Minuten köcheln lassen.',
            'Die Gewürzgurken unterrühren, mit Salz und Pfeffer abschmecken und mit den Nudeln servieren.'],
  schluss='',hook='Würstchen übrig? Mach Würstchengulasch daraus 🌭',frage='Würstchengulasch: mit Nudeln oder mit Reis?',igtags='#würstchengulasch #resteessen #neujahr #schulküche #fitmitkev',
  oben=['Würstchen übrig?','Mach Gulasch daraus!'],
  sprecher='Würstchen übrig? Mach Gulasch daraus. Zwiebeln und Paprika anbraten, Würstchen in Scheiben dazu, mit Tomaten ablöschen und köcheln. Eine Portion mit Nudeln hat nur {k} Kalorien.')
R['LebkuchenKugeln']=dict(key='LebkuchenKugeln',titel='Lebkuchen-Kugeln aus 3 Zutaten',portion='pro Kugel',anzahl=16,vs=95,menge='16 Kugeln',
  zutaten=[Z('200 g','Lebkuchen mit Schokolade','','lebkuchen',200),Z('100 g','Frischkäse light','','frischkaese',100),Z('20 g','Backkakao (zum Wälzen)','','kakao',20)],
  ex=[],exnut=[],
  intro='Nach den Feiertagen liegen noch Lebkuchen im Schrank, und keiner mag sie mehr sehen? Dann werden daraus kleine Kugeln: Lebkuchen zerbröseln, mit Frischkäse verkneten, rollen und in Kakao wälzen. Kein Backen, drei Zutaten, und im Kühlschrank halten sie sich drei Tage. Passt auf jedes Silvester-Buffet: {k} kcal pro Kugel statt 95 für eine Rumkugel in derselben Größe!',
  schritte=['Die Lebkuchen in Stücke brechen und im Mixer oder mit den Fingern fein zerbröseln. Oblaten können dranbleiben.',
            'Den Frischkäse dazugeben und alles zu einer glatten, formbaren Masse verkneten. Ist sie zu weich, 20 Minuten kalt stellen.',
            'Mit einem Teelöffel 16 Portionen abstechen und zwischen den Handflächen zu Kugeln rollen.',
            'Die Kugeln im Kakao wälzen und bis zum Servieren kalt stellen.'],
  schluss='',hook='Lebkuchen übrig? Mach Kugeln daraus 🍫',frage='Kugeln: in Kakao oder in Kokos gewälzt?',igtags='#lebkuchen #resteverwertung #ohnebacken #silvester #fitmitkev',
  oben=['Lebkuchen übrig?','Mach Kugeln daraus!'],
  sprecher='Lebkuchen übrig? Mach Kugeln daraus. Lebkuchen zerbröseln, mit Frischkäse verkneten, zu Kugeln rollen und in Kakao wälzen, ganz ohne Backen. Eine Kugel hat nur {k} Kalorien.')
# Nummern, Tageshälfte und Anfang (D = Handlung oder Hitze zuerst, F = fertiges Gericht zuerst); REIHE = trägt oben die Zeile „Klassiker in leicht“
NR={'SpinatFetaPuffs':('T151','D'),'Glueckspilze':('T152','F'),'WrapRoellchen':('T153','F'),'Gefluegelsalat':('T154','F'),'Milchnudeln':('T155','F'),
    'Bauerntopf':('T156','D'),'Schinkennudeln':('T157','D'),'FalscherHase':('T158','F'),'Wuerstchengulasch':('T159','D'),'LebkuchenKugeln':('T160','F')}
REIHE=('Gefluegelsalat','Milchnudeln','Bauerntopf','Schinkennudeln','FalscherHase')
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','kein zucker','zugesetzter zucker','xylit','kommentiere','konditor','im glas','höfliche menschen','weihnacht','advent','skyr','erythrit')
out={}
for key,r in R.items():
    A={key:r}; suesse.wahl(A); r=A[key]
    k,p,c,f=macros4(r); lab=r['portion']
    sp=r['sprecher'].format(k=k,p=p)
    assert '!' not in sp and 22<=len(sp.split())<=26, (key,len(sp.split()))
    for w in ('skyr','erythrit'): assert w not in sp.lower(),(key,w)                # die Stimme spricht beide Wörter schlecht
    zut="\n".join(f"• {x['menge']} {x['name']}" for x in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+(f"\n\n{r['schluss']}" if r['schluss'] else ''); zus=suesse.zeile(r,macros4)
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    ig=schutz.beitrag(f"{r['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}")[0:]+f"\n\n{r['igtags']}"
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"))
    low=(ig+fc+' '+r['titel']+' '+sp).lower()
    for w in VERBOTEN[:-2]: assert w not in low,(key,w)
    for w in ('usa','esn','gta'): assert not re.search(rf'\b{w}\b',low),(key,w)    # als ganzes Wort („zusammen“ enthält „usa“, „Blätterteigtasche“ enthält „gta“ nur als Buchstabenfolge)
    assert not re.search(r'wie früher(?!, nur in leicht)',low),(key,'„wie früher“ nur mit „in leicht“')
    assert not re.search(r'wie bei oma(?!, nur in leicht)',low),(key,'„wie bei Oma“ nur mit „in leicht“')
    assert '0' not in re.sub(r'https?://\S+|#\w+','',ig+fc), key
    assert len(ig)<=2200,(key,len(ig)); assert r['vs']>k
    assert r['portion']!='pro Portion' or k<=500, key
    assert 4<=len(r['igtags'].split())<=5 and '#abnehmen' not in r['igtags']
    assert len(r['oben'])==2 and all(len(z)<=24 for z in r['oben']), (key,[len(z) for z in r['oben']])
    out[key]=dict(nr=NR[key][0],anfang=NR[key][1],reihe=key in REIHE,titel=r['titel'],kcal=k,eiweiss=p,kh=c,fett=f,sprecher=sp,ig=ig,fc=fc,vs=r['vs'],portion=lab,hook=r['hook'],frage=r['frage'],igtags=r['igtags'],oben=r['oben'])
if __name__=='__main__':
    json.dump(out,open(T+'testreels/tr3112_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(v['nr'],k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'statt',v['vs'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher'])
