# -*- coding: utf-8 -*-
# N21 – Nischenseiten Do 17.12.2026. Kev 4.12., 10:22: „Heißluftheld und Omas Kochtopf 1 Bild am Tag“ → Kuchenherz 2 Bilder (12:00, 20:00) + Reel 18:45,
# Heißluftheld und Omas Kochtopf je 1 Bild um 12:00.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos: Hugging Face Inference (Qwen-Image) über Kevs HF-Guthaben
# (Kev 30.11.: „Mit Huggingface guthaben“), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N16 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-17']
SEITEN={'KH':dict(name='Kuchenherz',blog='7766090',tag='#kuchenherz'),'HH':dict(name='Heißluftheld',blog='7766068',tag='#heißluftheld'),'OK':dict(name='Omas Kochtopf',blog='7766077',tag='#omaskochtopf')}
R=[]
def P(seite,tag,slot,key,name,ptitel,herz,zl,ex,aus,zeit,intro,schritte,frage,tags,prompt):
    R.append(dict(seite=seite,tag=tag,slot=slot,key=key,name=name,ptitel=ptitel,herz=herz,zl=zl,ex=ex,aus=aus,zeit=zeit,intro=intro,schritte=schritte,frage=frage,tags=tags,prompt=prompt,stil='zettel'))
def H(tag,slot,key,name,hook,titel,zutaten,ex,aus,zeit,intro,schritte,frage,tags,prompt):
    R.append(dict(seite='HH',tag=tag,slot=slot,key=key,name=name,hook=hook,titel=titel,zutaten=zutaten,ex=ex,aus=aus,zeit=zeit,intro=intro,schritte=schritte,frage=frage,tags=tags,prompt=prompt,stil='board'))
PZ=(" Homemade, on a rustic dark brown wooden table with a beige linen cloth with a thin red stripe and a few fir branches, cozy German Christmas kitchen mood, "
    "warm soft natural light, shallow depth of field, professional food photography, realistic, appetizing, already served, no hands, no people, no text, no labels, no logos. "
    "The food is large and fills the lower 60 percent of the image, seen from a slightly elevated angle; the upper 40 percent of the image is a softly blurred warm brown kitchen background.")
PH=(" The basket is the square pull-out drawer basket of a modern matte black air fryer: the drawer has been pulled out and stands on the table in the lower right, "
    "and the plain unbranded black air fryer itself with its round control dial stands directly behind it and is clearly recognizable; the air fryer has no logo, no brand name and no lettering at all. "
    "Homemade, on a light wooden table, behind it a plain warm beige wall with soft golden bokeh fairy lights out of focus, cozy warm Christmas mood, natural soft warm light, shallow depth of field, "
    "professional food photography, realistic, appetizing, no hands, no people, no text, no logos, the upper third of the image is plain warm beige background with a few bokeh lights.")





# =============================== KUCHENHERZ (Do 17.12.) ===============================
P('KH',0,0,'KHStreusel','Omas Streuselkuchen vom Blech','Streuselkuchen',['Dicke Streusel!','Vom Blech!','Wie bei Oma!'],
 ['500 g Mehl','250 ml Milch','1 Würfel Hefe','80 g Zucker','1 Ei','60 g Butter','+ 300 g Mehl','+ 200 g kalte Butter','+ 150 g Zucker'],
 ['1 Prise Salz','1 Pck. Vanillezucker','1 TL Zimt','Etwas Puderzucker zum Bestäuben'],
 '1 Backblech, ca. 20 Stücke','ca. 1 Stunde 30 Minuten',
 'Omas Streuselkuchen vom Blech: ein lockerer Hefeteig und obendrauf eine richtig dicke Schicht Butterstreusel mit einem Hauch Zimt. Ganz schlicht, ganz klassisch, und am besten mit einer Tasse Kaffee am Nachmittag.',
 ['Die Hefe in der lauwarmen Milch mit 1 TL Zucker auflösen. Mit Mehl, restlichem Zucker, Ei, weicher Butter und Salz zu einem glatten Teig kneten und zugedeckt 45 Minuten gehen lassen.',
  'Für die Streusel die zusätzlichen 300 g Mehl, 150 g Zucker, 200 g kalte Butter, Vanillezucker und Zimt mit den Fingern zu groben Streuseln verkneten.',
  'Den Teig auf einem Blech mit Backpapier ausrollen, die Streusel gleichmäßig darauf verteilen und noch 15 Minuten gehen lassen.',
  'Im vorgeheizten Ofen bei 180 °C Ober-/Unterhitze 25–30 Minuten goldbraun backen, abkühlen lassen, leicht mit Puderzucker bestäuben und in Stücke schneiden.'],
 'Streuselkuchen: pur oder mit einem Klecks Sahne?','#streuselkuchen #blechkuchen #hefekuchen #backen #omasrezepte',
 'A rectangular German Streuselkuchen sheet cake cut into squares on a vintage wooden cutting board: a very thick layer of coarse golden butter crumble on top of a thin fluffy yeast dough base, one square in front on a vintage plate clearly showing the thin pale yeast base and the thick crumble layer from the side, a light dusting of powdered sugar, no fruit, no icing, no cream.'+PZ)
