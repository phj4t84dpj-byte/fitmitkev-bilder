# -*- coding: utf-8 -*-
# N12 – Nischenseiten Di 8.12.2026. Kev 4.12., 10:22: „Heißluftheld und Omas Kochtopf 1 Bild am Tag“ → Kuchenherz 2 Bilder (12:00, 20:00) + Reel 18:45,
# Heißluftheld und Omas Kochtopf je 1 Bild um 12:00.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos: Hugging Face Inference (Qwen-Image) über Kevs HF-Guthaben
# (Kev 30.11.: „Mit Huggingface guthaben“), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N11 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-08']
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

# =============================== KUCHENHERZ (Di 8.12.) ===============================
P('KH',0,0,'KHApfelstrudel','Omas Apfelstrudel','Apfelstrudel',['Hauchdünner Teig!','Viel Apfel!','Wie bei Oma!'],
 ['1 Rolle Strudelteig','1 kg säuerliche Äpfel','60 g Zucker','50 g Rosinen','50 g gehackte Mandeln','40 g Semmelbrösel','60 g Butter','1 TL Zimt'],
 ['Saft von ½ Zitrone','Puderzucker zum Bestäuben','Dazu: Vanillesoße (wer mag)'],
 '1 Strudel, ca. 8 Stücke','ca. 1 Std.',
 'Ein knuspriger, hauchdünner Teig, darin saftige Zimtäpfel mit Rosinen und Mandeln: Omas Apfelstrudel duftet durchs ganze Haus. Mit fertigem Strudelteig gelingt er ohne Ausziehen und Tischtuch, und warm mit Vanillesoße ist er am allerbesten.',
 ['Die Äpfel schälen, entkernen, in dünne Scheiben schneiden und mit Zitronensaft, Zucker, Zimt, Rosinen und Mandeln mischen.',
  'Die Butter schmelzen, 2 EL davon mit den Semmelbröseln in einer Pfanne goldbraun rösten.',
  'Den Strudelteig auf einem Küchentuch ausbreiten, mit etwas Butter bestreichen, die Brösel auf dem unteren Drittel verteilen und die Äpfel darauf geben. Die Seiten einschlagen und den Strudel mithilfe des Tuchs aufrollen.',
  'Mit der Naht nach unten auf ein Blech mit Backpapier legen, mit der restlichen Butter bestreichen und bei 200 °C Ober-/Unterhitze 35–40 Minuten goldbraun backen. Mit Puderzucker bestäuben.'],
 'Apfelstrudel: mit Vanillesoße oder mit Vanilleeis?','#apfelstrudel #strudel #apfel #backen #omasrezepte',
 'A golden brown flaky German apple strudel dusted with white powdered sugar on a wooden board, two thick slices cut off and lying in front on a small vintage plate, showing many thin crisp pastry layers around a juicy filling of soft apple slices, raisins and chopped almonds, a small jug of vanilla sauce beside the plate.'+PZ)
P('KH',0,1,'KHSpekulatius','Omas Spekulatius','Spekulatius',['Mit echtem Gewürz!','Schön knusprig!','Wie früher!'],
 ['250 g Mehl','125 g Butter (kalt)','100 g brauner Zucker','1 Ei','2 TL Spekulatiusgewürz','50 g gem. Mandeln','½ TL Backpulver','1 Prise Salz'],
 ['Gehobelte Mandeln (wer mag)','Mehl für die Formen'],
 'ca. 40 Stück, 2 Backbleche','ca. 30 Min. + 2 Std. Kühlzeit',
 'Spekulatius riecht nach Advent wie kaum ein anderes Plätzchen: dünn, knusprig und voller Gewürz. Ohne Model geht es auch: Teig dünn ausrollen und mit Ausstechern oder einem Messer in Rechtecke schneiden.',
 ['Mehl, Backpulver, Spekulatiusgewürz, Salz, Zucker und gemahlene Mandeln mischen. Kalte Butter in Stücken und das Ei dazugeben und zügig zu einem glatten Teig kneten. In Folie gewickelt 2 Stunden kalt stellen.',
  'Den Teig auf wenig Mehl 3 mm dünn ausrollen. In bemehlte Spekulatius-Formen drücken oder in Rechtecke schneiden. Wer mag, drückt ein paar gehobelte Mandeln auf die Unterseite.',
  'Auf Bleche mit Backpapier legen und bei 180 °C Ober-/Unterhitze 10–12 Minuten backen, bis die Ränder leicht braun sind.',
  'Auf dem Blech auskühlen lassen, dann werden sie richtig knusprig. In einer Blechdose halten sie wochenlang.'],
 'Spekulatius: lieber pur oder mit Mandeln?','#spekulatius #plätzchen #weihnachtsbäckerei #advent #omasrezepte',
 'Many thin flat rectangular German speculoos cookies (Spekulatius) with a fine embossed relief pattern of windmills and figures, golden brown and crisp, piled and spread on a vintage plate, a few lying on the linen cloth in front, one broken in half showing the thin crisp crumb, a small bowl of flaked almonds beside the plate. No lettering on the cookies.'+PZ)

