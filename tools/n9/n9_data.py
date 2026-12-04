# -*- coding: utf-8 -*-
# N9 – Nischenseiten Sa 5.12.2026. Kev 4.12., 10:22: „Heißluftheld und Omas Kochtopf 1 Bild am Tag“ → Kuchenherz 2 Bilder (12:00, 20:00) + Reel 18:45,
# Heißluftheld und Omas Kochtopf je 1 Bild um 12:00.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos: Hugging Face Inference (Qwen-Image) über Kevs HF-Guthaben
# (Kev 30.11.: „Mit Huggingface guthaben“), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N8.
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-05']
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

# =============================== KUCHENHERZ (Sa 5.12.) ===============================
P('KH',0,0,'KHKaesekuchen','Omas Käsekuchen','Käsekuchen',['Wie früher!','Mit Mürbeteig!','Herrlich cremig!'],
 ['250 g Mehl','125 g Butter (kalt)','80 g Zucker (Boden)','1 Ei (Boden)','1 kg Magerquark','200 g Zucker','4 Eier','1 Pck. Vanillepudding'],
 ['200 ml Sahne','1 Pck. Vanillezucker, Saft von ½ Zitrone','1 TL Backpulver, 1 Prise Salz'],
 '1 Springform (26 cm), 12 Stücke','ca. 1 Std. 30 Min. + Abkühlzeit',
 'Goldgelb, hoch und herrlich cremig: Omas Käsekuchen mit Mürbeteigboden und einer luftigen Quarkfüllung. So stand er früher jeden Sonntag auf dem Kaffeetisch.',
 ['Mehl, Backpulver, 80 g Zucker, kalte Butter in Stücken, 1 Ei und Salz rasch zu einem glatten Mürbeteig verkneten und 30 Minuten kalt stellen.',
  'Den Teig ausrollen, eine gefettete Springform (26 cm) damit auslegen und einen 4 cm hohen Rand hochziehen. Den Boden mehrmals mit einer Gabel einstechen.',
  'Die 4 Eier trennen. Quark, 200 g Zucker, Vanillezucker, Eigelb, Puddingpulver, Zitronensaft und die flüssige Sahne glatt rühren. Das Eiweiß steif schlagen und unterheben.',
  'Die Quarkmasse auf den Boden füllen und bei 170 °C Ober-/Unterhitze etwa 60 Minuten backen. Im ausgeschalteten Ofen bei leicht geöffneter Tür abkühlen lassen, damit er nicht einfällt.'],
 'Käsekuchen: mit oder ohne Rosinen?','#käsekuchen #omasrezepte #kuchen #backen',
 'A tall round German baked cheesecake (Käsekuchen) with a golden brown top and a pale shortcrust rim on a vintage cake plate, one slice cut out and lying on a small plate in front clearly showing the creamy fluffy pale yellow quark filling and the thin shortcrust base.'+PZ)
P('KH',0,1,'KHButterplaetzchen','Omas Butterplätzchen','Butterplätzchen',['Zum Ausstechen!','Nur 5 Zutaten!','Für den Nikolaus!'],
 ['300 g Mehl','200 g Butter (kalt)','100 g Zucker','1 Ei','1 Pck. Vanillezucker'],
 ['1 Prise Salz','Zum Bestreichen: 1 Eigelb, 1 EL Milch','Zum Verzieren: Zuckerstreusel'],
 'ca. 60 Stück, 3 Backbleche','ca. 40 Minuten + 1 Std. Kühlzeit',
 'Der Klassiker auf jedem Plätzchenteller: mürbe, buttrig und in zehn Minuten gebacken. Der Teig lässt sich wunderbar ausstechen, ideal zum Backen mit Kindern und Enkeln.',
 ['Mehl, Zucker, Vanillezucker und Salz mischen. Die kalte Butter in Stücken und das Ei dazugeben und alles rasch zu einem glatten Teig verkneten. In Folie gewickelt 1 Stunde kalt stellen.',
  'Den Teig portionsweise auf wenig Mehl etwa 4 mm dick ausrollen und Plätzchen ausstechen. Auf Bleche mit Backpapier legen.',
  'Eigelb mit Milch verquirlen, die Plätzchen damit bestreichen und mit Zuckerstreuseln bestreuen.',
  'Bei 180 °C Ober-/Unterhitze 8–10 Minuten backen, bis die Ränder goldgelb sind. Auf einem Gitter auskühlen lassen.'],
 'Butterplätzchen: mit Streuseln, mit Guss oder ganz pur?','#butterplätzchen #plätzchen #weihnachtsbäckerei #omasrezepte',
 'Many golden German butter cookies in star, heart, fir tree and moon shapes with a shiny egg yolk glaze, some decorated with colorful sugar sprinkles, piled on a vintage plate and a few lying on the cloth in front, next to the plate two plain metal cookie cutters.'+PZ)

