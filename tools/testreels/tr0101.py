# -*- coding: utf-8 -*-
# Test-Reels Fr 1.1.2027 (T161–T170, Instagram fitmitkevclips): Rezepte und Texte für 10 verschiedene neue Gerichte.
# Wie an den Tagen davor: jedes Gericht nur EINMAL, 10 am Tag; zwei kurze Zeilen oben, Stimme, Untertitel; je Gericht EIN Muse-Rohvideo (15 s).
# Mischung nach dem Reel-Plan vom Sa 26.12. (Kevs „Ja go“ 16:44): ab Neujahr Reste-Fragen nach Silvester, dazu Klassiker in neuer Form und Klassiker in leicht.
#   Fünf Reste-Fragen: Raclette-Käse (Käsenudeln), Fondue-Fleisch (Geschnetzeltes), Chips (Knusper-Hähnchen), Raclette-Gemüse (Eier in Tomaten-Paprika-Soße), Camembert (Obatzda).
#   Drei süße: Kaiserschmarrn vom Blech (neue Form), Amerikaner wie vom Bäcker, Mousse au Chocolat aus 3 Zutaten. Zwei herzhafte Klassiker in leicht: Reisfleisch, Maultaschen mit Ei.
# 14-Tage-Prüfung am Sa 26.12. (tools/laeufe.py, alle testreels_*.json, tools/reels07/reels_*.json): keins der zehn Gerichte lief in den 14 Tagen vor dem 1.1. als Bild oder Reel.
#   Varianten von Treffern nach der 10-Tage-Regel: Käsenudeln (Bild 20.12.), Kaiserschmarrn (Bowl-Reel 22.12., Bild 15.12.), Schokomousse (Bild 22.12.), Amerikaner (Bild 15.12.).
#   Nicht genommen, weil zu nah oder schon getestet: Raclette vom Blech (Bild 26.12.), Quetschkartoffeln (Test 27.12.), Schupfnudeln (Kloßteig-Gnocchi-Test 26.12.), Lasagne (Bilder 23. und 25.12.),
#   Flammkuchen (Tests 27. und 28.12., Bild 29.12.), Butter Chicken (Test 24.12.), Paprika-Sahne-Hähnchen (Buch-Bild 21.12.), Spinat mit Ei (auf Sa 2.1. verschoben, sonst drei Ei-Gerichte an einem Tag).
# Zeile oben: Ob die Reihe „Klassiker in leicht, Teil n“ weiterzählt, entscheidet Kev (Frage vom Sa 26.12., 19:10). Bis dahin stehen bei den Klassikern beide Fassungen im Rezept
#   („oben“ ohne Zählung, „oben_reihe“ mit Zählung); REIHE_ZAEHLT schaltet um. Die Zeile wird erst beim Schnitt ins Video gesetzt.
# In den Sprechertexten steht nirgends „Skyr“ (die Stimme spricht es wie „Skier“) und nicht „Erythrit“ (dafür „Süße“). „wie früher“ nur zusammen mit „nur in leicht“.
# Nährwerte über die gemeinsame Tabelle (NUT), dazu vier Lebensmittel nur hier (je 100 g).
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
for k,v in {'joghurt':(50,4,5,1.5),'raclettekaese':(350,23,0.5,28),'chips':(535,6,50,33),'camembert':(300,20,0.5,24)}.items(): NUT.setdefault(k,v)
REIHE_ZAEHLT=True   # Kev Sa 26.12.2026, 20:16: Reihe weiterzählen, im Format „n von 10“ bis 10
R={}
R['RacletteKaesenudeln']=dict(key='RacletteKaesenudeln',titel='Käsenudeln aus Raclette-Käse',portion='pro Portion',anzahl=3,vs=750,menge='3 Portionen',
  zutaten=[Z('210 g','Nudeln (z. B. Makkaroni)','','nudeln',210),Z('120 g','Raclette-Käse (Reste, klein geschnitten)','','raclettekaese',120),Z('2 Stück','Zwiebeln','','zwiebel',st=2),
           Z('150 ml','Milch (1,5 %)','','milch',150),Z('1 TL','Öl','','oel',5)],
  ex=['2 EL Schnittlauch (in Röllchen)','Salz, Pfeffer, Muskat'],exnut=[],
  intro='Vom Raclette ist noch Käse übrig? Dann gibt es an Neujahr Käsenudeln: Der Käse schmilzt in etwas Milch zu einer cremigen Soße, die Nudeln kommen direkt hinein, und obendrauf liegen goldbraune Röstzwiebeln. Mehr braucht es nicht, und in 20 Minuten steht alles auf dem Tisch: {k} kcal und {p} g Eiweiß pro Portion statt 750 für Käsenudeln mit Butter und der doppelten Menge Käse!',
  schritte=['Die Nudeln nach Packungsangabe bissfest kochen und abgießen, dabei eine halbe Tasse Kochwasser auffangen.',
            'Die Zwiebeln in feine Ringe schneiden und im Öl bei mittlerer Hitze 8–10 Minuten goldbraun rösten, leicht salzen.',
            'Die Milch in einem Topf erwärmen, den Käse dazugeben und bei kleiner Hitze unter Rühren schmelzen lassen. Nicht kochen, sonst wird der Käse zäh.',
            'Die Nudeln unterheben und mit Pfeffer und Muskat würzen. Wird es zu dick, einen Schuss Kochwasser dazugeben. Mit Röstzwiebeln und Schnittlauch servieren.'],
  schluss='',hook='Raclette-Käse übrig? Mach Käsenudeln daraus 🧀',frage='Käsenudeln: mit Röstzwiebeln oder ohne?',igtags='#käsenudeln #raclettereste #resteessen #neujahr #fitmitkev',
  oben=['Raclette-Käse übrig?','Mach Käsenudeln daraus!'],
  sprecher='Raclette-Käse übrig? Mach Käsenudeln daraus. Zwiebeln goldbraun rösten, Käse in Milch schmelzen, Nudeln unterheben, Röstzwiebeln obendrauf. Eine Portion hat nur {k} Kalorien.')
