# -*- coding: utf-8 -*-
# N13 – Nischenseiten Mi 9.12.2026. Kev 4.12., 10:22: „Heißluftheld und Omas Kochtopf 1 Bild am Tag“ → Kuchenherz 2 Bilder (12:00, 20:00) + Reel 18:45,
# Heißluftheld und Omas Kochtopf je 1 Bild um 12:00.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos: Hugging Face Inference (Qwen-Image) über Kevs HF-Guthaben
# (Kev 30.11.: „Mit Huggingface guthaben“), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N12 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-09']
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

# =============================== KUCHENHERZ (Mi 9.12.) ===============================
P('KH',0,0,'KHEierschecke','Omas Eierschecke','Eierschecke',['Drei Schichten!','Schön saftig!','Wie in Sachsen!'],
 ['250 g Mehl','100 g Butter','200 g Zucker','3 Eier','750 g Quark','2 Pck. Vanillepudding-Pulver','500 ml Milch','1 TL Backpulver'],
 ['1 Prise Salz','Abrieb von ½ Zitrone'],
 '1 Springform (26 cm), 12 Stücke','ca. 1 Std. 30 Min. + Kühlzeit',
 'Eierschecke ist Omas Kuchen aus Sachsen: unten ein dünner Boden, in der Mitte cremiger Quark und obendrauf die goldene Eierschicht, die beim Backen ganz fluffig aufgeht. Am besten schmeckt sie einen Tag später.',
 ['Für den Boden Mehl, Backpulver, 50 g weiche Butter, 50 g Zucker, 1 Ei und eine Prise Salz verkneten, in eine gefettete Springform drücken und einen 3 cm hohen Rand formen.',
  'Für die Quarkschicht Quark, 100 g Zucker, 1 Päckchen Puddingpulver, 1 Ei, 250 ml Milch und den Zitronenabrieb glatt rühren und auf den Boden geben.',
  'Für die Schecke die restliche Milch mit dem zweiten Puddingpulver und 50 g Zucker zu einem Pudding kochen, die restliche Butter unterrühren und kurz abkühlen lassen. Das letzte Ei trennen, das Eigelb unter den Pudding rühren, das Eiweiß steif schlagen und unterheben.',
  'Die Schecke auf der Quarkschicht verstreichen und bei 170 °C Ober-/Unterhitze 60–70 Minuten goldbraun backen. In der Form auskühlen lassen.'],
 'Eierschecke: Kennst du sie, oder ist sie bei euch unbekannt?','#eierschecke #käsekuchen #kuchen #backen #omasrezepte',
 'A round German three-layer cake (Eierschecke) with a golden brown fluffy top, on a vintage cake plate, one large slice cut out and lying in front on a small vintage plate clearly showing the three layers from the side: a thin golden shortcrust base, a thick creamy white quark layer and a fluffy pale yellow custard layer with a golden brown top, a cake server beside the plate.'+PZ)
P('KH',0,1,'KHPfeffernuesse','Omas Pfeffernüsse','Pfeffernüsse',['Schön weich!','Mit Zuckerguss!','Wie früher!'],
 ['250 g Mehl','125 g Honig','75 g Zucker','1 Ei','30 g Butter','2 TL Lebkuchengewürz','1 TL Backpulver','200 g Puderzucker'],
 ['1 Prise Salz','3–4 EL Zitronensaft oder Wasser für den Guss','Zimtstange und Sternanis zum Dekorieren (wer mag)'],
 'ca. 40 Stück, 2 Backbleche','ca. 40 Min. + 1 Std. Kühlzeit',
 'Pfeffernüsse gehören in jede Plätzchendose: weich, würzig und mit einer dicken weißen Zuckerglasur. Der Honig hält sie schön saftig, und in einer Blechdose werden sie nach ein paar Tagen sogar noch weicher.',
 ['Honig, Zucker und Butter in einem Topf erwärmen, bis alles geschmolzen ist, und lauwarm abkühlen lassen.',
  'Mehl, Lebkuchengewürz, Backpulver und Salz mischen. Die Honigmasse und das Ei dazugeben und zu einem glatten Teig verkneten. 1 Stunde kalt stellen.',
  'Aus dem Teig walnussgroße Kugeln formen, auf Bleche mit Backpapier setzen und bei 180 °C Ober-/Unterhitze 10–12 Minuten backen.',
  'Puderzucker mit Zitronensaft oder Wasser zu einem dicken Guss rühren, die noch warmen Pfeffernüsse darin wenden und auf einem Gitter trocknen lassen.'],
 'Pfeffernüsse: lieber weich oder knusprig?','#pfeffernüsse #plätzchen #weihnachtsbäckerei #advent #omasrezepte',
 'Many small round domed German spice cookies (Pfeffernüsse) completely coated with a thick shiny white sugar glaze, piled high on a vintage plate, a few lying on the linen cloth in front, one broken in half showing the soft dark brown spiced crumb inside, a cinnamon stick and two star anise beside the plate.'+PZ)