# =============================== OMAS KOCHTOPF (Sa 5.12.) ===============================
P('OK',0,0,'OKSenfeier','Omas Senfeier mit Pellkartoffeln','Senfeier',['Mit Pellkartoffeln!','Cremige Senfsoße!','Wie früher!'],
 ['8 Eier','800 g kleine Kartoffeln','40 g Butter','40 g Mehl','400 ml Gemüsebrühe','200 ml Milch','3 EL mittelscharfer Senf','1 TL Zucker'],
 ['Salz, Pfeffer, 1 Spritzer Zitronensaft','Etwas gehackte Petersilie'],
 '4 Portionen','ca. 30 Minuten',
 'Ein Essen wie früher: wachsweiche Eier in cremiger Senfsoße, dazu dampfende Pellkartoffeln. Günstig, schnell gekocht und bei Oma immer ein Lieblingsessen.',
 ['Die Kartoffeln gründlich waschen und mit Schale in Salzwasser etwa 20 Minuten gar kochen. Die Eier 7–8 Minuten kochen, abschrecken und pellen.',
  'Butter in einem Topf schmelzen, das Mehl einrühren und kurz anschwitzen. Nach und nach Brühe und Milch mit dem Schneebesen einrühren und 5 Minuten leise köcheln lassen.',
  'Senf und Zucker einrühren, mit Salz, Pfeffer und einem Spritzer Zitronensaft abschmecken. Die Soße danach nicht mehr kochen lassen, sonst wird der Senf bitter.',
  'Die Eier halbieren, in der Soße erwärmen und mit den Kartoffeln servieren. Mit Petersilie bestreuen.'],
 'Senfeier: mit Pellkartoffeln, Salzkartoffeln oder Kartoffelpüree?','#senfeier #eierinsenfsoße #hausmannskost #omasrezepte',
 'A deep vintage plate with halved soft boiled eggs with bright orange yolks lying in a creamy pale yellow mustard sauce, next to them small boiled potatoes in their skins sprinkled with chopped parsley, a small bowl with more boiled potatoes behind.'+PZ)

# =============================== HEISSLUFTHELD (Sa 5.12.) ===============================
H(0,0,'HHNuggets','Hähnchen-Nuggets aus dem Airfryer','Mit Cornflakes-Kruste:',['HÄHNCHEN-NUGGETS','AUS DEM AIRFRYER'],
 [Z('500 g','Hähnchenbrust','haehnchenbrust'),Z('100 g','Cornflakes (ungesüßt)','cornflakes'),Z('2 Stück','Eier','eier'),Z('4 EL','Mehl','mehl'),Z('30 g','Parmesan (gerieben)','parmesan'),Z('1 TL','Paprikapulver','paprikapulver'),Z('1 TL','Salz','salz')],['1 EL Öl zum Besprühen','Dazu: Ketchup oder ein Dip nach Wahl'],
 '4 Portionen (ca. 28 Nuggets)','ca. 25 Minuten',
 'Außen eine krachend knusprige Cornflakes-Kruste, innen saftiges Hähnchen: Diese Nuggets kommen ohne Fritteuse aus und sind in zehn Minuten gar. Ein Essen, bei dem am Tisch garantiert niemand meckert.',
 ['Die Hähnchenbrust in mundgerechte Stücke schneiden und mit Salz und Paprikapulver würzen.',
  'Die Cornflakes in einem Gefrierbeutel grob zerdrücken und mit dem Parmesan mischen. Die Eier in einem tiefen Teller verquirlen, das Mehl in einen zweiten Teller geben.',
  'Die Fleischstücke erst im Mehl wenden, dann durch das Ei ziehen und in den Cornflakes wälzen. Die Panade leicht andrücken.',
  'Die Nuggets mit Abstand in den Korb legen, dünn mit Öl besprühen und im Airfryer bei 190 °C 10–12 Minuten goldbraun backen, nach der Hälfte der Zeit wenden.'],
 'Nuggets: mit Ketchup, Mayo oder süß-sauer?','#nuggets #hähnchennuggets #airfryer #heißluftfritteuse',
 'A white plate piled with golden brown crispy chicken nuggets with a crunchy cornflake crust in the foreground, one nugget broken open showing juicy white chicken meat, next to it a small bowl of ketchup, and more nuggets lie inside the pulled-out drawer basket. The food is large and close to the camera, the air fryer is smaller in the background.'+PH)