R['Geschnetzeltes']=dict(key='Geschnetzeltes',titel='Rahmgeschnetzeltes aus Fondue-Fleisch',portion='pro Portion',anzahl=3,vs=720,menge='3 Portionen',
  zutaten=[Z('400 g','Fondue-Fleisch (Rind, Schwein oder Pute)','','schweinefilet',400),Z('250 g','Champignons','','champignons',250),Z('1 Stück','Zwiebel','','zwiebel',st=1),
           Z('150 g','Kochsahne (15 %)','','kochsahne',150),Z('150 ml','Gemüsebrühe','','bruehe',150),Z('1 TL','Öl','','oel',5),Z('1 TL','Senf','','senf',5),
           Z('1 TL','Speisestärke','','speisestaerke',5),Z('150 g','Reis','','reis',150)],
  ex=['1 TL Paprikapulver (edelsüß)','Salz, Pfeffer','etwas Petersilie'],exnut=[],
  intro='Vom Fondue liegt noch rohes Fleisch im Kühlschrank? Daraus wird in 20 Minuten ein Rahmgeschnetzeltes: Das Fleisch ist schon klein geschnitten, es fehlen nur Champignons, eine Zwiebel und etwas Sahne. Dazu gibt es Reis, und die Soße reicht für alle: {k} kcal und {p} g Eiweiß pro Portion mit Reis statt 720 mit Schlagsahne und Butterspätzle!',
  schritte=['Den Reis nach Packungsangabe kochen. Das Fleisch in Streifen schneiden, die Champignons in Scheiben, die Zwiebel in Würfel.',
            'Das Öl in einer großen Pfanne stark erhitzen und das Fleisch darin in zwei Portionen kurz und scharf anbraten, salzen, pfeffern und herausnehmen.',
            'Champignons und Zwiebel in derselben Pfanne 4–5 Minuten braten, mit Paprikapulver bestäuben und mit der Brühe ablöschen.',
            'Sahne und Senf einrühren, die Stärke mit 2 EL kaltem Wasser anrühren und die Soße damit binden. Das Fleisch wieder hineingeben, 2 Minuten ziehen lassen und mit Petersilie und Reis servieren.'],
  schluss='',hook='Fondue-Fleisch übrig? Mach Geschnetzeltes daraus 🍄',frage='Geschnetzeltes: mit Reis oder mit Spätzle?',igtags='#geschnetzeltes #fonduereste #resteessen #neujahr #fitmitkev',
  oben=['Fondue-Fleisch übrig?','Mach Geschnetzeltes!'],
  sprecher='Fondue-Fleisch übrig? Mach Geschnetzeltes daraus. Fleisch scharf anbraten, Champignons und Zwiebeln dazu, mit Brühe und etwas Sahne ablöschen. Eine Portion mit Reis hat nur {k} Kalorien.')