# =============================== OMAS KOCHTOPF (Mi 9.12.) ===============================
P('OK',0,0,'OKRouladen','Omas Rinderrouladen mit Rotkohl und Klößen','Rinderrouladen',['Mit Gurke!','Dunkle Soße!','Wie sonntags!'],
 ['4 Rinderrouladen','4 TL Senf','8 Scheiben Bacon','2 Gewürzgurken','2 Zwiebeln','2 EL Tomatenmark','300 ml Rotwein','500 ml Rinderfond'],
 ['2 EL Öl, Salz, Pfeffer','1 EL Speisestärke','Dazu: Rotkohl und Kartoffelklöße'],
 '4 Portionen','ca. 2 Std.',
 'Rinderrouladen sind Omas Sonntagsessen: zartes Rindfleisch mit Senf, Speck, Gurke und Zwiebel gerollt und über zwei Stunden in einer dunklen Rotweinsoße geschmort. Dazu Rotkohl und Klöße, und die ganze Familie sitzt am Tisch.',
 ['Die Rouladen flach klopfen, salzen, pfeffern und dünn mit Senf bestreichen. Mit je 2 Scheiben Bacon, einem Viertel der in Streifen geschnittenen Gurken und etwas Zwiebel belegen, aufrollen und mit Rouladennadeln feststecken.',
  'Das Öl in einem Bräter erhitzen und die Rouladen rundherum kräftig anbraten. Herausnehmen, die restliche Zwiebel und das Tomatenmark im Bräter anrösten.',
  'Mit Rotwein ablöschen, den Fond angießen, die Rouladen wieder hineinlegen und zugedeckt bei kleiner Hitze 1,5–2 Stunden schmoren.',
  'Die Rouladen herausnehmen, die Soße mit der in wenig Wasser angerührten Stärke binden und abschmecken. Mit Rotkohl und Klößen servieren.'],
 'Rouladen: mit Klößen oder mit Salzkartoffeln?','#rouladen #rinderrouladen #sonntagsessen #hausmannskost #omasrezepte',
 'A vintage white plate with two braised German beef roulades (Rinderrouladen) covered in dark glossy brown gravy, one roulade cut open in front showing the spiral of beef with bacon, gherkin and onion inside, beside it a portion of purple red cabbage and two round potato dumplings, a small gravy boat beside the plate.'+PZ)

# =============================== HEISSLUFTHELD (Mi 9.12.) ===============================
H(0,0,'HHMozzaSticks','Mozzarella-Sticks aus dem Airfryer','Außen knusprig, innen flüssig:',['MOZZARELLA-STICKS','AUS DEM AIRFRYER'],
 [Z('250 g','Mozzarella (am Stück)','mozzarella_light'),Z('2 Stück','Eier','ei'),Z('50 g','Mehl','mehl'),Z('100 g','Semmelbrösel','semmelbroesel'),Z('1 TL','Italienische Kräuter','italienische_kraeuter'),Z('200 ml','Tomatensoße zum Dippen','tomatensauce')],['Salz und Pfeffer','1 EL Öl zum Besprühen'],
 'ca. 16 Sticks','ca. 50 Minuten',
 'Mozzarella-Sticks kennt jeder vom Imbiss, und aus dem Airfryer werden sie genauso knusprig, nur ohne Fettbad: außen goldbraun, innen zieht der Käse lange Fäden. Dazu eine warme Tomatensoße zum Dippen.',
 ['Den Mozzarella in 16 fingerdicke Sticks schneiden. Die Eier mit Salz und Pfeffer verquirlen, die Semmelbrösel mit den Kräutern mischen.',
  'Die Sticks erst in Mehl, dann im Ei und in den Bröseln wenden, noch einmal durch Ei und Brösel ziehen und 30 Minuten ins Gefrierfach legen. So läuft der Käse beim Backen nicht aus.',
  'Die Sticks in den Korb legen, leicht mit Öl besprühen und im Airfryer bei 200 °C 6–7 Minuten goldbraun backen. Sofort mit warmer Tomatensoße servieren.'],
 'Mozzarella-Sticks: mit Tomatensoße oder mit Knoblauch-Dip?','#mozzarellasticks #airfryer #heißluftfritteuse #schnellerezepte',
 'A white plate with many golden brown crispy breaded mozzarella sticks in the foreground, one stick broken in half and pulled apart with long strings of melted white cheese, a small bowl of warm red tomato dipping sauce beside them on the plate, a few more mozzarella sticks lie inside the black non-stick drawer basket that is pulled out of the air fryer. The food is large and close to the camera. Exactly one air fryer is visible in the whole picture, there is no second appliance anywhere in the background.'+PH)
