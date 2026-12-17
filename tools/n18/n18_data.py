# -*- coding: utf-8 -*-
# N18 – Nischenseiten Mo 14.12.2026. Kev 4.12., 10:22: „Heißluftheld und Omas Kochtopf 1 Bild am Tag“ → Kuchenherz 2 Bilder (12:00, 20:00) + Reel 18:45,
# Heißluftheld und Omas Kochtopf je 1 Bild um 12:00.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos: Hugging Face Inference (Qwen-Image) über Kevs HF-Guthaben
# (Kev 30.11.: „Mit Huggingface guthaben“), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N16 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-14']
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



# =============================== KUCHENHERZ (Mo 14.12.) ===============================
P('KH',0,0,'KHSandkuchen','Omas Sandkuchen','Sandkuchen',['Schön feinporig!','Mit Zuckerguss!','Wie bei Oma!'],
 ['250 g Butter','250 g Zucker','4 Eier','150 g Mehl','150 g Speisestärke','1 TL Backpulver','1 Pck. Vanillezucker','150 g Puderzucker'],
 ['1 Prise Salz','2–3 EL Zitronensaft'],
 '1 Kastenform (30 cm), ca. 16 Scheiben','ca. 75 Minuten + Abkühlzeit',
 'Omas Sandkuchen: ein feinporiger, zarter Rührkuchen aus der Kastenform, der auf der Zunge fast zerfällt. Das Geheimnis ist die Speisestärke im Teig. Obendrauf ein dünner Zitronenguss, fertig ist der Klassiker für die Kaffeetafel.',
 ['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und eine Kastenform fetten und mit Mehl ausstäuben.',
  'Die weiche Butter mit Zucker, Vanillezucker und Salz mindestens 5 Minuten hell und cremig schlagen. Die Eier einzeln jeweils 30 Sekunden unterrühren.',
  'Mehl, Speisestärke und Backpulver mischen, darübersieben und kurz unterheben. Den Teig in die Form füllen und 55–60 Minuten backen (Stäbchenprobe).',
  'Den Kuchen 10 Minuten in der Form ruhen lassen, stürzen und auskühlen lassen. Puderzucker mit Zitronensaft zu einem dicken Guss rühren und über den Kuchen ziehen.'],
 'Sandkuchen: mit Guss oder nur mit Puderzucker bestäubt?','#sandkuchen #rührkuchen #kaffeetafel #backen #omasrezepte',
 'A golden German sand cake (Sandkuchen) baked in a loaf pan, lying on a vintage wooden cutting board, the top with a thin white lemon glaze dripping down the sides, three slices cut and lying in front clearly showing the very fine pale yellow tender crumb with a golden crust, a lemon half beside the board, no fruit pieces, no chocolate, no nuts, no marble swirl.'+PZ)
P('KH',0,1,'KHHusarenkrapfen','Omas Husarenkrapfen','Husarenkrapfen',['Mit Marmelade!','Zart & mürbe!','Wie bei Oma!'],
 ['200 g Mehl','130 g Butter','70 g Zucker','2 Eigelb','1 Pck. Vanillezucker','100 g rotes Gelee'],
 ['1 Prise Salz','Puderzucker zum Bestäuben'],
 'ca. 35 Stück, 2 Backbleche','ca. 45 Minuten + Kühlzeit',
 'Omas Husarenkrapfen: kleine, mürbe Butterplätzchen mit einer Mulde in der Mitte, gefüllt mit rotem Gelee, am liebsten Johannisbeere, und zart mit Puderzucker bestäubt. Sie gehören auf jeden bunten Teller und sind ganz ohne Ausstecher gemacht.',
 ['Mehl, Zucker, Vanillezucker, Salz, die kalte Butter in Stücken und das Eigelb rasch zu einem glatten Mürbeteig verkneten und 30 Minuten kalt stellen.',
  'Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Aus dem Teig etwa 35 walnussgroße Kugeln formen und auf zwei Backbleche mit Backpapier setzen.',
  'Mit dem Stiel eines Kochlöffels in jede Kugel eine Mulde drücken und die Plätzchen 12–14 Minuten hell backen.',
  'Das Gelee leicht erwärmen, glatt rühren und mit einem Teelöffel in die noch warmen Mulden füllen. Auskühlen lassen und mit Puderzucker bestäuben.'],
 'Husarenkrapfen: mit Johannisbeere oder mit Aprikose?','#husarenkrapfen #plätzchen #weihnachtsbäckerei #backen #omasrezepte',
 'Many small round golden German butter cookies (Husarenkrapfen), each with a round hollow in the middle filled with shiny bright red redcurrant jelly, lightly dusted with powdered sugar around the edges, arranged on a vintage plate and a few lying on the cloth in front, no chocolate, no heart cutouts, no sandwich cookies, no nuts.'+PZ)

