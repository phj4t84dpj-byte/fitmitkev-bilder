# -*- coding: utf-8 -*-
# N11 – Nischenseiten Mo 7.12.2026. Kev 4.12., 10:22: „Heißluftheld und Omas Kochtopf 1 Bild am Tag“ → Kuchenherz 2 Bilder (12:00, 20:00) + Reel 18:45,
# Heißluftheld und Omas Kochtopf je 1 Bild um 12:00.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos: Hugging Face Inference (Qwen-Image) über Kevs HF-Guthaben
# (Kev 30.11.: „Mit Huggingface guthaben“), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N10 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-07']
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

# =============================== KUCHENHERZ (Mo 7.12.) ===============================
P('KH',0,0,'KHQuarkstollen','Omas Quarkstollen','Quarkstollen',['Ohne Hefe!','Saftig und buttrig!','Wie früher!'],
 ['500 g Mehl','1 Pck. Backpulver','250 g Magerquark','150 g Zucker','200 g Butter (weich)','2 Eier','200 g Rosinen','100 g gehackte Mandeln'],
 ['1 Pck. Vanillezucker, 1 Prise Salz','Abrieb von 1 Bio-Zitrone','Zum Bestreichen: 80 g Butter und Puderzucker'],
 '1 Stollen, ca. 20 Scheiben','ca. 1 Std. 15 Min.',
 'Stollen ohne Hefe und ohne Warten: Mit Quark im Teig wird er saftig und gelingt auch beim ersten Mal. Noch heiß mit Butter bestrichen und dick mit Puderzucker bestäubt, so wie er bei Oma in der Adventszeit auf dem Tisch stand.',
 ['Die Rosinen heiß abspülen und gut abtropfen lassen. Die weiche Butter mit Zucker, Vanillezucker und Salz schaumig rühren. Die Eier einzeln unterrühren, dann Quark und Zitronenabrieb.',
  'Mehl und Backpulver mischen und zügig unterkneten. Rosinen und Mandeln einarbeiten.',
  'Den Teig auf bemehlter Fläche zu einem länglichen Laib formen, der Länge nach leicht eindrücken und eine Seite überschlagen, so entsteht die Stollenform. Auf ein Blech mit Backpapier legen.',
  'Bei 175 °C Ober-/Unterhitze 55–60 Minuten backen, nach 30 Minuten mit Alufolie abdecken, wenn er zu dunkel wird. Noch heiß mit der geschmolzenen Butter bestreichen und dick mit Puderzucker bestäuben. Am besten 2 Tage in Folie durchziehen lassen.'],
 'Stollen: mit Rosinen oder lieber ohne?','#quarkstollen #stollen #advent #weihnachtsbäckerei #omasrezepte',
 'A German Christmas quark stollen loaf thickly dusted with white powdered sugar on a wooden board, two thick slices cut off and lying in front, showing the moist pale crumb with raisins and chopped almonds.'+PZ)
P('KH',0,1,'KHHaselnussmakronen','Omas Haselnussmakronen','Haselnussmakronen',['Nur 3 Zutaten!','Außen knusprig!','Innen weich!'],
 ['3 Eiweiß','200 g Zucker','300 g gem. Haselnüsse','ca. 40 ganze Haselnüsse'],
 ['1 Prise Salz','ca. 40 Papierförmchen oder Backoblaten (wer mag)'],
 'ca. 40 Stück, 2 Backbleche','ca. 35 Minuten',
 'Eiweiß, Zucker, Haselnüsse: Mehr braucht es nicht für die Makronen, die auf keinem Plätzchenteller fehlen dürfen. Außen zart knusprig, innen weich und nussig, und in einer halben Stunde fertig.',
 ['Das Eiweiß mit einer Prise Salz steif schlagen. Den Zucker langsam einrieseln lassen und weiterschlagen, bis die Masse glänzt.',
  'Die gemahlenen Haselnüsse vorsichtig unterheben.',
  'Mit zwei Teelöffeln kleine Häufchen auf Bleche mit Backpapier setzen (wer mag: in kleine Papierförmchen oder auf Backoblaten) und je eine ganze Haselnuss in die Mitte drücken.',
  'Bei 150 °C Ober-/Unterhitze 20–25 Minuten backen. Die Makronen sollen innen noch weich sein und werden beim Auskühlen auf dem Blech fest.'],
 'Makronen: lieber mit Haselnuss oder mit Kokos?','#haselnussmakronen #makronen #plätzchen #weihnachtsbäckerei #omasrezepte',
 'Many rustic German Christmas hazelnut meringue cookies (Haselnussmakronen): small irregular craggy mounds of baked ground-hazelnut meringue with a matte, cracked light brown surface, each with one whole hazelnut pressed into the top and each sitting on a small round white wafer paper, piled on a vintage plate, a few lying on the cloth in front. They are single rough mounds, not French macarons: no sandwich cookies, no filling, no smooth shiny shells.'+PZ)