P('KH',0,1,'KHBethmaennchen','Omas Bethmännchen','Bethmännchen',['Aus Frankfurt!','Mit Marzipan!','Wie bei Oma!'],
 ['200 g Marzipan','50 g Puderzucker','50 g Mandelmehl','1 Eiweiß','1 Eigelb','60 g ganze Mandeln','1 EL Mehl'],
 ['1 EL Rosenwasser','1 EL Milch zum Bestreichen'],
 'ca. 25 Stück','ca. 40 Minuten',
 'Omas Bethmännchen, die Frankfurter Marzipan-Plätzchen: kleine Marzipankugeln mit drei halbierten Mandeln an der Seite, goldbraun gebacken. Sie sind innen weich und duften nach Rosenwasser. Gehören bei vielen Familien auf jeden Plätzchenteller.',
 ['Die ganzen Mandeln kurz in kochendes Wasser legen, die Haut abziehen und die Mandeln längs halbieren.',
  'Marzipan, Puderzucker, Mandelmehl (gemahlene Mandeln), Mehl, Eiweiß und Rosenwasser zu einer glatten Masse verkneten. Etwa 25 walnussgroße Kugeln formen.',
  'An jede Kugel drei Mandelhälften mit der Spitze nach oben andrücken und die Kugeln auf ein Blech mit Backpapier setzen.',
  'Eigelb mit Milch verquirlen, die Bethmännchen damit bestreichen und bei 160 °C Ober-/Unterhitze 12–15 Minuten goldbraun backen.'],
 'Bethmännchen: kennst du sie aus Frankfurt?','#bethmännchen #plätzchen #marzipan #weihnachtsbäckerei #omasrezepte',
 'Many small round German Bethmaennchen marzipan cookies on a vintage plate, each a golden brown marzipan ball about 3 cm with three blanched almond halves pressed vertically against its sides pointing upward, shiny egg-washed tops, a few more on baking paper on the cloth in front, no chocolate, no icing, no powdered sugar.'+PZ)

# =============================== OMAS KOCHTOPF (Do 17.12.) ===============================
P('OK',0,0,'OKWirsing','Omas Wirsingeintopf mit Hackfleisch','Wirsingeintopf',['Wärmt so schön!','Aus einem Topf!','Wie bei Oma!'],
 ['1 Kopf Wirsing','500 g Hackfleisch','600 g Kartoffeln','2 Zwiebeln','2 Möhren','1 l Gemüsebrühe','2 EL Öl'],
 ['1 TL Kümmel','1 Prise Muskat','Salz und Pfeffer','Etwas Petersilie'],
 '4 Portionen, großer Topf','ca. 50 Minuten',
 'Omas Wirsingeintopf mit Hackfleisch: Wirsing, Kartoffeln und Möhren in kräftiger Brühe, dazu krümelig gebratenes Hack und eine Prise Kümmel. Ein einfacher Eintopf, der an kalten Tagen von innen wärmt und am nächsten Tag noch besser schmeckt.',
 ['Den Wirsing vierteln, den Strunk herausschneiden und die Blätter in Streifen schneiden. Kartoffeln und Möhren schälen und würfeln, die Zwiebeln hacken.',
  'Das Öl in einem großen Topf erhitzen und das Hackfleisch darin krümelig braun braten. Die Zwiebeln kurz mitbraten.',
  'Kartoffeln, Möhren, Wirsing und Kümmel dazugeben, mit der Brühe auffüllen und zugedeckt 25 Minuten köcheln lassen.',
  'Mit Salz, Pfeffer und Muskat abschmecken und mit gehackter Petersilie servieren.'],
 'Wirsingeintopf: mit Hack oder mit Mettwürstchen?','#wirsingeintopf #eintopf #hausmannskost #winteressen #omasrezepte',
 'A vintage enamel pot and a deep vintage bowl filled with a hearty German savoy cabbage stew: light green ribbons of savoy cabbage, diced potatoes, orange carrot cubes and browned crumbled minced meat in a clear golden broth, sprinkled with chopped parsley, a ladle in the pot, a slice of rustic bread beside the bowl, no sausages, no cream, no tomatoes.'+PZ)

# =============================== HEISSLUFTHELD (Do 17.12.) ===============================
H(0,0,'HHPflaumenSpeck','Pflaumen im Speckmantel aus dem Airfryer','Der Party-Klassiker:',['PFLAUMEN IM','SPECKMANTEL'],
 [Z('20 Stück','Trockenpflaumen (entsteint)','pflaumen'),Z('10 Scheiben','Bacon','speck'),Z('20 Stück','Mandeln','mandeln'),Z('1 TL','Honig','honig'),Z('1 Zweig','Rosmarin','rosmarin')],['Zahnstocher','Etwas Pfeffer'],
 '20 Stück','ca. 20 Minuten',
 'Pflaumen im Speckmantel aus dem Airfryer: süße Trockenpflaumen mit einer Mandel gefüllt, in knusprigen Bacon gewickelt und mit etwas Honig glasiert. Der Fingerfood-Klassiker für Silvester und die Feiertage, in 10 Minuten fertig.',
 ['Die Baconscheiben halbieren. In jede Pflaume eine Mandel stecken.',
  'Jede Pflaume mit einer halben Baconscheibe umwickeln und mit einem Zahnstocher feststecken.',
  'Die Pflaumen nebeneinander in den Korb legen und im Airfryer bei 200 °C 8–10 Minuten knusprig garen.',
  'Mit Honig beträufeln, mit Pfeffer und abgezupften Rosmarinnadeln bestreuen und warm servieren.'],
 'Pflaumen im Speckmantel: Party-Klassiker oder gar nicht deins?','#fingerfood #airfryer #heißluftfritteuse #silvester',
 'A wooden board with about twenty dark prunes wrapped in crispy golden-brown bacon, each held by a wooden toothpick, glossy with a little honey and sprinkled with a few rosemary needles, one cut in half in front showing the dark prune with a whole almond inside, a few more in the air fryer basket behind, no sauce bowls, no bread, no cheese.'+PH)
