# -*- coding: utf-8 -*-
# N34 – Nischenseiten Mi 30.12.2026. Kuchenherz 2 Bilder (12:00, 20:00), Heißluftheld und Omas Kochtopf je 1 Bild um 12:00. Kein Kuchenherz-Reel (Pause seit 24.12.).
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos über Higgsfield (gpt_image_2_6), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N33 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
# Silvester: Glücksschweinchen aus Hefeteig und Eissplittertorte (Kuchenherz), Würzfleisch (Omas Kochtopf), Kartoffelchips (Heißluftheld).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-30']
SEITEN={'KH':dict(name='Kuchenherz',blog='7766090',tag='#kuchenherz'),'HH':dict(name='Heißluftheld',blog='7766068',tag='#heißluftheld'),'OK':dict(name='Omas Kochtopf',blog='7766077',tag='#omaskochtopf')}
ST=(" Homemade, on a rustic dark brown wooden table with a beige linen cloth with a thin red stripe, cozy German winter kitchen mood, warm soft natural light, shallow depth of field, "
    "professional food photography, realistic, appetizing, already served, no hands, no people, no text, no labels, no logos, no fir branches, no Christmas decoration. The food sits completely in the lower half of the image with its whole top visible, seen from a slightly elevated angle; "
    "the upper half of the image is only a softly blurred warm brown kitchen background.")
AF=(" The basket is the square pull-out drawer basket of a modern matte black air fryer: the drawer has been pulled out and stands on the table on the right, and the plain unbranded black air fryer itself with its round control dial stands directly behind it on the right and is clearly recognizable; "
    "the air fryer has no logo, no brand name and no lettering at all. All food and the air fryer are placed in the right three quarters of the image, the left quarter of the table is completely empty. Homemade, on a light wooden table, behind it a plain warm beige wall with soft golden bokeh fairy lights out of focus, "
    "cozy warm winter evening mood, natural soft warm light, shallow depth of field, professional food photography, realistic, appetizing, no hands, no people, no text, no logos, no candles, no Christmas decoration, the upper third of the image is plain warm beige background with a few bokeh lights.")
R=[]
def P(seite,tag,slot,key,name,ptitel,herz,zl,ex,aus,zeit,intro,schritte,frage,tags,prompt=''):
    R.append(dict(seite=seite,tag=tag,slot=slot,key=key,name=name,ptitel=ptitel,herz=herz,zl=zl,ex=ex,aus=aus,zeit=zeit,intro=intro,schritte=schritte,frage=frage,tags=tags,prompt=prompt+ST,stil='zettel'))
def H(tag,slot,key,name,hook,titel,zutaten,ex,aus,zeit,intro,schritte,frage,tags,prompt=''):
    R.append(dict(seite='HH',tag=tag,slot=slot,key=key,name=name,hook=hook,titel=titel,zutaten=zutaten,ex=ex,aus=aus,zeit=zeit,intro=intro,schritte=schritte,frage=frage,tags=tags,prompt=prompt+AF,stil='board'))

# =============================== KUCHENHERZ (Mi 30.12.) ===============================
P('KH',0,0,'KHGluecksschweinchen','Omas Glücksschweinchen','Glücksschweinchen',['Für das neue Jahr!','Weich und fluffig!','Zum Verschenken!'],
 ['500 g Mehl','1 Würfel Hefe','200 ml Milch','80 g Zucker','80 g Butter','2 Eier','20 Rosinen','1 Prise Salz'],
 ['1 Pck. Vanillezucker','2 EL Milch zum Bestreichen'],
 '10 Stück','ca. 35 Minuten + Gehzeit',
 'Omas Glücksschweinchen: weicher, süßer Hefeteig mit Rüssel, Ohren und Rosinen-Augen. Am Silvestermorgen lag bei uns auf jedem Frühstücksteller eins, als Glücksbringer für das neue Jahr. Sie sind schnell geformt, und Kinder helfen dabei am liebsten mit.',
 ['Die Milch lauwarm erwärmen und die Hefe mit 1 TL Zucker darin auflösen. Mehl, restlichen Zucker, Vanillezucker, Salz, weiche Butter und 1 Ei dazugeben und 8 Minuten zu einem glatten Teig kneten. Zugedeckt 1 Stunde an einem warmen Ort gehen lassen.',
  'Den Teig 1 cm dick ausrollen. 10 Kreise (9 cm) für die Köpfe, 10 kleine Kreise (3,5 cm) für die Rüssel und 20 kleine Dreiecke für die Ohren ausschneiden.',
  'Das zweite Ei trennen. Ohren und Rüssel mit etwas Eiweiß auf die Köpfe kleben, die Ohrenspitzen nach vorn klappen. Mit einem Strohhalm zwei Löcher in jeden Rüssel stechen, die Rosinen als Augen tief eindrücken. 20 Minuten gehen lassen.',
  'Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Eigelb und Milch verquirlen, die Schweinchen damit bestreichen und 15–18 Minuten goldbraun backen.'],
 'Glücksschweinchen: Backt ihr sie selbst oder gibt es bei euch Marzipan?','#glücksschweinchen #silvester #hefeteig #backen #omasrezepte',
 'Ten small homemade round sweet yeast buns shaped like cute pig faces (German Gluecksschweinchen), each with a small round flat snout with two holes, two little folded triangle ears and two dark raisin eyes, shiny golden brown, arranged on a vintage white ceramic platter with a thin blue rim, one pig bun broken open in front showing the soft fluffy yellow crumb, no icing, no marzipan, no sugar, no clover, no candles, no sparklers, no champagne.')
