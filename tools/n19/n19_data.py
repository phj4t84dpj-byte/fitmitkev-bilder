# -*- coding: utf-8 -*-
# N19 – Nischenseiten Di 15.12.2026. Kev 4.12., 10:22: „Heißluftheld und Omas Kochtopf 1 Bild am Tag“ → Kuchenherz 2 Bilder (12:00, 20:00) + Reel 18:45,
# Heißluftheld und Omas Kochtopf je 1 Bild um 12:00.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos: Hugging Face Inference (Qwen-Image) über Kevs HF-Guthaben
# (Kev 30.11.: „Mit Huggingface guthaben“), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N16 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-15']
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




# =============================== KUCHENHERZ (Di 15.12.) ===============================
P('KH',0,0,'KHPrasselkuchen','Omas Prasselkuchen','Prasselkuchen',['Schön knusprig!','Mit Zuckerguss!','Wie bei Oma!'],
 ['1 Rolle Blätterteig','200 g Mehl','100 g Zucker','125 g Butter','1 Pck. Vanillezucker','150 g Puderzucker','2 EL Zitronensaft'],
 ['1 Prise Salz','1 TL Zimt'],
 '1 Backblech, ca. 16 Stücke','ca. 45 Minuten',
 'Omas Prasselkuchen: knuspriger Blätterteig, darauf dicke Butterstreusel und ein Zuckerguss, der beim Anschneiden prasselt. Der Bäcker-Klassiker aus der Kindheit, ganz schnell vom Blech, weil der Blätterteig schon fertig ist.',
 ['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Den Blätterteig mit dem Backpapier auf ein Blech legen und mit einer Gabel mehrmals einstechen.',
  'Mehl, Zucker, Vanillezucker, Salz und Zimt mischen, die weiche Butter dazugeben und mit den Händen zu groben Streuseln verkneten.',
  'Die Streusel gleichmäßig auf dem Blätterteig verteilen und 18–20 Minuten goldbraun backen.',
  'Puderzucker mit Zitronensaft zu einem dicken Guss rühren und über den noch warmen Kuchen ziehen. Auskühlen lassen und in Stücke schneiden.'],
 'Prasselkuchen: kennst du ihn noch vom Bäcker?','#prasselkuchen #blätterteig #bäckerklassiker #backen #omasrezepte',
 'A rectangular German Prasselkuchen sheet cake: a thin golden flaky puff pastry base covered with thick golden butter crumbles and thin white icing drizzle, cut into rectangles on a vintage wooden cutting board, one piece in front showing the flaky layers and the crumble, no fruit, no cream.'+PZ)
P('KH',0,1,'KHBaerentatzen','Omas Bärentatzen','Bärentatzen',['Mit Schokolade!','Zart & mürbe!','Wie bei Oma!'],
 ['250 g Butter','100 g Puderzucker','1 Ei','300 g Mehl','2 EL Kakao','1 Pck. Vanillezucker','150 g Zartbitter'],
 ['1 Prise Salz','1 TL Zimt'],
 'ca. 40 Stück, 2 Backbleche','ca. 50 Minuten',
 'Omas Bärentatzen: zarte Spritzgebäck-Plätzchen mit Kakao und Zimt, aus dem Spritzbeutel in kleinen Tatzen aufs Blech gespritzt und mit der Spitze in Zartbitterschokolade getaucht. Sie zergehen auf der Zunge und fehlen auf keinem bunten Teller.',
 ['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und zwei Bleche mit Backpapier auslegen.',
  'Die weiche Butter mit Puderzucker, Vanillezucker und Salz cremig schlagen, das Ei unterrühren. Mehl, Kakao und Zimt darübersieben und kurz unterrühren.',
  'Den Teig in einen Spritzbeutel mit großer Sterntülle füllen und kleine Tatzen (ca. 5 cm) aufs Blech spritzen. 10–12 Minuten backen und auskühlen lassen.',
  'Die Schokolade schmelzen, die Bärentatzen mit der breiten Seite hineintauchen und auf Backpapier fest werden lassen.'],
 'Bärentatzen: kennst du sie noch von Omas Plätzchenteller?','#bärentatzen #plätzchen #weihnachtsbäckerei #backen #omasrezepte',
 'Many brown German cocoa piped butter cookies shaped like small bear paws with ridged piped surface (Baerentatzen), each with its wide end dipped in glossy dark chocolate, arranged on a vintage plate and a few lying on the cloth in front, no white icing, no sprinkles, no nuts.'+PZ)