R['ChipsHaehnchen']=dict(key='ChipsHaehnchen',titel='Knusper-Hähnchen mit Chips-Panade',portion='pro Portion',anzahl=3,vs=560,menge='3 Portionen',
  zutaten=[Z('450 g','Hähnchenbrust','','haehnchen',450),Z('60 g','Kartoffelchips (gesalzen)','','chips',60),Z('1 Stück','Ei','','ei',st=1),Z('30 g','Dinkelmehl','','dinkelmehl',30),
           Z('150 g','Joghurt (1,5 %)','','joghurt',150)],
  ex=['1 TL Paprikapulver (edelsüß)','1 TL Zitronensaft','2 EL Schnittlauch oder Petersilie (für den Dip)','Salz, Pfeffer'],exnut=[],
  intro='Von Silvester ist noch eine halbe Tüte Chips übrig, und sie sind schon etwas weich? Dann werden sie zur Panade: Zerbröselt geben sie dem Hähnchen eine goldbraune Kruste, ganz ohne Fritteuse. Dazu ein schneller Kräuter-Dip aus Joghurt. Das mögen auch Kinder: {k} kcal und {p} g Eiweiß pro Portion mit Dip statt 560 für frittierte Hähnchenstreifen mit Mayonnaise!',
  schritte=['Den Airfryer auf 190 °C vorheizen (Ofen: 200 °C Umluft, Blech mit Backpapier). Die Chips im Beutel mit den Händen fein zerbröseln und in einen tiefen Teller geben.',
            'Das Hähnchen in fingerdicke Streifen schneiden und mit Paprikapulver, Salz und Pfeffer würzen. Vorsicht mit dem Salz, die Chips sind schon gesalzen.',
            'Die Streifen erst im Mehl, dann im verquirlten Ei und zuletzt in den Chips wenden und die Brösel leicht andrücken.',
            'Im Airfryer 10–12 Minuten backen (Ofen: 15–18 Minuten), nach der Hälfte wenden. Joghurt mit Zitronensaft, Kräutern, Salz und Pfeffer verrühren und dazu reichen.'],
  schluss='',hook='Chips übrig? Panier dein Hähnchen damit 🍗',frage='Knusper-Hähnchen: aus dem Airfryer oder aus dem Ofen?',igtags='#knusperhähnchen #chips #airfryer #resteessen #fitmitkev',
  oben=['Chips übrig?','Panier dein Hähnchen!'],
  sprecher='Chips übrig? Mach daraus eine Panade. Chips zerbröseln, Hähnchenstreifen in Mehl, Ei und Chips wenden, im Airfryer goldbraun backen. Eine Portion hat nur {k} Kalorien.')
