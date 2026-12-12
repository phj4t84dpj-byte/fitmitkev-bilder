# -*- coding: utf-8 -*-
# N17 – Nischenseiten So 13.12.2026 (3. Advent). Kev 4.12., 10:22: „Heißluftheld und Omas Kochtopf 1 Bild am Tag“ → Kuchenherz 2 Bilder (12:00, 20:00) + Reel 18:45,
# Heißluftheld und Omas Kochtopf je 1 Bild um 12:00.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos: Hugging Face Inference (Qwen-Image) über Kevs HF-Guthaben
# (Kev 30.11.: „Mit Huggingface guthaben“), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N16 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-13']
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


# =============================== KUCHENHERZ (So 13.12.) ===============================
P('KH',0,0,'KHZitronenBlech','Omas Zitronenkuchen vom Blech','Zitronenkuchen',['Schön saftig!','Mit Zuckerguss!','Wie bei Oma!'],
 ['250 g Butter','250 g Zucker','5 Eier','375 g Mehl','1 Pck. Backpulver','150 ml Milch','2 Zitronen (Bio)','250 g Puderzucker'],
 ['1 Prise Salz'],
 '1 Backblech (ca. 30 × 40 cm), 24 Stücke','ca. 45 Minuten + Abkühlzeit',
 'Omas Zitronenkuchen vom Blech: ein lockerer, saftiger Rührteig mit viel frischer Zitrone und obendrauf eine dicke Schicht Zitronenguss, die beim Trocknen leicht knackt. Der Kuchen für jede Kaffeetafel, auch im Advent.',
 ['Butter, Zucker und Salz cremig rühren, die Eier einzeln unterrühren. Die Schale beider Zitronen abreiben und unterrühren.',
  'Mehl und Backpulver mischen und abwechselnd mit der Milch unterrühren. Den Teig auf ein gefettetes Backblech streichen.',
  'Bei 180 °C Ober-/Unterhitze 20–25 Minuten goldgelb backen (Stäbchenprobe) und abkühlen lassen.',
  'Den Saft der Zitronen auspressen, mit dem Puderzucker zu einem dicken Guss rühren, auf dem Kuchen verstreichen, fest werden lassen und in 24 Stücke schneiden.'],
 'Zitronenkuchen: mit dickem Guss oder nur mit Puderzucker?','#zitronenkuchen #blechkuchen #kaffeetafel #backen #omasrezepte',
 'A rectangular German lemon sheet cake (Zitronenkuchen vom Blech) on a vintage baking tray, covered with a thick white glossy lemon glaze with fine yellow lemon zest, cut into neat squares, two squares lying in front on a small vintage plate clearly showing the fluffy pale yellow sponge and the thick white glaze from the side, two fresh lemons and a lemon half beside the tray, no cream, no berries, no powdered sugar dusting.'+PZ)
P('KH',0,1,'KHNusstaler','Omas Schoko-Nusstaler','Schoko-Nusstaler',['Mit Schokolade!','Nur 8 Zutaten!','Wie bei Oma!'],
 ['200 g Mehl','100 g Butter','80 g Zucker','1 Ei','100 g Haselnuss gem.','1 Pck. Vanillezucker','150 g Zartbitter','30 ganze Haselnüsse'],
 ['1 Prise Salz'],
 'ca. 30 Stück, 2 Backbleche','ca. 40 Minuten + Kühlzeit',
 'Omas Schoko-Nusstaler: mürbe Haselnuss-Plätzchen, zur Hälfte in Zartbitterschokolade getaucht und mit einer ganzen Haselnuss obendrauf. Sie sind schnell gemacht und halten sich in der Blechdose bis Weihnachten.',
 ['Mehl, gemahlene Haselnüsse, Zucker, Vanillezucker, Salz, die kalte Butter in Stücken und das Ei zu einem glatten Teig verkneten, zu zwei Rollen (ca. 4 cm dick) formen und 30 Minuten kalt stellen.',
  'Die Rollen in knapp 1 cm dicke Scheiben schneiden und auf zwei Backbleche mit Backpapier legen.',
  'Bei 180 °C Ober-/Unterhitze 10–12 Minuten hellgolden backen und auskühlen lassen.',
  'Die Schokolade schmelzen, jeden Taler zur Hälfte eintauchen, eine ganze Haselnuss auf die Schokolade setzen und fest werden lassen.'],
 'Nusstaler: ganz mit Schokolade oder nur zur Hälfte?','#nusstaler #plätzchen #weihnachtsbäckerei #backen #omasrezepte',
 'Many round golden German hazelnut cookies (Nusstaler), each one half dipped in glossy dark chocolate with one whole hazelnut placed on the chocolate half, arranged on a vintage plate and a few lying on the cloth in front, a small bowl of whole hazelnuts beside the plate, no sprinkles, no white chocolate, no icing.'+PZ)

