# -*- coding: utf-8 -*-
# N25 – Nischenseiten Mo 21.12.2026. Kev 4.12., 10:22: „Heißluftheld und Omas Kochtopf 1 Bild am Tag“ → Kuchenherz 2 Bilder (12:00, 20:00) + Reel 18:45,
# Heißluftheld und Omas Kochtopf je 1 Bild um 12:00.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos heute alle über Higgsfield (gpt_image_2_6, je 0,75 Credits; Qwen malte zuletzt Eier und Croissants dazu), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N24 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-21']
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







# =============================== KUCHENHERZ (Mo 21.12.) ===============================
P('KH',0,0,'KHStollen','Omas Butterstollen','Butterstollen',['Wie bei Oma!','Saftig & mürbe!','Zu Weihnachten!'],
 ['500 g Mehl','1 Würfel Hefe','200 ml Milch','80 g Zucker','250 g Butter','250 g Rosinen','100 g Mandeln','+ Puderzucker'],
 ['1 Pck. Vanillezucker, 1 Prise Salz','1 TL Stollengewürz, Abrieb von 1 Zitrone','2 EL Rum oder Orangensaft, 50 g Butter zum Bestreichen'],
 '1 Stollen, ca. 20 Scheiben','ca. 3 Stunden (mit Gehzeit)',
 'Omas Butterstollen für die Weihnachtstage: ein mürber Hefeteig mit viel Butter, saftigen Rosinen und Mandeln, nach dem Backen mit Butter bestrichen und dick mit Puderzucker bestäubt. Gut eingewickelt hält er sich zwei Wochen und schmeckt nach ein paar Tagen sogar noch besser.',
 ['Die Rosinen am Vorabend in Rum oder Orangensaft einweichen. Die Hefe in der lauwarmen Milch mit 1 TL Zucker auflösen.',
  'Mehl, restlichen Zucker, Vanillezucker, Salz, Stollengewürz und Zitronenabrieb mischen. Hefemilch und die weiche Butter dazugeben und 8–10 Minuten zu einem glatten Teig kneten. Zugedeckt 1 Stunde an einem warmen Ort gehen lassen.',
  'Rosinen und Mandeln kurz unterkneten. Den Teig zu einem Oval (ca. 30 cm) ausrollen, eine Längsseite etwas dünner rollen und überschlagen, sodass die typische Stollenform entsteht. Auf einem Blech mit Backpapier noch 30 Minuten gehen lassen.',
  'Bei 170 °C Ober-/Unterhitze 50–60 Minuten backen. Noch heiß mit der geschmolzenen Butter bestreichen und dick mit Puderzucker bestäuben. Abkühlen lassen und gut einwickeln.'],
 'Stollen: lieber frisch oder erst nach ein paar Tagen?','#stollen #butterstollen #weihnachtsbäckerei #backen #omasrezepte',
 'A classic German Christmas stollen loaf on a vintage plate: a long oval loaf with the typical folded ridge shape, completely covered with a thick white layer of powdered sugar, the front end cut into three thick slices lying in front clearly showing a soft pale yellow crumb densely studded with dark raisins and chopped almonds, no marzipan core, no candied cherries, no glaze, no glasses.'+PZ)
P('KH',0,1,'KHSchokokuss','Omas Schokokuss-Torte ohne Backen','Schokokuss-Torte',['Ohne Backen!','Wie bei Oma!','Kinder lieben sie!'],
 ['200 g Butterkekse','100 g Butter','12 Schokoküsse','500 g Quark','400 g Sahne','2 Pck. Sahnesteif','1 Dose Mandarinen'],
 ['1 Pck. Vanillezucker','Etwas Kakao zum Bestäuben'],
 '1 Springform 26 cm, 12 Stücke','ca. 30 Minuten + 4 Stunden Kühlzeit',
 'Omas Schokokuss-Torte, ganz ohne Backen: ein Keksboden, darauf eine fluffige Quark-Sahne-Creme mit Schokoküssen und Mandarinen, und obendrauf ein Kranz aus ganzen Schokoküssen. Schnell gemacht und bei jedem Kaffeetrinken als Erstes weg.',
 ['Die Kekse fein zerbröseln, mit der geschmolzenen Butter mischen und in eine mit Backpapier ausgelegte Springform (26 cm) drücken. Kalt stellen.',
  'Die Mandarinen gut abtropfen lassen. 4 Schokoküsse mit dem Quark und dem Vanillezucker glatt rühren.',
  'Die Sahne mit Sahnesteif steif schlagen und unter die Quarkmasse heben, dann die Mandarinen vorsichtig unterheben. Die Creme auf den Boden streichen.',
  'Die übrigen 8 Schokoküsse im Kreis auf den Rand setzen, die Mitte mit etwas Kakao bestäuben und die Torte mindestens 4 Stunden kalt stellen.'],
 'Schokoküsse: mit Mandarinen oder lieber mit Kirschen?','#schokokusstorte #ohnebacken #torte #kuchen #omasrezepte',
 'A round no-bake German chocolate marshmallow kiss cake (Schokokusstorte) on a vintage white cake stand: a light biscuit crumb base, a thick fluffy white quark cream layer with orange mandarin segments inside, the top dusted with a little cocoa, eight whole chocolate-covered marshmallow kisses (round glossy dark chocolate domes on thin wafer bases) standing in a circle on the edge of the cake, one slice cut out and lying on a vintage plate in front clearly showing the crumb base and the white cream with mandarin pieces, no strawberries, no whipped cream rosettes, no writing.'+PZ)