R['Shakshuka']=dict(key='Shakshuka',titel='Eier in Tomaten-Paprika-Soße (Shakshuka)',portion='pro Portion',anzahl=2,vs=600,menge='2 Portionen',
  zutaten=[Z('4 Stück','Eier','','ei',st=4),Z('150 g','Paprika (vom Raclette, in Streifen)','','paprika',150),Z('100 g','Champignons (vom Raclette)','','champignons',100),Z('50 g','Mais','','mais',50),
           Z('400 g','stückige Tomaten (Dose)','','tomaten',400),Z('1 Stück','Zwiebel','','zwiebel',st=1),Z('1 TL','Öl','','oel',5),Z('60 g','Baguette vom Vortag','','broetchen',60)],
  ex=['1 Knoblauchzehe','1 TL Paprikapulver (edelsüß)','½ TL Kreuzkümmel (wer mag)','Salz, Pfeffer','etwas Petersilie'],exnut=[],
  intro='Vom Raclette sind noch Paprika, Pilze und Mais übrig? Dann kommt alles in eine Pfanne: Gemüse anbraten, Tomaten dazu, Eier hineinschlagen. In Nordafrika heißt das Shakshuka, bei uns ist es einfach das beste Katerfrühstück an Neujahr. Das Baguette vom Vortag tunkt die Soße auf: {k} kcal und {p} g Eiweiß pro Portion mit Brot statt 600 im Café mit viel Öl, Feta und Fladenbrot!',
  schritte=['Zwiebel und Knoblauch fein würfeln, das Gemüse in kleine Stücke schneiden.',
            'Das Öl in einer Pfanne mit Deckel erhitzen, Zwiebel, Paprika und Pilze 5 Minuten anbraten. Knoblauch, Mais, Paprikapulver und Kreuzkümmel kurz mitrösten.',
            'Die Tomaten dazugeben, salzen, pfeffern und 5 Minuten einköcheln lassen. Mit einem Löffel vier Mulden in die Soße drücken und je ein Ei hineinschlagen.',
            'Den Deckel auflegen und die Eier bei kleiner Hitze 5–6 Minuten stocken lassen: Das Eiweiß soll fest sein, das Eigelb noch weich. Mit Petersilie bestreuen und mit dem Baguette servieren.'],
  schluss='',hook='Raclette-Gemüse übrig? Schlag Eier rein 🍳',frage='Eigelb: weich oder durch?',igtags='#shakshuka #raclettereste #katerfrühstück #neujahr #fitmitkev',
  oben=['Raclette-Gemüse übrig?','Schlag Eier rein!'],
  sprecher='Raclette-Gemüse übrig? Mach daraus ein Pfannengericht mit Ei. Gemüse anbraten, stückige Tomaten dazu, Mulden formen, Eier hineinschlagen und stocken lassen. Eine Portion hat nur {k} Kalorien.')
R['KaiserschmarrnBlech']=dict(key='KaiserschmarrnBlech',titel='Kaiserschmarrn vom Blech',portion='pro Portion',anzahl=4,vs=650,menge='4 Portionen, Backblech 30 × 40 cm',
  zutaten=[Z('200 g','Dinkelmehl','','dinkelmehl',200),Z('300 g','Skyr','','skyr',300),Z('4 Stück','Eier','','ei',st=4),Z('200 ml','Milch (1,5 %)','','milch',200),Z('50 g','Erythrit','','erythrit',50),
           Z('40 g','Rosinen','','rosinen',40),Z('200 g','Apfelmus','','apfelmus',200),Z('1 TL','Öl (für das Blech)','','oel',5)],
  ex=['1 TL Vanilleextrakt','1 TL Backpulver','1 Prise Salz','1 EL Puder-Erythrit zum Bestäuben'],exnut=[],
  intro='Kaiserschmarrn für alle auf einmal: Der Teig kommt aufs Blech statt in die Pfanne, geht im Ofen luftig auf und wird danach einfach in Stücke gezupft. Niemand steht am Herd und wendet, und alle essen gleichzeitig. Mit Apfelmus und einem Hauch Puder-Süße: {k} kcal und {p} g Eiweiß pro Portion statt 650 für den Schmarrn aus der Pfanne mit Butter und Zucker!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen, ein Backblech mit Backpapier belegen und das Papier mit dem Öl bestreichen.',
            'Die Eier trennen. Eigelb mit Skyr, Milch, Süße, Vanille und Salz verrühren, Mehl und Backpulver kurz unterrühren. Das Eiweiß steif schlagen und locker unterheben.',
            'Den Teig auf dem Blech glatt streichen, die Rosinen darüberstreuen und 15–18 Minuten backen, bis die Oberfläche goldbraun ist.',
            'Mit zwei Gabeln in grobe Stücke zupfen, mit Puder-Erythrit bestäuben und mit dem Apfelmus servieren.'],
  schluss='',hook='Kaiserschmarrn für alle? Ab aufs Blech 😍',frage='Kaiserschmarrn: mit Rosinen oder ohne?',igtags='#kaiserschmarrn #vomblech #süßeshauptgericht #klassiker #fitmitkev',
  oben=['Kaiserschmarrn für alle?','Ab aufs Blech!'],
  sprecher='Kaiserschmarrn für alle auf einmal. Teig aufs Blech streichen, Rosinen darüber, goldbraun backen und in Stücke zupfen, dazu Apfelmus. Eine Portion hat nur {k} Kalorien.')
