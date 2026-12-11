# -*- coding: utf-8 -*-
# N16 – Nischenseiten Sa 12.12.2026. Kev 4.12., 10:22: „Heißluftheld und Omas Kochtopf 1 Bild am Tag“ → Kuchenherz 2 Bilder (12:00, 20:00) + Reel 18:45,
# Heißluftheld und Omas Kochtopf je 1 Bild um 12:00.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos: Hugging Face Inference (Qwen-Image) über Kevs HF-Guthaben
# (Kev 30.11.: „Mit Huggingface guthaben“), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N15 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-12']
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


# =============================== KUCHENHERZ (Sa 12.12.) ===============================
P('KH',0,0,'KHApfelSchmand','Omas Apfel-Schmand-Kuchen vom Blech','Apfel-Schmand-Kuchen',['Schön cremig!','Mit Äpfeln!','Wie bei Oma!'],
 ['250 g Mehl','125 g Butter','200 g Zucker','1 Ei','1 kg Äpfel','400 g Schmand','2 Pck. Pudding','500 ml Milch'],
 ['Pudding: Vanillepuddingpulver','1 TL Backpulver','1 TL Zimt','Puderzucker zum Bestäuben'],
 '1 Backblech (ca. 30 × 40 cm), 20 Stücke','ca. 1 Stunde 15 Minuten + Abkühlzeit',
 'Omas Apfel-Schmand-Kuchen vom Blech: unten ein mürber Boden, darauf saftige Apfelstücke mit Zimt und obendrauf eine dicke, cremige Schmand-Pudding-Schicht. Am besten über Nacht durchziehen lassen, dann lässt er sich schön sauber schneiden.',
 ['Mehl, Backpulver, Butter, 100 g Zucker und das Ei zu einem Mürbeteig verkneten und auf ein gefettetes Backblech drücken.',
  'Die Äpfel schälen, in kleine Stücke schneiden, mit Zimt mischen und auf dem Teig verteilen.',
  'Die Milch mit dem Puddingpulver und 100 g Zucker nach Packungsangabe kochen, etwas abkühlen lassen und den Schmand unterrühren. Die Creme auf den Äpfeln verstreichen.',
  'Bei 175 °C Ober-/Unterhitze 45–50 Minuten backen, ganz auskühlen lassen, mit Puderzucker bestäuben und in 20 Stücke schneiden.'],
 'Apfelkuchen: mit Schmand, mit Streuseln oder gedeckt?','#apfelkuchen #schmandkuchen #blechkuchen #backen #omasrezepte',
 'A rectangular German apple sour cream sheet cake (Apfel-Schmand-Kuchen) on a vintage baking tray, the top a smooth pale cream layer lightly dusted with powdered sugar, cut into neat squares, two squares lying in front on a small vintage plate clearly showing from the side a thin golden shortcrust base, a layer of soft apple pieces with cinnamon and a thick pale creamy custard layer on top, two red apples beside the plate.'+PZ)
P('KH',0,1,'KHHaferPlaetzchen','Omas Haferflocken-Plätzchen','Haferflocken-Plätzchen',['Schön knusprig!','Nur 8 Zutaten!','Wie bei Oma!'],
 ['125 g Butter','100 g Zucker','1 Ei','150 g Haferflocken','100 g Mehl','1 TL Backpulver','1 Pck. Vanillezucker','1 Prise Salz'],
 [],
 'ca. 30 Stück, 2 Backbleche','ca. 30 Minuten',
 'Omas Haferflocken-Plätzchen sind außen knusprig, innen ein bisschen zäh und schmecken nach Butter und Vanille. Sie sind in einer halben Stunde fertig und halten sich in der Blechdose locker zwei Wochen, wenn nicht vorher alle weg sind.',
 ['Die weiche Butter mit Zucker, Vanillezucker und Salz cremig rühren und das Ei unterrühren.',
  'Haferflocken, Mehl und Backpulver mischen und unterrühren.',
  'Mit zwei Teelöffeln walnussgroße Häufchen mit Abstand auf zwei Backbleche mit Backpapier setzen und etwas flach drücken.',
  'Bei 180 °C Ober-/Unterhitze 10–12 Minuten goldbraun backen und auf dem Blech auskühlen lassen.'],
 'Haferflocken-Plätzchen: lieber knusprig oder weich?','#haferflockenplätzchen #plätzchen #weihnachtsbäckerei #backen #omasrezepte',
 'Many round golden brown German oat cookies (Haferflocken-Plätzchen) with visible rolled oats and crisp golden edges, piled on a vintage plate and a few lying on the cloth in front, one cookie broken in half showing the chewy inside, a small bowl of rolled oats beside the plate, no chocolate, no raisins.'+PZ)