# =============================== OMAS KOCHTOPF (Mo 7.12.) ===============================
P('OK',0,0,'OKSpinatEi','Omas Rahmspinat mit Spiegelei und Kartoffeln','Spinat mit Ei',['Wie in der Kindheit!','In 25 Minuten fertig!','Nur wenige Zutaten!'],
 ['800 g kleine Kartoffeln','600 g Blattspinat (TK)','1 Zwiebel','1 Knoblauchzehe','150 ml Sahne','4 Eier','2 EL Butter','Muskat, Salz, Pfeffer'],
 [],
 '4 Portionen','ca. 25 Minuten',
 'Spinat, Spiegelei und Kartoffeln: Das Essen, das es früher mindestens einmal in der Woche gab und das bis heute alle am Tisch glücklich macht. Schnell, günstig und mit einem Klecks Sahne im Spinat so cremig wie bei Oma.',
 ['Die Kartoffeln gründlich waschen (wer mag, schält sie) und in Salzwasser etwa 20 Minuten gar kochen.',
  'Zwiebel und Knoblauch fein würfeln und in 1 EL Butter glasig dünsten. Den gefrorenen Spinat dazugeben und zugedeckt bei mittlerer Hitze auftauen lassen.',
  'Die Sahne einrühren, 3–4 Minuten cremig einkochen und kräftig mit Salz, Pfeffer und frisch geriebenem Muskat abschmecken.',
  'Die Eier in der restlichen Butter zu Spiegeleiern braten. Spinat, Kartoffeln und Spiegeleier zusammen anrichten.'],
 'Spinat mit Ei: geliebt oder als Kind gehasst?','#spinat #spiegelei #hausmannskost #kindheit #omasrezepte',
 'A vintage plate with a large portion of smooth creamy pureed green creamed spinach (German Rahmspinat, saucy and finely chopped, no whole leaves), two fried eggs sunny side up with bright yellow yolks on top of the spinach, and three peeled pale yellow boiled potatoes without skin next to it.'+PZ)

# =============================== HEISSLUFTHELD (Mo 7.12.) ===============================
H(0,0,'HHGnocchi','Knusprige Gnocchi aus dem Airfryer','Außen kross, innen weich:',['KNUSPRIGE GNOCCHI','AUS DEM AIRFRYER'],
 [Z('500 g','Gnocchi (Kühlregal)','gnocchi'),Z('1 EL','Olivenöl','olivenoel'),Z('30 g','Parmesan','parmesan'),Z('1 Zehe','Knoblauch','knoblauch'),Z('1 TL','Italienische Kräuter','italienische_kraeuter')],['Salz und Pfeffer','Frischer Thymian zum Garnieren (wer mag)','Dazu: ein Dip nach Wahl'],
 '2 Portionen','ca. 15 Minuten',
 'Gnocchi müssen nicht ins Wasser: Im Airfryer werden sie außen richtig kross und bleiben innen weich. Als Snack mit Dip, zum Salat oder einfach pur mit Parmesan, in einer Viertelstunde fertig.',
 ['Die Gnocchi direkt aus der Packung (nicht vorkochen) mit Olivenöl, dem gepressten Knoblauch, den Kräutern, Salz und Pfeffer mischen.',
  'In den Korb geben, er sollte nicht zu voll sein, und im Airfryer bei 200 °C 10–12 Minuten backen. Nach der Hälfte der Zeit einmal kräftig schütteln.',
  'Heiß mit dem frisch geriebenen Parmesan bestreuen und sofort servieren.'],
 'Gnocchi: lieber knusprig aus dem Airfryer oder klassisch aus dem Topf?','#gnocchi #airfryer #heißluftfritteuse #schnellerezepte',
 'A white bowl filled with golden brown crispy roasted gnocchi sprinkled with finely grated parmesan and dried green herbs in the foreground, more crispy gnocchi lie inside the black non-stick drawer basket that is pulled out of the air fryer. The food is large and close to the camera. Exactly one air fryer is visible in the whole picture, there is no second appliance anywhere in the background.'+PH)