R['Amerikaner']=dict(key='Amerikaner',titel='Amerikaner wie vom Bäcker in leicht',portion='pro Stück',anzahl=12,vs=290,menge='12 Stück',
  zutaten=[Z('250 g','Magerquark','','quark',250),Z('2 Stück','Eier','','ei',st=2),Z('80 g','Erythrit','','erythrit',80),Z('1 Päckchen','Vanillepudding-Pulver','','puddingpulver',37),
           Z('250 g','Dinkelmehl','','dinkelmehl',250),Z('50 ml','Milch (1,5 %)','','milch',50),Z('40 g','Zartbitterschokolade','','schokolade',40),Z('30 ml','neutrales Öl','','oel',30)],
  ex=['1 Päckchen Backpulver','40 g Puder-Erythrit und 1–2 EL Wasser (für den hellen Guss)'],exnut=[],
  intro='Amerikaner vom Bäcker: weich, rund und obendrauf halb hell, halb dunkel. Genau so, nur leichter, gehen sie zu Hause: Der Teig wird mit Quark statt Butter gerührt und bleibt trotzdem saftig. Wer mag, macht nur den dunklen Guss. In 30 Minuten sind 12 Stück fertig: {k} kcal und {p} g Eiweiß pro Stück statt 290 beim Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und zwei Bleche mit Backpapier belegen.',
            'Quark, Eier, Süße, Öl und Milch glatt rühren. Mehl, Puddingpulver und Backpulver mischen und kurz unterrühren.',
            'Mit zwei Esslöffeln 12 Häufchen mit Abstand auf die Bleche setzen und 15–18 Minuten backen, bis sie hell goldgelb sind. Abkühlen lassen.',
            'Die flache Unterseite verzieren: Puder-Erythrit mit Wasser zu einem dicken Guss rühren und eine Hälfte bestreichen, die Schokolade schmelzen und die andere Hälfte damit bestreichen.'],
  schluss='',hook='Amerikaner wie vom Bäcker, nur in leicht 🍪',hook_reihe='Klassiker in leicht, Teil 6 von 10: Amerikaner wie vom Bäcker 🍪',frage='Amerikaner: lieber die helle oder die dunkle Seite?',igtags='#amerikaner #bäckerklassiker #kindheit #backen #fitmitkev',
  oben=['Amerikaner vom Bäcker?','Geht auch in leicht!'],oben_reihe=['Klassiker in leicht','6 von 10: Amerikaner'],
  sprecher='Amerikaner wie vom Bäcker, nur in leicht. Teig mit Quark statt Butter, Häufchen backen, halb hell und halb dunkel glasieren. Ein Stück hat nur {k} Kalorien.')
