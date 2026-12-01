# -*- coding: utf-8 -*-
# N7 – Nischenseiten Do 3.12.2026, ab jetzt je Seite 2 Rezeptbilder um 12:00 und 20:00 (Kev 30.11.), dazu 1 Reel um 18:45.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos: Hugging Face Inference (Qwen-Image) über Kevs HF-Guthaben
# (Kev 30.11.: „Mit Huggingface guthaben“), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N5.
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-03']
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

# =============================== KUCHENHERZ (Mi 2.12.) ===============================

# =============================== KUCHENHERZ (Do 3.12.) ===============================
P('KH',0,0,'KHApfelPuddingStreusel','Omas Apfel-Pudding-Streuselkuchen','Apfel-Pudding-Streusel',['Mit Vanillepudding!','Saftige Äpfel!','Knusprige Streusel!'],
 ['300 g Mehl','100 g Zucker','1 Ei','125 g Butter (weich)','1 Pck. Backpulver','4 Äpfel','2 Pck. Vanillepudding','800 ml Milch'],
 ['Für die Streusel: 200 g Mehl, 100 g Zucker, 125 g kalte Butter, 1 TL Zimt','Für den Pudding: 80 g Zucker','1 Prise Salz'],
 '1 Blech, ca. 20 Stücke','ca. 1 Std. 15 Min. + Abkühlzeit',
 'Ein mürber Boden, darauf saftige Apfelspalten, eine dicke Schicht Vanillepudding und obendrauf knusprige Zimtstreusel. Der Blechkuchen, bei dem jeder nach dem zweiten Stück fragt.',
 ['Den Pudding mit 800 ml Milch und 80 g Zucker nach Packungsangabe kochen und unter gelegentlichem Rühren etwas abkühlen lassen.',
  'Mehl, Zucker, Ei, weiche Butter, Backpulver und Salz zu einem glatten Teig verkneten und auf einem Blech mit Backpapier ausrollen. Die Äpfel schälen, in Spalten schneiden und dicht auf den Teig legen.',
  'Den Pudding gleichmäßig über die Äpfel streichen. Mehl, Zucker, Zimt und kalte Butter mit den Fingern zu Streuseln verreiben und darüberstreuen.',
  'Bei 180 °C Ober-/Unterhitze ca. 45 Minuten goldbraun backen und vollständig auskühlen lassen, am besten über Nacht. Dann lässt er sich sauber schneiden.'],
 'Apfelkuchen: mit Streuseln, Pudding oder beidem?','#apfelkuchen #streuselkuchen #puddingkuchen #blechkuchen',
 'Several square pieces of German apple pudding crumble sheet cake on a baking tray: a thin golden shortcrust base, a layer of soft apple slices, a thick layer of creamy pale yellow vanilla pudding and a thick coarse golden brown crumble streusel on top, one piece on a small plate in front seen from the side clearly showing the four layers.'+PZ)
P('KH',0,1,'KHEngelsaugen','Omas Engelsaugen','Engelsaugen',['Mit Marmelade!','Zart und mürbe!','Ein Plätzchen-Klassiker!'],
 ['250 g Mehl','100 g Zucker','200 g Butter (kalt)','2 Eigelb','1 Pck. Vanillezucker','150 g Johannisbeergelee','2 EL Puderzucker'],['1 Prise Salz'],
 'ca. 50 Stück, 2 Backbleche','ca. 50 Minuten + 30 Min. Kühlzeit',
 'Kleine mürbe Butterplätzchen mit einer Mulde voll glänzender roter Marmelade. Bei Oma standen sie jedes Jahr ganz vorne in der Plätzchendose, weil sie immer zuerst weg waren.',
 ['Mehl, Zucker, Vanillezucker, Salz, Eigelb und kalte Butter in Stückchen zügig zu einem glatten Teig verkneten und 30 Minuten kalt stellen.',
  'Aus dem Teig walnussgroße Kugeln formen, auf Bleche mit Backpapier setzen und mit einem Kochlöffelstiel in jede Kugel eine Mulde drücken.',
  'Das Gelee kurz erwärmen, glatt rühren und mit einem Teelöffel in die Mulden füllen.',
  'Bei 180 °C Ober-/Unterhitze 12–14 Minuten hellgolden backen, abkühlen lassen und den Rand mit Puderzucker bestäuben.'],
 'Engelsaugen: mit Johannisbeere oder mit Erdbeere?','#engelsaugen #plätzchen #weihnachtsbäckerei #omasrezepte',
 'Many small round golden butter cookies, each with a hollow in the middle filled with glossy bright red currant jelly, the rims lightly dusted with white powdered sugar, piled on a vintage plate and a few lying on the cloth in front.'+PZ)