# =============================== OMAS KOCHTOPF (So 13.12.) ===============================
P('OK',0,0,'OKKartoffelHack','Omas Kartoffel-Hack-Auflauf','Kartoffel-Hack-Auflauf',['Für die ganze Familie!','Mit Käsekruste!','Wie bei Oma!'],
 ['1 kg Kartoffeln','500 g Hackfleisch','1 Zwiebel','200 ml Sahne','200 ml Milch','150 g Reibekäse','2 Eier','Salz und Pfeffer'],
 ['1 EL Öl','1 TL Paprikapulver','1 Prise Muskat','Etwas Petersilie'],
 '4 Portionen, große Auflaufform','ca. 1 Stunde 15 Minuten',
 'Omas Kartoffel-Hack-Auflauf: dünne Kartoffelscheiben und würziges Hackfleisch in Schichten, übergossen mit einer Sahne-Ei-Milch und überbacken mit einer goldenen Käsekruste. Ein Sonntagsessen, das sich fast von allein macht.',
 ['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Kartoffeln schälen und in dünne Scheiben hobeln. Die Zwiebel fein würfeln.',
  'Das Hackfleisch im Öl krümelig braten, die Zwiebel kurz mitbraten und mit Salz, Pfeffer und Paprikapulver würzen.',
  'Die Hälfte der Kartoffeln in eine gefettete Auflaufform legen, salzen, das Hack darauf verteilen und mit den restlichen Kartoffeln abdecken.',
  'Sahne, Milch und Eier verquirlen, mit Salz, Pfeffer und Muskat würzen und darübergießen. Mit Käse bestreuen und 50–60 Minuten goldbraun backen. Mit Petersilie bestreuen.'],
 'Kartoffelauflauf: mit Hack oder lieber mit Schinken?','#kartoffelauflauf #hackfleisch #hausmannskost #auflauf #omasrezepte',
 'A rectangular vintage ceramic baking dish with a baked German potato and minced meat casserole with a bubbling golden brown cheese crust and a sprinkle of chopped parsley, one portion lifted out onto a plate in front clearly showing the layers of thin potato slices and browned minced meat in a creamy sauce from the side.'+PZ)

# =============================== HEISSLUFTHELD (So 13.12.) ===============================
H(0,0,'HHHasselback','Fächerkartoffeln aus dem Airfryer','Knusprig wie vom Grill:',['FÄCHER-','KARTOFFELN'],
 [Z('8 Stück','Kartoffeln (mittelgroß)','kartoffeln'),Z('2 EL','Olivenöl','olivenoel'),Z('2 Zehen','Knoblauch','knoblauch'),Z('30 g','Parmesan','parmesan'),Z('1 TL','Rosmarin','rosmarin'),Z('200 g','Schmand','schmand')],['Salz und Pfeffer','Etwas Schnittlauch'],
 '4 Portionen als Beilage','ca. 40 Minuten',
 'Fächerkartoffeln aus dem Airfryer sind außen knusprig wie Chips und innen weich: Die Kartoffeln werden fein eingeschnitten, mit Knoblauch-Öl bepinselt, mit Parmesan bestreut und im Airfryer goldbraun gebacken. Dazu ein Klecks Schmand mit Schnittlauch.',
 ['Die Kartoffeln waschen, jeweils zwischen zwei Kochlöffel legen und quer in feinen Abständen einschneiden, ohne sie ganz durchzuschneiden.',
  'Das Olivenöl mit gepresstem Knoblauch, Rosmarin, Salz und Pfeffer verrühren und die Kartoffeln damit rundherum bepinseln, auch zwischen den Fächern.',
  'Die Kartoffeln in den Korb setzen und im Airfryer bei 190 °C 30 Minuten backen. Mit Parmesan bestreuen und weitere 5 Minuten goldbraun backen.',
  'Den Schmand mit Schnittlauch, Salz und Pfeffer verrühren und zu den Kartoffeln servieren.'],
 'Fächerkartoffeln: mit Schmand oder mit Kräuterquark?','#fächerkartoffeln #airfryer #heißluftfritteuse #beilage',
 'A white plate with several golden brown crispy hasselback potatoes (thinly sliced fan potatoes with the slices slightly opened) brushed with garlic oil, sprinkled with grated parmesan and chopped rosemary, a small bowl of white sour cream with chives beside them in the foreground, a few more hasselback potatoes lie in the air fryer basket behind.'+PH)