# =============================== OMAS KOCHTOPF (Di 8.12.) ===============================
P('OK',0,0,'OKSchupfnudeln','Omas Schupfnudeln mit Sauerkraut','Schupfnudeln',['Aus der Pfanne!','Mit Speck!','Wie auf dem Markt!'],
 ['800 g Schupfnudeln','500 g Sauerkraut','150 g Speckwürfel','1 Zwiebel','1 EL Butter','1 TL Paprikapulver','Salz, Pfeffer','Petersilie'],
 [],
 '4 Portionen','ca. 25 Minuten',
 'Schupfnudeln mit Sauerkraut gibt es auf jedem Weihnachtsmarkt, und zu Hause schmecken sie mindestens genauso gut: goldbraun gebraten, mit Speck, Zwiebeln und würzigem Sauerkraut aus einer Pfanne.',
 ['Die Zwiebel in Streifen schneiden. Den Speck in einer großen Pfanne ohne Fett knusprig auslassen, die Zwiebel dazugeben und glasig braten.',
  'Das Sauerkraut gut ausdrücken, in die Pfanne geben und 10 Minuten mitschmoren. Mit Paprikapulver, Salz und Pfeffer würzen und herausnehmen.',
  'Die Butter in der Pfanne schmelzen und die Schupfnudeln darin rundherum 6–8 Minuten goldbraun braten.',
  'Das Sauerkraut wieder dazugeben, alles gut mischen und mit gehackter Petersilie bestreut servieren.'],
 'Schupfnudeln: mit Sauerkraut oder mit Apfelmus und Zimt?','#schupfnudeln #sauerkraut #hausmannskost #weihnachtsmarkt #omasrezepte',
 'A large rustic cast iron pan full of golden brown pan-fried German potato noodles (Schupfnudeln, short finger-shaped dumplings) mixed with sauerkraut, crispy bacon cubes and onion strips, sprinkled with chopped parsley, a wooden spoon resting in the pan, a small plate with a portion in front.'+PZ)

# =============================== HEISSLUFTHELD (Di 8.12.) ===============================
H(0,0,'HHPizzabroetchen','Pizzabrötchen aus dem Airfryer','In 10 Minuten fertig:',['PIZZABRÖTCHEN','AUS DEM AIRFRYER'],
 [Z('4 Stück','Brötchen (vom Vortag)','broetchen_vom_vortag'),Z('150 ml','Tomatensoße','tomatensauce'),Z('100 g','Salami','salami'),Z('1 Stück','Paprika','paprika'),Z('100 g','Reibekäse','reibekaese'),Z('1 TL','Oregano','oregano')],['Salz und Pfeffer'],
 '8 Hälften','ca. 15 Minuten',
 'Pizzabrötchen sind die beste Resteverwertung für Brötchen vom Vortag: aufschneiden, belegen, ab in den Airfryer. In 10 Minuten sind sie knusprig, und jeder belegt seine Hälfte, wie er mag.',
 ['Die Brötchen halbieren. Die Paprika fein würfeln, die Salami in Streifen schneiden.',
  'Die Brötchenhälften mit Tomatensoße bestreichen, mit Salami und Paprika belegen, mit Oregano, Salz und Pfeffer würzen und mit Käse bestreuen.',
  'In den Korb legen und im Airfryer bei 180 °C 7–9 Minuten backen, bis der Käse geschmolzen und goldbraun ist. Je nach Größe in zwei Runden backen.'],
 'Pizzabrötchen: mit Salami oder mit Schinken?','#pizzabrötchen #airfryer #heißluftfritteuse #schnellerezepte',
 'A white plate with four halved bread rolls topped with tomato sauce, salami strips, small red bell pepper cubes and golden bubbling melted cheese sprinkled with oregano in the foreground, more pizza rolls lie inside the black non-stick drawer basket that is pulled out of the air fryer. The food is large and close to the camera. Exactly one air fryer is visible in the whole picture, there is no second appliance anywhere in the background.'+PH)