R['SchokoMousse']=dict(key='SchokoMousse',titel='Mousse au Chocolat aus 3 Zutaten',portion='pro Schälchen',anzahl=4,vs=380,menge='4 Schälchen',
  zutaten=[Z('100 g','Zartbitterschokolade','','schokolade',100),Z('400 g','Magerquark oder Skyr','','quark',400),Z('30 g','Erythrit','','erythrit',30)],
  ex=[],exnut=[],
  intro='Mousse au Chocolat aus nur drei Zutaten, ganz ohne Sahne und ohne rohes Ei: geschmolzene Zartbitterschokolade, Quark und etwas Süße, zwei Minuten luftig aufgeschlagen. Nach einer Stunde im Kühlschrank ist sie fest und cremig. Das Dessert für alle, die an Neujahr nicht mehr lange in der Küche stehen wollen: {k} kcal und {p} g Eiweiß pro Schälchen statt 380 mit Sahne und Ei!',
  schritte=['Die Schokolade in Stücke brechen und über dem Wasserbad oder in der Mikrowelle langsam schmelzen. 5 Minuten abkühlen lassen, sie soll noch flüssig sein.',
            'Quark und Süße mit dem Handmixer 2 Minuten auf höchster Stufe aufschlagen, bis die Masse luftig ist. Der Quark sollte Zimmertemperatur haben, sonst wird die Schokolade sofort fest.',
            'Die Schokolade in dünnem Strahl dazugeben und dabei weiterrühren, bis die Mousse gleichmäßig braun ist.',
            'In 4 Schälchen füllen und mindestens 1 Stunde kalt stellen.'],
  schluss='',hook='Mousse au Chocolat aus nur 3 Zutaten 🍫',frage='Mousse: mit Zartbitter oder mit Vollmilch?',igtags='#mousseauchocolat #schokomousse #3zutaten #dessert #fitmitkev',
  oben=['Mousse au Chocolat?','Aus nur 3 Zutaten!'],
  sprecher='Mousse au Chocolat aus drei Zutaten. Zartbitterschokolade schmelzen, Quark mit etwas Süße luftig aufschlagen, die Schokolade einrühren und kalt stellen. Ein Schälchen hat nur {k} Kalorien.')
R['Reisfleisch']=dict(key='Reisfleisch',titel='Serbisches Reisfleisch in leicht',portion='pro Portion',anzahl=4,vs=560,menge='4 Portionen',
  zutaten=[Z('400 g','Schweinefilet oder Putenbrust','','schweinefilet',400),Z('200 g','Reis','','reis',200),Z('2 Stück','Paprika (rot und gelb)','','paprika_st',st=2),Z('1 Stück','Zwiebel','','zwiebel',st=1),
           Z('2 EL','Tomatenmark','','tomatenmark',30),Z('400 g','stückige Tomaten (Dose)','','tomaten',400),Z('500 ml','Gemüsebrühe','','bruehe',500),Z('2 EL','Ajvar (mild)','','ajvar',40),Z('1 TL','Öl','','oel',5)],
  ex=['1 Knoblauchzehe','2 TL Paprikapulver (edelsüß)','Salz, Pfeffer','etwas Petersilie'],exnut=[],
  intro='Serbisches Reisfleisch kennt jeder, der in den Siebzigern und Achtzigern groß geworden ist: Fleisch, Paprika und Reis, alles aus einem Topf und schön rot von Tomaten und Paprikapulver. In leicht mit magerem Fleisch und nur einem Teelöffel Öl. Der Reis gart direkt in der Soße mit und nimmt den ganzen Geschmack auf: {k} kcal und {p} g Eiweiß pro Portion statt 560 mit Schweinenacken und viel Öl!',
  schritte=['Das Fleisch in kleine Würfel schneiden, Paprika und Zwiebel würfeln, den Knoblauch fein hacken.',
            'Das Öl in einem großen Topf erhitzen und das Fleisch darin rundherum anbraten. Zwiebel, Knoblauch und Paprika 3 Minuten mitbraten, Tomatenmark und Paprikapulver kurz mitrösten.',
            'Reis, Tomaten, Ajvar und Brühe dazugeben, salzen, pfeffern und einmal aufkochen.',
            'Zugedeckt bei kleiner Hitze 18–20 Minuten garen, bis der Reis weich ist und die Flüssigkeit aufgesogen hat. Zwischendurch einmal umrühren und mit Petersilie servieren.'],
  schluss='',hook='Serbisches Reisfleisch wie früher, nur in leicht 🍚',hook_reihe='Klassiker in leicht, Teil 7 von 10: Serbisches Reisfleisch 🍚',frage='Reisfleisch: mit Ajvar oder ohne?',igtags='#reisfleisch #eintopfgericht #kindheit #klassiker #fitmitkev',
  oben=['Reisfleisch wie früher?','Nur in leicht!'],oben_reihe=['Klassiker in leicht','7 von 10: Reisfleisch'],
  sprecher='Reisfleisch wie früher, nur in leicht. Fleisch anbraten, Paprika, Tomaten und Reis dazu, mit Brühe aufgießen und garen. Eine Portion hat nur {k} Kalorien.')