# =============================== OMAS KOCHTOPF (Di 15.12.) ===============================
P('OK',0,0,'OKPichelsteiner','Omas Pichelsteiner Eintopf','Pichelsteiner',['Für die ganze Familie!','Ein Topf, fertig!','Wie bei Oma!'],
 ['600 g Rindfleisch','600 g Kartoffeln','3 Möhren','1 Stange Lauch','1/4 Weißkohl','2 Zwiebeln','1 l Rinderbrühe','Salz und Pfeffer'],
 ['2 EL Öl','1 TL Majoran','Etwas Petersilie'],
 '6 Portionen, großer Topf','ca. 1 Stunde 45 Minuten',
 'Omas Pichelsteiner Eintopf: zartes Rindfleisch, Kartoffeln, Möhren, Lauch und Weißkohl in einem Topf geschmort, bis alles schön mürbe ist. Ein ehrlicher Eintopf, der lange satt macht und aufgewärmt noch besser schmeckt.',
 ['Das Fleisch in Würfel schneiden. Kartoffeln und Möhren schälen und würfeln, Lauch in Ringe, Weißkohl in Streifen und Zwiebeln in Würfel schneiden.',
  'Das Öl in einem großen Topf erhitzen, das Fleisch darin rundherum kräftig anbraten, Zwiebeln kurz mitbraten, mit Salz, Pfeffer und Majoran würzen.',
  'Die Brühe angießen und zugedeckt 45 Minuten schmoren lassen.',
  'Kartoffeln, Möhren, Lauch und Weißkohl dazugeben und weitere 30–35 Minuten köcheln, bis alles weich ist. Abschmecken und mit Petersilie servieren.'],
 'Eintopf: am ersten Tag oder aufgewärmt am besten?','#pichelsteiner #eintopf #hausmannskost #wintergericht #omasrezepte',
 'A large rustic vintage enamel cooking pot and in front a deep vintage soup plate filled with hearty German Pichelsteiner stew: chunks of braised beef, potato cubes, orange carrot slices, leek rings and strips of white cabbage in a clear brown broth, sprinkled with chopped parsley, a spoon in the plate, no bread, no sausages.'+PZ)

# =============================== HEISSLUFTHELD (Di 15.12.) ===============================
H(0,0,'HHSpiesse','Hähnchen-Paprika-Spieße aus dem Airfryer','Saftig & würzig:',['HÄHNCHEN-PAPRIKA-','SPIESSE'],
 [Z('600 g','Hähnchenbrust','haehnchenbrust'),Z('2 Stück','Paprika (rot)','rote_paprika'),Z('1 Stück','Rote Zwiebel','rote_zwiebel'),Z('2 EL','Öl','oel'),Z('1 EL','Honig','honig'),Z('2 TL','Paprikapulver','paprikapulver'),Z('1 Zehe','Knoblauch','knoblauch')],['Salz und Pfeffer','8 Holzspieße'],
 '8 Spieße','ca. 30 Minuten',
 'Hähnchen-Paprika-Spieße aus dem Airfryer: saftige Hähnchenwürfel in einer Honig-Paprika-Marinade, abwechselnd mit Paprika und roter Zwiebel aufgespießt. Außen leicht geröstet, innen zart. Perfekt zum Abendessen, für die Party oder das Buffet.',
 ['Die Holzspieße 10 Minuten in Wasser legen. Das Hähnchen in 3 cm große Würfel schneiden, Paprika und Zwiebel in ähnlich große Stücke.',
  'Öl, Honig, Paprikapulver, gepressten Knoblauch, Salz und Pfeffer verrühren und das Hähnchen darin 15 Minuten marinieren.',
  'Hähnchen, Paprika und Zwiebel abwechselnd auf die Spieße stecken.',
  'Die Spieße nebeneinander in den Korb legen und im Airfryer bei 190 °C 12–14 Minuten garen, nach der Hälfte wenden.'],
 'Spieße: mit Kräuterquark oder mit Tzatziki?','#hähnchenspieße #airfryer #heißluftfritteuse #partyrezept',
 'A white plate with several wooden skewers of golden roasted marinated chicken breast cubes alternating with red bell pepper pieces and red onion pieces, glossy paprika honey glaze with slightly charred edges, a few more skewers lie in the air fryer basket behind, no sauce bowls, no bread, no rice.'+PH)