P('KH',0,1,'KHEissplittertorte','Omas Eissplittertorte','Eissplittertorte',['Schon am Vortag fertig!','Mit knusprigem Baiser!','Direkt aus dem Eis!'],
 ['3 Eier','120 g Zucker','150 g Haselnüsse','2 EL Mehl','800 ml Sahne','150 g Baiser','100 g Schokolade','4 EL Eierlikör'],
 ['1 TL Backpulver, 2 Pck. Vanillezucker','3 Pck. Sahnesteif','1 Handvoll gehackte Haselnüsse für den Rand'],
 '12 Stücke, 1 Torte (26 cm)','ca. 45 Minuten + Kühlzeit',
 'Omas Eissplittertorte: ein saftiger Nussboden, darauf eine dicke Schicht Sahne mit Baiser-Stückchen, Schokosplittern und einem Schuss Eierlikör. Sie kommt direkt aus dem Gefrierfach auf den Tisch. Oma machte sie immer schon am Vortag, deshalb hatte sie an Silvester Zeit für ihre Gäste.',
 ['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Springform (26 cm) mit Backpapier auslegen. Die Eier mit dem Zucker 5 Minuten schaumig schlagen. Gemahlene Haselnüsse, Mehl und Backpulver mischen und unterheben. 20–25 Minuten backen und ganz auskühlen lassen.',
  '10–12 kleine Baiser-Tupfen für die Verzierung ganz lassen, den Rest grob zerbröseln. Die Schokolade fein hacken und 2 EL davon zur Seite stellen.',
  'Die Sahne mit Vanillezucker und Sahnesteif steif schlagen. Baiser, Schokolade und Eierlikör vorsichtig unterheben. Einen Tortenring um den Boden stellen, die Creme darauf glatt streichen, mit den Baiser-Tupfen und der Schokolade verzieren und die gehackten Nüsse an den Rand drücken.',
  'Mindestens 6 Stunden, am besten über Nacht, einfrieren. 20–30 Minuten vor dem Servieren herausnehmen und in Stücke schneiden. Wer Kinder am Tisch hat, lässt den Eierlikör weg.'],
 'Eissplittertorte: Kennt ihr sie noch von früher?','#eissplittertorte #torte #silvester #backen #omasrezepte',
 'A round homemade German ice cream cake (Eissplittertorte) on a vintage white cake stand with a thin blue rim: a thin light brown hazelnut sponge base, a very thick snow-white frozen whipped cream layer full of small white meringue pieces and tiny dark chocolate chips, the top covered with white meringue pieces and dark chocolate shavings, one slice cut out and standing on a small vintage plate in front clearly showing from the side the brown nut base and the thick white cream with meringue pieces and chocolate chips, a cake fork beside the plate, no berries, no fruit, no bottle, no candles.')

# =============================== OMAS KOCHTOPF (Mi 30.12.) ===============================
P('OK',0,0,'OKWuerzfleisch','Omas Würzfleisch','Würzfleisch',['Goldbraun überbacken!','Mit Zitrone und Toast!','Wie im Gasthaus!'],
 ['500 g Hähnchenbrust','200 g Champignons','40 g Butter','40 g Mehl','400 ml Brühe','100 ml Sahne','100 g geriebener Käse','1 Zitrone'],
 ['1 EL Worcestersoße, Salz, Pfeffer','4 Scheiben Toast dazu'],
 '4 Portionen','ca. 45 Minuten',
 'Omas Würzfleisch: zartes Fleisch und Champignons in einer hellen, würzigen Soße, im Förmchen mit Käse goldbraun überbacken. Dazu gehören ein Spritzer Zitrone, Worcestersoße und eine Scheibe Toast. Bei uns war das an Silvester immer die warme Vorspeise.',
 ['Die Brühe aufkochen, das Fleisch hineingeben und bei kleiner Hitze 15–20 Minuten gar ziehen lassen. Herausnehmen und in kleine Würfel schneiden, die Brühe aufheben.',
  'Die Champignons klein schneiden und in 10 g Butter anbraten. In einem Topf die restliche Butter schmelzen, das Mehl einrühren und 1 Minute hell anschwitzen. 300 ml von der Brühe und die Sahne mit dem Schneebesen einrühren und 5 Minuten leise köcheln lassen.',
  'Fleisch und Pilze in die Soße geben. Mit Worcestersoße, 1 EL Zitronensaft, Salz und Pfeffer kräftig abschmecken.',
  'In vier kleine ofenfeste Förmchen füllen, mit dem Käse bestreuen und bei 220 °C Ober-/Unterhitze etwa 10 Minuten goldbraun überbacken. Mit Zitronenspalten und Toast servieren.'],
 'Würzfleisch oder Ragout fin: Wie heißt es bei euch?','#würzfleisch #ragoutfin #silvester #überbacken #omasrezepte',
 'Two small round white ceramic ramekins filled with German Wuerzfleisch (creamy ragout of small chicken cubes and mushrooms) baked with a golden brown bubbling melted cheese crust, standing on a vintage white plate with a thin blue rim, a spoon has opened the crust of the front ramekin clearly showing the creamy light sauce with small chicken cubes and mushroom pieces, two lemon wedges and two triangles of toasted bread lying on the plate, no parsley, no sauce bottle, no puff pastry, no candles, no sparklers, no champagne.')

