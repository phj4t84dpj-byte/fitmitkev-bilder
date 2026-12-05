# -*- coding: utf-8 -*-
# N10 – Nischenseiten So 6.12.2026 (Nikolaus, 2. Advent). Kev 4.12., 10:22: „Heißluftheld und Omas Kochtopf 1 Bild am Tag“ → Kuchenherz 2 Bilder (12:00, 20:00) + Reel 18:45,
# Heißluftheld und Omas Kochtopf je 1 Bild um 12:00.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos: Hugging Face Inference (Qwen-Image) über Kevs HF-Guthaben
# (Kev 30.11.: „Mit Huggingface guthaben“), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N9.
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-06']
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

# =============================== KUCHENHERZ (So 6.12.) ===============================
P('KH',0,0,'KHStutenkerl','Omas Stutenkerle','Stutenkerle',['Zum Nikolaus!','Fluffiger Hefeteig!','Wie früher!'],
 ['500 g Mehl','1 Würfel Hefe (42 g)','250 ml lauwarme Milch','80 g Zucker','80 g weiche Butter','1 Ei','1 Prise Salz'],
 ['Zum Bestreichen: 1 Eigelb, 2 EL Milch','Zum Verzieren: Rosinen'],
 '6 Stück','ca. 45 Minuten + 1 Std. 15 Min. Gehzeit',
 'Am Nikolaustag gehört er auf den Teller: der Stutenkerl aus fluffigem, süßem Hefeteig, je nach Gegend auch Weckmann genannt. Mit Rosinenaugen und goldbraun gebacken, so wie früher vom Bäcker.',
 ['Die Milch lauwarm erwärmen und die Hefe mit 1 TL Zucker darin auflösen. Mehl, restlichen Zucker und Salz mischen, Hefemilch, weiche Butter und Ei dazugeben und alles etwa 8 Minuten zu einem glatten Teig kneten.',
  'Den Teig zugedeckt an einem warmen Ort 1 Stunde gehen lassen, bis er sich verdoppelt hat.',
  'Den Teig in 6 Stücke teilen. Jedes Stück zu einer länglichen Rolle formen, oben einen Kopf abdrehen, mit einem Messer Arme und Beine einschneiden und etwas auseinanderziehen. Auf zwei Bleche mit Backpapier legen und 15 Minuten gehen lassen.',
  'Eigelb mit Milch verquirlen und die Stutenkerle damit bestreichen. Rosinen als Augen und Knöpfe fest in den Teig drücken. Bei 180 °C Ober-/Unterhitze 15–18 Minuten goldbraun backen.'],
 'Stutenkerl, Weckmann oder Klausenmann: Wie heißt er bei euch?','#stutenkerl #weckmann #nikolaus #hefeteig #omasrezepte',
 'Three golden brown German Stutenkerl sweet yeast bread men (plump Weckmann figures with a round head, two short arms and two legs) lying side by side on a rustic wooden board, shiny egg wash glaze, soft fluffy yeast dough. Each figure has two small dark shriveled raisins as eyes and three small dark shriveled raisins in a row down the belly, pressed into the dough. No mouths, no smiles, no chocolate, no candy buttons, no icing, no pipes.'+PZ)
P('KH',0,1,'KHSchwarzWeiss','Omas Schwarz-Weiß-Gebäck','Schwarz-Weiß-Gebäck',['Mürbe und buttrig!','Ein Teig, zwei Farben!','Wie früher!'],
 ['300 g Mehl','200 g Butter (kalt)','100 g Puderzucker','1 Ei','1 Pck. Vanillezucker','20 g Backkakao','1 EL Milch'],
 ['1 Prise Salz'],
 'ca. 50 Stück, 2 Backbleche','ca. 45 Minuten + 1 Std. 30 Min. Kühlzeit',
 'Schnecken, Schachbrett und Taler: Schwarz-Weiß-Gebäck sieht nach viel Arbeit aus und ist doch ganz einfach. Ein heller und ein dunkler Mürbeteig, mehr braucht es nicht für den hübschesten Platz auf dem Plätzchenteller.',
 ['Das Ei trennen. Mehl, Puderzucker, Vanillezucker und Salz mischen. Die kalte Butter in Stücken und das Eigelb dazugeben und alles rasch zu einem glatten Teig verkneten.',
  'Den Teig halbieren und unter eine Hälfte Kakao und Milch kneten. Beide Teige in Folie gewickelt 1 Stunde kalt stellen.',
  'Für Schnecken beide Teige zu gleich großen Rechtecken (etwa 3 mm dick) ausrollen, den hellen Teig dünn mit Eiweiß bestreichen, den dunklen darauflegen und fest aufrollen. Für das Schachbrett je zwei helle und zwei dunkle Stränge versetzt mit Eiweiß zusammensetzen. Die Rollen 30 Minuten kalt stellen.',
  'Die Rollen in 5 mm dicke Scheiben schneiden, auf Bleche mit Backpapier legen und bei 180 °C Ober-/Unterhitze 10–12 Minuten backen. Die Plätzchen sollen hell bleiben.'],
 'Schwarz-Weiß-Gebäck: lieber Schnecke oder Schachbrett?','#schwarzweißgebäck #plätzchen #weihnachtsbäckerei #omasrezepte',
 'Many German black-and-white shortbread cookies (Schwarz-Weiß-Gebäck) in spiral pinwheel and checkerboard patterns made of pale vanilla and dark cocoa shortcrust dough, piled on a vintage plate, a few lying on the cloth in front.'+PZ)

