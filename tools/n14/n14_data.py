# -*- coding: utf-8 -*-
# N14 – Nischenseiten Do 10.12.2026. Kev 4.12., 10:22: „Heißluftheld und Omas Kochtopf 1 Bild am Tag“ → Kuchenherz 2 Bilder (12:00, 20:00) + Reel 18:45,
# Heißluftheld und Omas Kochtopf je 1 Bild um 12:00.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos: Hugging Face Inference (Qwen-Image) über Kevs HF-Guthaben
# (Kev 30.11.: „Mit Huggingface guthaben“), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N13 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-10']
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


# =============================== KUCHENHERZ (Do 10.12.) ===============================
P('KH',0,0,'KHBratapfelkuchen','Omas Bratapfelkuchen','Bratapfelkuchen',['Wie Bratäpfel!','Mit Marzipan!','Schön saftig!'],
 ['200 g Mehl','150 g Butter','150 g Zucker','3 Eier','6 kleine Äpfel','80 g Marzipan-Rohmasse','40 g Rosinen','1 TL Backpulver'],
 ['1 TL Zimt','1 Päckchen Vanillezucker','Puderzucker zum Bestäuben'],
 '1 Springform (26 cm), 12 Stücke','ca. 1 Std. 15 Min.',
 'Omas Bratapfelkuchen schmeckt wie Bratäpfel vom Ofenblech: ganze kleine Äpfel, gefüllt mit Marzipan und Rosinen, sitzen in einem saftigen Rührteig mit Zimt. Lauwarm mit etwas Puderzucker ist er am besten.',
 ['Die Äpfel schälen und das Kerngehäuse mit einem Apfelausstecher entfernen. Marzipan fein würfeln, mit den Rosinen mischen und in die Äpfel füllen.',
  'Butter, Zucker und Vanillezucker cremig rühren, die Eier einzeln unterrühren. Mehl, Backpulver und Zimt mischen und unterrühren.',
  'Den Teig in eine gefettete Springform streichen und die gefüllten Äpfel mit etwas Abstand hineinsetzen und leicht andrücken.',
  'Bei 175 °C Ober-/Unterhitze 50–55 Minuten backen. Etwas abkühlen lassen und mit Puderzucker bestäuben.'],
 'Bratapfelkuchen: lauwarm oder kalt mit Sahne?','#bratapfelkuchen #apfelkuchen #kuchen #backen #omasrezepte',
 'A round golden German apple cake (Bratapfelkuchen) on a vintage cake plate, six small whole baked apples sunk into a golden brown sponge cake, the apples soft and golden with a little marzipan and raisin filling visible on top, the whole cake lightly dusted with powdered sugar, one large slice cut out and lying in front on a small vintage plate showing a half baked apple with raisins inside the moist golden sponge, a cake server beside the plate.'+PZ)
P('KH',0,1,'KHElisen','Omas Elisenlebkuchen','Elisenlebkuchen',['Schön saftig!','Mit Schokolade!','Wie aus Nürnberg!'],
 ['200 g gemahlene Haselnüsse','100 g gemahlene Mandeln','3 Eier','180 g brauner Zucker','50 g Zitronat und Orangeat','2 TL Lebkuchengewürz','20 Back-Oblaten (7 cm)','150 g Zartbitterschokolade'],
 ['1 Prise Salz','Abrieb von ½ Bio-Zitrone','Mandelhälften zum Verzieren (wer mag)'],
 'ca. 20 Stück, 2 Backbleche','ca. 45 Min. + Trockenzeit',
 'Elisenlebkuchen sind die feinsten Lebkuchen: fast nur Nüsse und Mandeln, kaum Mehl, auf knusprigen Oblaten gebacken und mit Schokolade überzogen. Innen bleiben sie herrlich saftig, und in einer Blechdose halten sie bis Weihnachten.',
 ['Eier mit Zucker und einer Prise Salz 5 Minuten schaumig schlagen. Zitronat und Orangeat sehr fein hacken.',
  'Haselnüsse, Mandeln, Lebkuchengewürz, Zitronenabrieb, Zitronat und Orangeat unter die Eiermasse rühren. 30 Minuten quellen lassen.',
  'Die Oblaten auf Bleche mit Backpapier legen und die Masse mit einem nassen Löffel gewölbt darauf streichen, einen schmalen Rand frei lassen.',
  'Bei 150 °C Ober-/Unterhitze 20–25 Minuten backen, sie sollen innen noch weich sein. Abkühlen lassen, mit geschmolzener Schokolade bestreichen und nach Belieben mit Mandeln verzieren.'],
 'Elisenlebkuchen: mit Schokolade oder mit Zuckerguss?','#elisenlebkuchen #lebkuchen #weihnachtsbäckerei #advent #omasrezepte',
 'Many round German Elisen gingerbread cookies (Elisenlebkuchen) on thin white wafer bases, domed and covered with a shiny dark chocolate glaze, some decorated with three blanched almond halves, piled on a vintage plate, one cookie cut in half in front showing the moist dark brown nutty inside and the thin white wafer at the bottom, a few whole hazelnuts beside the plate.'+PZ)