# =============================== OMAS KOCHTOPF (Do 3.12.) ===============================
P('OK',0,0,'OKKoenigsbergerKlopse','Omas Königsberger Klopse','Königsberger Klopse',['Mit Kapernsoße!','Butterzart!','Wie bei Oma!'],
 ['500 g gemischtes Hackfleisch','1 Brötchen vom Vortag','1 Ei','1 Zwiebel','1 l Brühe','40 g Butter','40 g Mehl','2 EL Kapern'],
 ['100 ml Sahne','1 EL Zitronensaft','1 Lorbeerblatt','Salz und Pfeffer','Salzkartoffeln zum Servieren','Petersilie zum Bestreuen'],
 '4 Portionen','ca. 50 Minuten',
 'Zarte Fleischklößchen, in Brühe gegart, in einer cremigen hellen Soße mit Kapern und einem Spritzer Zitrone. Dazu Salzkartoffeln, so wie es sie bei Oma am Sonntag gab.',
 ['Das Brötchen einweichen und gut ausdrücken. Die Zwiebel fein würfeln und mit Hackfleisch, Brötchen, Ei, Salz und Pfeffer verkneten. 12 gleich große Klopse formen.',
  'Die Brühe mit dem Lorbeerblatt aufkochen, die Klopse hineingeben und bei kleiner Hitze 15 Minuten gar ziehen lassen, nicht kochen. Herausnehmen und warm halten, die Brühe aufheben.',
  'Butter schmelzen, Mehl darin hell anschwitzen und nach und nach 600 ml der Brühe einrühren. 5 Minuten köcheln lassen, Sahne, Kapern und Zitronensaft dazugeben und abschmecken.',
  'Die Klopse in der Soße kurz ziehen lassen und mit Salzkartoffeln und Petersilie servieren.'],
 'Königsberger Klopse: mit Kartoffeln oder mit Reis?','#königsbergerklopse #omasrezepte #hausmannskost #sonntagsessen',
 'A deep vintage plate with four tender pale boiled meatballs (German Königsberger Klopse, not browned) in a creamy light caper sauce with small green capers and chopped parsley, served with boiled peeled yellow potatoes, one meatball cut in half showing the tender inside, the pot with more meatballs blurred behind.'+PZ)
P('OK',0,1,'OKBratwurstPueree','Omas Bratwurst mit Kartoffelpüree und Zwiebelsoße','Bratwurst mit Püree',['Mit Zwiebelsoße!','Cremiges Püree!','Wie bei Oma!'],
 ['4 grobe Bratwürste','1 kg Kartoffeln (mehligkochend)','200 ml Milch','50 g Butter','3 Zwiebeln','1 EL Mehl','400 ml Brühe','1 EL Öl'],
 ['1 TL Senf','Salz, Pfeffer, Muskat','Petersilie zum Bestreuen'],
 '4 Portionen','ca. 40 Minuten',
 'Knusprig gebratene Bratwurst, ein Berg cremiges Kartoffelpüree und eine dunkle Zwiebelsoße dazu. Einfaches Essen, das satt und glücklich macht, genau wie früher bei Oma.',
 ['Die Kartoffeln schälen, in Stücke schneiden und in Salzwasser 20 Minuten weich kochen. Milch mit der Hälfte der Butter erwärmen.',
  'Die Bratwürste im Öl rundherum 12–15 Minuten goldbraun braten, herausnehmen und warm halten.',
  'Die Zwiebeln in Ringe schneiden und im Bratfett mit der restlichen Butter goldbraun schmoren. Mit Mehl bestäuben, mit Brühe ablöschen, Senf einrühren und 5 Minuten köcheln lassen. Mit Salz und Pfeffer abschmecken.',
  'Die Kartoffeln abgießen, mit der warmen Milch stampfen und mit Salz und Muskat würzen. Mit Bratwurst und Zwiebelsoße anrichten und mit Petersilie bestreuen.'],
 'Bratwurst: mit Püree oder mit Bratkartoffeln?','#bratwurst #kartoffelpüree #omasrezepte #hausmannskost',
 'A vintage plate with two golden brown pan-fried coarse German bratwurst sausages, a big mound of creamy mashed potatoes with a small hollow of melted butter, and plenty of dark brown onion gravy with soft braised onion rings poured over the sausages, sprinkled with chopped parsley, the pan with more sausages blurred behind.'+PZ)