# =============================== OMAS KOCHTOPF (So 6.12.) ===============================
P('OK',0,0,'OKSchmorbraten','Omas Rinderschmorbraten mit Rotkohl und Klößen','Schmorbraten',['Der Sonntagsbraten!','Butterzart geschmort!','Mit viel Soße!'],
 ['1,2 kg Rinderbraten','2 Zwiebeln, 2 Karotten','150 g Knollensellerie','2 EL Tomatenmark','250 ml Rotwein','500 ml Rinderbrühe','2 Lorbeerblätter','2 EL Butterschmalz'],
 ['Salz, Pfeffer, 1 EL Speisestärke','Dazu: Rotkohl und Kartoffelklöße'],
 '6 Portionen','ca. 3 Stunden',
 'Sonntags roch es bei Oma schon morgens nach Braten: Rindfleisch, stundenlang geschmort, bis es von der Gabel fällt, dazu eine dunkle Soße, Rotkohl und Klöße. Ein Essen, für das sich die ganze Familie gern an den Tisch setzt.',
 ['Das Fleisch (am besten aus Schulter oder Keule) trocken tupfen, kräftig salzen und pfeffern. Butterschmalz in einem Bräter erhitzen, den Braten rundherum dunkel anbraten und herausnehmen.',
  'Zwiebeln, Karotten und Sellerie grob würfeln und im Bratfett anrösten. Das Tomatenmark kurz mitrösten, mit Rotwein ablöschen und einkochen lassen.',
  'Brühe und Lorbeer dazugeben, das Fleisch wieder einlegen und zugedeckt bei 160 °C Ober-/Unterhitze im Ofen etwa 2,5 Stunden schmoren. Zwischendurch einmal wenden.',
  'Den Braten herausnehmen und warm halten. Die Soße durch ein Sieb gießen, aufkochen und mit der in etwas kaltem Wasser angerührten Stärke binden. Das Fleisch in Scheiben schneiden und mit Soße, Rotkohl und Klößen servieren.'],
 'Sonntagsbraten: mit Klößen, Spätzle oder Salzkartoffeln?','#schmorbraten #sonntagsbraten #hausmannskost #omasrezepte',
 'A vintage plate with three thick slices of tender braised beef pot roast covered with glossy dark brown gravy, next to them braised red cabbage and two round potato dumplings, a small gravy boat with more dark gravy behind.'+PZ)

# =============================== HEISSLUFTHELD (So 6.12.) ===============================
H(0,0,'HHToastHawaii','Toast Hawaii aus dem Airfryer','Wie früher bei Oma:',['TOAST HAWAII','AUS DEM AIRFRYER'],
 [Z('4 Scheiben','Toastbrot','toastbrot'),Z('4 Scheiben','Kochschinken','kochschinken'),Z('4 Scheiben','Käse (z. B. Gouda)','kaesescheiben'),Z('4 Scheiben','Ananas (Dose)','ananas'),Z('1 EL','Butter','butter')],['4 Cocktailkirschen','Etwas Paprikapulver zum Bestreuen'],
 '4 Stück für 2 Personen','ca. 10 Minuten',
 'Der Klassiker aus Omas Küche, nur schneller: Toast Hawaii wird im Airfryer in fünf Minuten goldbraun, der Käse zieht Fäden und das Brot bleibt unten knusprig. Ganz ohne den Ofen vorzuheizen.',
 ['Die Toastscheiben dünn mit Butter bestreichen. Die Ananasscheiben gut abtropfen lassen und trocken tupfen.',
  'Jede Scheibe Toast mit Schinken, einer Scheibe Käse und obenauf einer Ananasscheibe belegen. So hält die Ananas den Käse fest und der Luftstrom weht ihn nicht weg.',
  'Die Toasts nebeneinander in den Korb legen (je nach Größe in zwei Runden) und im Airfryer bei 180 °C 5–6 Minuten backen, bis der Käse geschmolzen ist und die Ananas leicht Farbe hat.',
  'Je eine Cocktailkirsche in die Mitte setzen, mit etwas Paprikapulver bestreuen und sofort servieren.'],
 'Toast Hawaii: mit Cocktailkirsche oder ohne?','#toasthawaii #airfryer #heißluftfritteuse #schnellerezepte',
 'A white plate with two Toast Hawaii in the foreground: each is a slice of toasted white bread topped with a slice of cooked ham, a pineapple ring and on top a slice of melted golden-brown bubbly cheese that covers the pineapple and runs over the edges, with one bright red cocktail cherry in the center on top of the cheese. Two more Toast Hawaii with melted cheese lie inside the pulled-out drawer basket. The food is large and close to the camera. Only one single air fryer in the picture, smaller in the background.'+PH)