# =============================== OMAS KOCHTOPF (Mo 21.12.) ===============================
P('OK',0,0,'OKTafelspitz','Omas Tafelspitz mit Meerrettichsoße und Salzkartoffeln','Tafelspitz mit Meerrettich',['Butterzart!','Wie bei Oma!','Für die Festtage!'],
 ['1,5 kg Tafelspitz','1 Bund Suppengrün','1 Zwiebel','1 kg Kartoffeln','2 EL Meerrettich','200 ml Sahne','2 EL Butter','2 EL Mehl'],
 ['Salz, Pfeffer, 2 Lorbeerblätter','5 Pfefferkörner, etwas Schnittlauch'],
 '4 Portionen, großer Topf','ca. 3 Stunden',
 'Omas Tafelspitz: Rindfleisch, das ganz langsam in einer kräftigen Brühe gart, bis es butterzart ist. Dazu Salzkartoffeln und eine cremige Meerrettichsoße. Und das Beste: Die Brühe gibt es am nächsten Tag als Suppe.',
 ['Den Tafelspitz in einem großen Topf mit kaltem Wasser bedecken, aufkochen und den Schaum abschöpfen. Die Zwiebel halbieren und in einer Pfanne ohne Fett an den Schnittflächen dunkel rösten.',
  'Das Suppengrün grob schneiden und mit der Zwiebel, Lorbeer, Pfefferkörnern und 1 TL Salz zum Fleisch geben. Bei kleiner Hitze 2,5–3 Stunden sanft köcheln lassen, bis das Fleisch weich ist.',
  'Die Kartoffeln schälen und in Salzwasser 20 Minuten garen. Für die Soße die Butter schmelzen, das Mehl kurz anschwitzen, mit 500 ml Brühe vom Fleisch und der Sahne aufgießen und 5 Minuten köcheln. Meerrettich einrühren, mit Salz und Pfeffer abschmecken.',
  'Das Fleisch quer zur Faser in fingerdicke Scheiben schneiden, mit Kartoffeln und Soße anrichten und mit Schnittlauch bestreuen.'],
 'Tafelspitz: mit Meerrettich oder mit grüner Soße?','#tafelspitz #rindfleisch #meerrettich #festessen #omasrezepte',
 'A vintage plate with a German boiled beef dinner (Tafelspitz): four thick tender slices of boiled beef fanned out, a few boiled peeled potatoes sprinkled with chopped chives, a creamy pale white horseradish sauce poured beside the beef, a small vintage bowl of horseradish sauce and a pot with clear beef broth and vegetables behind, a knife and fork beside the plate, no red cabbage, no dumplings, no dark gravy, no wine glass.'+PZ)

# =============================== HEISSLUFTHELD (Mo 21.12.) ===============================
H(0,0,'HHNougatbaum','Nougat-Tannenbaum aus dem Airfryer','Nur 4 Zutaten:',['NOUGAT-','TANNENBAUM'],
 [Z('2 Rollen','Blätterteig','blaetterteig'),Z('200 g','Nuss-Nougat-Creme','nuss_nougat_creme'),Z('1 Stück','Ei','ei'),Z('1 EL','Puderzucker','puderzucker')],['Etwas Mehl für die Arbeitsfläche'],
 '1 Tannenbaum, ca. 8 Stück','ca. 30 Minuten',
 'Nougat-Tannenbaum aus dem Airfryer: zwei Lagen Blätterteig mit Nuss-Nougat-Creme, zu einem Tannenbaum geschnitten und die Äste eingedreht. Mit nur 4 Zutaten ein Hingucker für den Kaffeetisch, bei dem jeder einen Ast abzupft.',
 ['Eine Rolle Blätterteig auf ihrem Backpapier ausrollen und einen Tannenbaum ausschneiden, der in den Korb passt (ca. 20 cm hoch). Mit Nuss-Nougat-Creme bestreichen, rundherum 1 cm Rand lassen.',
  'Den zweiten Teig darauflegen und ebenso zuschneiden. In der Mitte einen 2 cm breiten Stamm stehen lassen und links und rechts im Abstand von 2 cm Äste einschneiden.',
  'Jeden Ast 2–3 Mal eindrehen. Das Ei verquirlen und den Baum damit bestreichen. Mit dem Backpapier in den Korb heben.',
  'Im Airfryer bei 180 °C 12–15 Minuten goldbraun backen, etwas abkühlen lassen und mit Puderzucker bestäuben.'],
 'Nougat-Tannenbaum: zum Kaffee oder als Nachtisch?','#nougat #blätterteig #airfryer #heißluftfritteuse',
 'A golden baked puff pastry Christmas tree filled with chocolate hazelnut spread on a wooden board: a tree shape about 20 cm tall with a straight trunk in the middle and twisted pastry branches on both sides showing dark brown nougat swirls between the flaky golden layers, lightly dusted with powdered sugar like snow, one twisted branch pulled off and lying in front showing the chocolate filling, a small bowl of hazelnut spread beside, a second small pastry tree in the air fryer basket behind, no star, no candles, no fruit.'+PH)

ZT={'KHStollen':['500 g Mehl','1 Würfel frische Hefe (42 g)','200 ml Milch','80 g Zucker','250 g Butter (weich)','250 g Rosinen','100 g gehackte Mandeln','100 g Puderzucker zum Bestäuben'],
    'KHSchokokuss':['200 g Butterkekse','100 g Butter','12 Schokoküsse','500 g Magerquark','400 g Sahne','2 Päckchen Sahnesteif','1 Dose Mandarinen (175 g abgetropft)'],
    'OKTafelspitz':['1,5 kg Tafelspitz (Rind)','1 Bund Suppengrün','1 Zwiebel','1 kg Kartoffeln (festkochend)','2 EL Meerrettich (Glas)','200 ml Sahne','2 EL Butter','2 EL Mehl']}
for _r in R:
    if _r['key'] in ZT: assert len(ZT[_r['key']])==len(_r['zl']); _r['zt']=ZT[_r['key']]