# =============================== OMAS KOCHTOPF (Do 10.12.) ===============================
P('OK',0,0,'OKBohneneintopf','Omas grüner Bohneneintopf','Bohneneintopf',['Schön deftig!','Wärmt von innen!','Wie bei Oma!'],
 ['500 g grüne Bohnen','600 g Kartoffeln','4 Mettenden','1 Zwiebel','1,2 l Gemüsebrühe','1 EL Butter','2 Zweige Bohnenkraut','Salz und Pfeffer'],
 ['1 EL Mehl zum Binden (wer mag)','Etwas Petersilie zum Bestreuen'],
 '4 Portionen','ca. 50 Minuten',
 'Omas grüner Bohneneintopf ist echtes Wohlfühlessen für kalte Tage: grüne Bohnen, Kartoffeln und Mettenden in einer kräftigen Brühe, gewürzt mit Bohnenkraut. Ein Topf, kaum Arbeit, und am nächsten Tag schmeckt er sogar noch besser.',
 ['Die Zwiebel würfeln und in einem großen Topf in der Butter glasig andünsten. Die Kartoffeln schälen und in Würfel schneiden, die Bohnen putzen und in Stücke brechen.',
  'Kartoffeln und Bohnen in den Topf geben, mit der Brühe aufgießen, das Bohnenkraut dazulegen und alles zugedeckt 20 Minuten köcheln lassen.',
  'Die Mettenden in Scheiben schneiden, dazugeben und weitere 10 Minuten ziehen lassen. Wer den Eintopf sämiger mag, rührt das Mehl mit etwas Wasser glatt und lässt es kurz mitkochen.',
  'Das Bohnenkraut herausnehmen, mit Salz und Pfeffer abschmecken und mit Petersilie bestreut servieren.'],
 'Bohneneintopf: mit Mettenden oder mit Rindfleisch?','#bohneneintopf #eintopf #hausmannskost #wintergericht #omasrezepte',
 'A big rustic enamel pot filled with a hearty German green bean stew with chunks of potato, cut green beans and slices of smoked sausage in a golden broth, a ladle in the pot, one full rustic bowl of the stew standing in front with a slice of sausage and green beans clearly visible, a little chopped parsley on top.'+PZ)

# =============================== HEISSLUFTHELD (Do 10.12.) ===============================
H(0,0,'HHHalloumi','Halloumi-Pommes aus dem Airfryer','Außen knusprig, innen weich:',['HALLOUMI-POMMES','AUS DEM AIRFRYER'],
 [Z('2 Packungen','Halloumi (je 225 g)','halloumi'),Z('3 EL','Mehl','mehl'),Z('1 TL','Paprikapulver','paprikapulver'),Z('1 EL','Olivenöl','olivenoel'),Z('150 g','Joghurt oder Skyr','skyr'),Z('1 Zehe','Knoblauch','knoblauch')],['1 TL Honig (wer mag)','Salz und Pfeffer für den Dip'],
 '4 Portionen als Snack','ca. 20 Minuten',
 'Halloumi-Pommes sind der Snack, den alle lieben: außen goldbraun und knusprig, innen weich und leicht salzig. Aus dem Airfryer brauchen sie kaum Öl, und mit einem Knoblauch-Dip sind sie in 20 Minuten auf dem Tisch.',
 ['Den Halloumi trocken tupfen und in fingerdicke Stifte schneiden. Mehl mit Paprikapulver mischen und die Stifte darin wenden.',
  'Die Stifte nebeneinander in den Korb legen, mit Olivenöl besprühen und im Airfryer bei 200 °C 8–10 Minuten goldbraun backen, nach der Hälfte einmal wenden.',
  'Für den Dip Joghurt mit gepresstem Knoblauch, Salz und Pfeffer verrühren. Die Halloumi-Pommes nach Belieben mit Honig beträufeln und sofort servieren.'],
 'Halloumi-Pommes: mit Knoblauch-Dip oder mit Honig?','#halloumi #airfryer #heißluftfritteuse #schnellerezepte',
 'A white plate with many golden brown crispy halloumi fries (thick sticks of fried halloumi cheese) in the foreground, one stick broken in half showing the soft white squeaky cheese inside, a small bowl of white garlic yogurt dip beside them on the plate, a few more halloumi fries lie inside the black non-stick drawer basket that is pulled out of the air fryer. The food is large and close to the camera. Exactly one air fryer is visible in the whole picture, there is no second appliance anywhere in the background.'+PH)