R['MaultaschenPfanne']=dict(key='MaultaschenPfanne',titel='Geröstete Maultaschen mit Ei in leicht',portion='pro Portion',anzahl=2,vs=640,menge='2 Portionen',
  zutaten=[Z('300 g','Maultaschen (Kühlregal)','','maultaschen',300),Z('2 Stück','Eier','','ei',st=2),Z('2 Stück','Zwiebeln','','zwiebel',st=2),Z('1 TL','Öl','','oel',5)],
  ex=['2 EL Schnittlauch (in Röllchen)','Salz, Pfeffer, Muskat'],exnut=[],
  intro='Geröstete Maultaschen mit Ei sind schwäbische Hausmannskost und in zehn Minuten fertig: Maultaschen in Streifen schneiden, mit Zwiebeln goldbraun rösten, Ei darüber, fertig. In leicht mit einem Teelöffel Öl statt Butterschmalz. Dazu passt ein grüner Salat: {k} kcal und {p} g Eiweiß pro Portion statt 640 mit Butterschmalz und Speck!',
  schritte=['Die Maultaschen in fingerdicke Streifen schneiden, die Zwiebeln in feine Ringe.',
            'Das Öl in einer großen beschichteten Pfanne erhitzen und die Zwiebeln darin 4–5 Minuten goldbraun braten.',
            'Die Maultaschen dazugeben und 5–6 Minuten rösten, bis sie an den Rändern knusprig sind. Nur selten wenden.',
            'Die Eier mit Salz, Pfeffer und Muskat verquirlen, über die Maultaschen gießen und bei mittlerer Hitze stocken lassen. Mit Schnittlauch bestreuen.'],
  schluss='',hook='Geröstete Maultaschen mit Ei wie früher, nur in leicht 🍳',hook_reihe='Klassiker in leicht, Teil 8 von 10: Geröstete Maultaschen mit Ei 🍳',frage='Maultaschen: geröstet oder in der Brühe?',igtags='#maultaschen #schwäbisch #pfannengericht #klassiker #fitmitkev',
  oben=['Maultaschen wie früher?','Nur in leicht!'],oben_reihe=['Klassiker in leicht','8 von 10: Maultaschen'],
  sprecher='Maultaschen wie früher, nur in leicht. In Streifen schneiden, mit Zwiebeln goldbraun rösten, Eier darüber und stocken lassen, Schnittlauch obendrauf. Eine Portion hat nur {k} Kalorien.')
R['Obatzda']=dict(key='Obatzda',titel='Obatzda aus Camembert-Resten',portion='pro Portion',anzahl=8,vs=190,menge='8 Portionen',
  zutaten=[Z('200 g','Camembert (Rest von der Käseplatte)','','camembert',200),Z('150 g','Frischkäse light','','frischkaese',150),Z('1 Stück','kleine rote Zwiebel','','zwiebel',st=1)],
  ex=['1 TL Paprikapulver (edelsüß)','½ TL Kümmel (gemahlen, wer mag)','2 EL Schnittlauch (in Röllchen)','Salz, Pfeffer','dazu: Brezeln, Brot oder Radieschen'],exnut=[],
  intro='Von der Käseplatte ist noch Camembert übrig, und er wird langsam weich? Genau so muss er für Obatzda sein: mit der Gabel zerdrücken, Frischkäse, Zwiebel und Paprikapulver dazu, fertig ist der bayerische Brotaufstrich. In leicht mit Frischkäse statt Butter. Schmeckt auf Brot, auf Brezeln und zu Radieschen: {k} kcal und {p} g Eiweiß pro Portion statt 190 mit Butter!',
  schritte=['Den Camembert 30 Minuten vorher aus dem Kühlschrank nehmen. Die Zwiebel halbieren: eine Hälfte sehr fein würfeln, die andere in dünne Ringe schneiden.',
            'Den Camembert in Stücke schneiden und in einer Schüssel mit der Gabel grob zerdrücken.',
            'Frischkäse, Zwiebelwürfel, Paprikapulver und Kümmel unterrühren und mit Salz und Pfeffer abschmecken.',
            'Mit Zwiebelringen und Schnittlauch bestreuen. Im Kühlschrank hält sich der Obatzda zwei Tage.'],
  schluss='',hook='Camembert übrig? Mach Obatzda daraus 🧀',frage='Obatzda: mit Kümmel oder ohne?',igtags='#obatzda #käsereste #brotaufstrich #resteverwertung #fitmitkev',
  oben=['Camembert übrig?','Mach Obatzda daraus!'],
  sprecher='Camembert übrig? Mach Obatzda daraus. Käse mit der Gabel zerdrücken, Frischkäse, Zwiebel und Paprikapulver unterrühren, Schnittlauch obendrauf. Eine Portion hat nur {k} Kalorien.')