# =============================== HEISSLUFTHELD (Do 3.12.) ===============================
H(0,0,'HHReibekuchen','Reibekuchen aus dem Airfryer','Wie vom Weihnachtsmarkt:',['REIBEKUCHEN','AUS DEM AIRFRYER'],
 [Z('1 kg','Kartoffeln (mehligkochend)','kartoffeln'),Z('1 Stück','Zwiebel','zwiebel'),Z('2 Stück','Eier','eier'),Z('3 EL','Mehl','mehl'),Z('1 TL','Salz','salz'),Z('3 EL','Öl','oel'),Z('1 Glas','Apfelmus','apfelmus')],['Pfeffer, Muskat'],
 'ca. 12 Stück, 4 Portionen','ca. 40 Minuten',
 'Knusprige Reibekuchen wie vom Weihnachtsmarkt, aber ohne Fettspritzer in der Küche. Im Airfryer werden sie goldbraun und kross, dazu gibt es Apfelmus.',
 ['Kartoffeln und Zwiebel schälen und fein reiben. In einem sauberen Küchentuch kräftig ausdrücken, damit die Reibekuchen knusprig werden.',
  'Mit Eiern, Mehl, Salz, Pfeffer und Muskat verrühren. Den Korb mit Backpapier auslegen und dünn mit Öl bestreichen.',
  'Je 3–4 flache Taler in den Korb setzen, die Oberseite mit Öl bepinseln und im Airfryer bei 200 °C 12 Minuten backen, wenden und weitere 6–8 Minuten goldbraun backen. Mit Apfelmus servieren.'],
 'Reibekuchen: mit Apfelmus oder mit Kräuterquark?','#reibekuchen #kartoffelpuffer #airfryer #heißluftfritteuse',
 'A stack of round flat golden brown crispy German potato pancakes (Reibekuchen) with lacy crunchy edges fills the foreground on a white plate with a small white bowl of applesauce beside it, and three more potato pancakes lie on baking paper inside the pulled-out drawer basket. The food is large and close to the camera, the air fryer is smaller in the background.'+PH)
H(0,1,'HHApfelkuechle','Apfelküchle aus dem Airfryer','Wie bei Oma:',['APFELKÜCHLE','AUS DEM AIRFRYER'],
 [Z('3 Stück','Äpfel','aepfel'),Z('150 g','Mehl','mehl'),Z('2 Stück','Eier','eier'),Z('150 ml','Milch','milch'),Z('1 Pck.','Vanillezucker','vanillezucker'),Z('3 EL','Zucker','zucker'),Z('1 TL','Zimt','zimt')],['1 Prise Salz','etwas Öl zum Bestreichen'],
 'ca. 12 Stück','ca. 30 Minuten',
 'Apfelringe im fluffigen Backteig, noch warm in Zimt und Zucker gewälzt. Früher aus der Pfanne, heute aus dem Airfryer: außen goldbraun, innen saftig und ganz ohne Frittierfett.',
 ['Mehl, Eier, Milch, Vanillezucker und Salz zu einem dickflüssigen Teig verrühren und 10 Minuten quellen lassen.',
  'Die Äpfel schälen, das Kerngehäuse ausstechen und in 1 cm dicke Ringe schneiden. Den Korb mit Backpapier auslegen und dünn mit Öl bestreichen.',
  'Die Apfelringe durch den Teig ziehen, kurz abtropfen lassen, in den Korb legen, oben mit Öl bepinseln und bei 190 °C 8 Minuten backen, wenden und 4–5 Minuten weiterbacken.',
  'Zucker und Zimt mischen und die warmen Apfelküchle darin wälzen.'],
 'Apfelküchle: mit Zimtzucker oder mit Vanillesoße?','#apfelküchle #apfelringe #airfryer #heißluftfritteuse',
 'Golden brown apple rings fried in a fluffy batter, each with a visible apple ring inside and the hole in the middle, coated in cinnamon sugar, piled on a white plate in the foreground, one cut open showing the soft apple slice, and three more lie on baking paper inside the pulled-out drawer basket. The food is large and close to the camera, the air fryer is smaller in the background.'+PH)