# =============================== OMAS KOCHTOPF (Sa 12.12.) ===============================
P('OK',0,0,'OKHackbaellchen','Omas Hackbällchen in Tomatensoße','Hackbällchen',['Kinder lieben es!','In Tomatensoße!','Wie bei Oma!'],
 ['500 g Hackfleisch','1 Ei','1 altes Brötchen','1 Zwiebel','800 ml Passata','400 g Spaghetti','1 Zehe Knoblauch','Salz und Pfeffer'],
 ['1 TL Oregano','2 EL Öl','Geriebener Parmesan und Petersilie zum Servieren'],
 '4 Portionen','ca. 40 Minuten',
 'Omas Hackbällchen in Tomatensoße: kleine saftige Fleischbällchen, erst angebraten und dann in einer dicken Tomatensoße gar gezogen, dazu Spaghetti und ordentlich Parmesan. Das Essen, bei dem früher alle Teller leer waren.',
 ['Das Brötchen einweichen und gut ausdrücken. Die Zwiebel fein würfeln. Hackfleisch, Ei, Brötchen, die Hälfte der Zwiebel, Salz und Pfeffer verkneten und etwa 20 kleine Bällchen formen.',
  'Die Bällchen im Öl in einer großen Pfanne rundherum braun anbraten und herausnehmen.',
  'Restliche Zwiebel und Knoblauch im Bratfett andünsten, die Passata (passierte Tomaten) dazugeben, mit Salz, Pfeffer und Oregano würzen, die Bällchen hineinlegen und zugedeckt 15 Minuten köcheln lassen.',
  'In der Zeit die Spaghetti bissfest kochen. Mit den Hackbällchen und der Soße anrichten und mit Parmesan und Petersilie bestreuen.'],
 'Hackbällchen: mit Spaghetti oder mit Kartoffelpüree?','#hackbällchen #tomatensoße #hausmannskost #spaghetti #omasrezepte',
 'Round brown meatballs simmering in a thick red tomato sauce in a black cast iron pan, a plate in front with spaghetti, several meatballs and tomato sauce sprinkled with grated parmesan and chopped parsley.'+PZ)

# =============================== HEISSLUFTHELD (Sa 12.12.) ===============================
H(0,0,'HHPizzaTanne','Mini-Pizza-Tannenbäume aus dem Airfryer','Fürs Weihnachtsbuffet:',['MINI-PIZZA-','TANNENBÄUME'],
 [Z('2 Rollen','Blätterteig','blaetterteig'),Z('4 EL','Tomatensoße','tomatensauce'),Z('100 g','Mozzarella (gerieben)','mozzarella_light'),Z('60 g','Salami','salami'),Z('1 TL','Oregano','oregano'),Z('1 Stück','Eigelb','eigelb')],['1 EL Milch'],
 '12 Stück','ca. 25 Minuten',
 'Mini-Pizza-Tannenbäume sind der Hingucker auf jedem Weihnachtsbuffet: zwei Lagen Blätterteig mit Tomatensoße, Mozzarella und Salami dazwischen, als kleine Tannenbäume ausgestochen und im Airfryer goldbraun und knusprig gebacken.',
 ['Eine Rolle Blätterteig entrollen, mit Tomatensoße bestreichen, mit Oregano würzen und mit Mozzarella und klein gehackter Salami bestreuen.',
  'Die zweite Rolle darauflegen und leicht andrücken. Mit einem Ausstecher (ca. 8 cm) oder einem Messer 12 kleine Tannenbäume ausschneiden.',
  'Das Eigelb mit der Milch verquirlen und die Tannenbäume damit bestreichen.',
  'In zwei Durchgängen mit Backpapier in den Korb legen und im Airfryer bei 180 °C 8–10 Minuten goldbraun backen.'],
 'Pizza-Tannenbäume: mit Salami oder vegetarisch mit Spinat?','#pizzatannenbaum #airfryer #heißluftfritteuse #weihnachtsbuffet',
 'A white plate with many small golden brown puff pastry Christmas tree shaped snacks (two layers of flaky puff pastry with red tomato sauce, melted mozzarella and small salami pieces visible at the edges, glossy egg-washed tops) in the foreground, one tree broken in half showing the cheesy tomato filling, a few more trees lie inside the black non-stick drawer basket that is pulled out of the air fryer. The food is large and close to the camera. Exactly one air fryer is visible in the whole picture, there is no second appliance anywhere in the background.'+PH)