# =============================== OMAS KOCHTOPF (Mo 14.12.) ===============================
P('OK',0,0,'OKKaeseLauchSuppe','Omas Käse-Lauch-Suppe','Käse-Lauch-Suppe',['Für die ganze Familie!','Schön cremig!','Wie bei Oma!'],
 ['500 g Hackfleisch','3 Stangen Lauch','1 Zwiebel','1 l Gemüsebrühe','200 g Schmelzkäse','200 g Sahne','1 EL Öl','Salz und Pfeffer'],
 ['1 Prise Muskat','Etwas Schnittlauch','Baguette zum Servieren'],
 '4–6 Portionen, großer Topf','ca. 40 Minuten',
 'Omas Käse-Lauch-Suppe: würziges Hackfleisch, viel Lauch und eine cremige Brühe mit geschmolzenem Käse. Die Suppe für jede Feier, die sich gut vorbereiten lässt und am nächsten Tag noch besser schmeckt. Dazu frisches Baguette.',
 ['Den Lauch putzen, längs halbieren, gründlich waschen und in feine Ringe schneiden. Die Zwiebel fein würfeln.',
  'Das Hackfleisch im Öl in einem großen Topf krümelig braten, die Zwiebel kurz mitbraten und mit Salz und Pfeffer würzen.',
  'Den Lauch dazugeben, 5 Minuten mitdünsten, mit der Brühe ablöschen und 15 Minuten köcheln lassen.',
  'Schmelzkäse und Sahne einrühren, bis der Käse geschmolzen ist, und mit Salz, Pfeffer und Muskat abschmecken. Mit Schnittlauch servieren.'],
 'Käse-Lauch-Suppe: mit Baguette oder pur?','#käselauchsuppe #suppe #partyrezept #hausmannskost #omasrezepte',
 'A large rustic vintage ceramic soup pot and in front a deep vintage soup bowl filled with creamy pale yellow German cheese and leek soup with browned minced meat and many thin bright green leek rings, sprinkled with chopped chives, a few slices of crusty baguette on the cloth beside the bowl, a spoon in the bowl.'+PZ)

# =============================== HEISSLUFTHELD (Mo 14.12.) ===============================
H(0,0,'HHSchinkenKaeseTaschen','Schinken-Käse-Taschen aus dem Airfryer','Knusprig & käsig:',['SCHINKEN-KÄSE-','TASCHEN'],
 [Z('1 Rolle','Blätterteig (275 g)','blaetterteig'),Z('100 g','Kochschinken','kochschinken'),Z('100 g','Reibekäse','reibekaese'),Z('2 EL','Schmand','schmand'),Z('1 Stück','Ei','ei'),Z('1 EL','Schnittlauch','schnittlauch')],['Salz und Pfeffer'],
 '8 Taschen','ca. 25 Minuten',
 'Schinken-Käse-Taschen aus dem Airfryer: knuspriger Blätterteig, gefüllt mit Kochschinken, Käse und einem Klecks Schmand. Außen goldbraun und blättrig, innen zieht der Käse Fäden. Perfekt als Snack, zum Brunch oder für die Party.',
 ['Den Blätterteig ausrollen und in 8 Quadrate schneiden. Den Schinken würfeln und mit Käse, Schmand, Schnittlauch, Salz und Pfeffer mischen.',
  'Die Füllung jeweils auf eine Hälfte der Quadrate geben, den Teig zu Dreiecken zusammenklappen und die Ränder mit einer Gabel fest andrücken.',
  'Das Ei verquirlen und die Taschen damit bestreichen.',
  'Die Taschen mit etwas Abstand in den Korb legen und im Airfryer bei 180 °C 10–12 Minuten goldbraun backen.'],
 'Blätterteig-Taschen: herzhaft oder süß?','#blätterteig #airfryer #heißluftfritteuse #snack',
 'A white plate with several golden brown crispy puff pastry triangle turnovers with fork-pressed edges, one cut open in front showing pink ham pieces and stretchy melted cheese, sprinkled with chopped chives, a few more turnovers lie in the air fryer basket behind.'+PH)