# Nummern und Anfang (D = Handlung oder Hitze zuerst, F = fertiges Gericht zuerst); REIHE = Klassiker, die bei fortgesetzter Zählung oben „Klassiker in leicht“ tragen
NR={'RacletteKaesenudeln':('T161','D'),'Geschnetzeltes':('T162','D'),'ChipsHaehnchen':('T163','D'),'Shakshuka':('T164','D'),'KaiserschmarrnBlech':('T165','D'),
    'Amerikaner':('T166','F'),'SchokoMousse':('T167','F'),'Reisfleisch':('T168','F'),'MaultaschenPfanne':('T169','F'),'Obatzda':('T170','F')}
REIHE=('Amerikaner','Reisfleisch','MaultaschenPfanne')
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','kein zucker','zugesetzter zucker','xylit','kommentiere','konditor','im glas','höfliche menschen','weihnacht','advent','skyr','erythrit')
out={}
for key,r in R.items():
    A={key:r}; suesse.wahl(A); r=A[key]
    k,p,c,f=macros4(r); lab=r['portion']
    sp=r['sprecher'].format(k=k,p=p)
    assert '!' not in sp and 22<=len(sp.split())<=26, (key,len(sp.split()))
    for w in ('skyr','erythrit'): assert w not in sp.lower(),(key,w)                # die Stimme spricht beide Wörter schlecht
    reihe=REIHE_ZAEHLT and key in REIHE
    oben=r['oben_reihe'] if reihe else r['oben']; hook=r.get('hook_reihe',r['hook']) if reihe else r['hook']
    zut="\n".join(f"• {x['menge']} {x['name']}" for x in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+(f"\n\n{r['schluss']}" if r['schluss'] else ''); zus=suesse.zeile(r,macros4)
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    ig=schutz.beitrag(f"{hook} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}")[0:]+f"\n\n{r['igtags']}"
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"))
    low=(ig+fc+' '+r['titel']+' '+sp+' '+' '.join(r['oben']+r.get('oben_reihe',[]))+' '+r.get('hook_reihe','')).lower()
    for w in VERBOTEN[:-2]: assert w not in low,(key,w)
    for w in ('usa','esn','gta'): assert not re.search(rf'\b{w}\b',low),(key,w)    # als ganzes Wort
    assert not re.search(r'wie früher(?!(, nur in leicht|\? nur in leicht))',low),(key,'„wie früher“ nur mit „in leicht“')
    assert not re.search(r'wie bei oma(?!, nur in leicht)',low),(key,'„wie bei Oma“ nur mit „in leicht“')
    assert '0' not in re.sub(r'https?://\S+|#\w+','',ig+fc), key
    assert len(ig)<=2200,(key,len(ig)); assert r['vs']>k
    assert r['portion']!='pro Portion' or k<=500, key
    assert 4<=len(r['igtags'].split())<=5 and '#abnehmen' not in r['igtags']
    for o in (r['oben'],r.get('oben_reihe',r['oben'])): assert len(o)==2 and all(len(z)<=24 for z in o), (key,[len(z) for z in o])
    out[key]=dict(nr=NR[key][0],anfang=NR[key][1],reihe=reihe,titel=r['titel'],kcal=k,eiweiss=p,kh=c,fett=f,sprecher=sp,ig=ig,fc=fc,vs=r['vs'],portion=lab,hook=hook,frage=r['frage'],igtags=r['igtags'],oben=oben)
if __name__=='__main__':
    json.dump(out,open(T+'testreels/tr0101_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(v['nr'],k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'statt',v['vs'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher'])