# =============================== HEISSLUFTHELD (Mi 30.12.) ===============================
H(0,0,'HHKartoffelchips','Kartoffelchips aus dem Airfryer','Für den Silvesterabend:',['KNUSPRIGE','KARTOFFELCHIPS'],
 [Z('800 g','Kartoffeln','kartoffeln'),Z('2 EL','Olivenöl','olivenoel'),Z('1 TL','Paprikapulver','paprikapulver'),Z('1 TL','Salz','salz'),Z('200 g','Schmand','schmand'),Z('1 Bund','Schnittlauch','schnittlauch'),Z('1 Zehe','Knoblauch','knoblauch'),Z('½ Stück','Zitrone','zitrone')],
 ['Pfeffer'],
 '4 Portionen','ca. 25 Minuten + 30 Minuten Wasserbad',
 'Kartoffelchips aus dem Airfryer: hauchdünne Scheiben, nur mit etwas Öl gemischt und im Korb goldgelb und knusprig gebacken. Dazu ein frischer Dip aus Schmand und Schnittlauch. An Silvester steht die Schüssel auf dem Tisch, und jeder greift zu.',
 ['Die Kartoffeln schälen und in 1–2 mm dünne Scheiben hobeln. 30 Minuten in kaltes Wasser legen, damit die Stärke herausgeht, dann sehr gut trocken tupfen. Nur so werden sie knusprig.',
  'Die Scheiben mit dem Öl mischen. Den Airfryer auf 160 °C vorheizen und die Scheiben locker in den Korb geben (in drei bis vier Durchgängen).',
  '15–18 Minuten backen und alle 5 Minuten schütteln. Sie sollen goldgelb sein und nicht dunkel werden. Noch heiß mit Salz und Paprikapulver würzen, beim Abkühlen werden sie knusprig.',
  'Für den Dip Schmand, Schnittlauchröllchen, gepressten Knoblauch und einen Spritzer Zitronensaft verrühren, mit Salz und Pfeffer abschmecken.'],
 'Chips: lieber mit Paprika oder nur mit Salz?','#kartoffelchips #silvester #airfryer #heißluftfritteuse',
 'A round white bowl on the right heaped with thin crispy golden yellow homemade potato chips dusted with a little red paprika powder and salt, beside it a small white bowl of white sour cream chive dip, behind them more golden potato chips lying in the air fryer basket, no bag, no parsley, no ketchup, no candles, no sparklers, no champagne.')
for _r in R:
    if _r['stil']=='board': _r['zeile2']='ganz ohne Fritteuse'   # auf dem Bild statt der Zeit (lange Zeiten nicht hervorheben), im Kommentar steht sie weiter

ZT={'KHGluecksschweinchen':['500 g Mehl','1 Würfel frische Hefe (42 g)','200 ml Milch','80 g Zucker','80 g weiche Butter','2 Eier','20 Rosinen','1 Prise Salz'],
    'KHEissplittertorte':['3 Eier','120 g Zucker','150 g gemahlene Haselnüsse','2 EL Mehl','800 ml Sahne','150 g fertiger Baiser','100 g Zartbitterschokolade','4 EL Eierlikör'],
    'OKWuerzfleisch':['500 g Hähnchenbrust (oder Schweinefleisch)','200 g Champignons','40 g Butter','40 g Mehl','400 ml Hühnerbrühe','100 ml Sahne','100 g geriebener Käse (Gouda)','1 Zitrone']}
ZTV={'HHKartoffelchips':['800 g festkochende Kartoffeln','2 EL Olivenöl','1 TL Paprikapulver edelsüß','1 TL Salz','200 g Schmand','1 Bund Schnittlauch','1 Zehe Knoblauch','½ Zitrone','Pfeffer']}
for _r in R:
    if _r['key'] in ZTV: _r['ztv']=ZTV[_r['key']]      # Zutatenliste im Kommentar (auf dem Bild stehen die Kachel-Namen)
for _r in R:
    if _r['key'] in ZT: assert len(ZT[_r['key']])==len(_r['zl']); _r['zt']=ZT[_r['key']]
