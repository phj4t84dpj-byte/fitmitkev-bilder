# -*- coding: utf-8 -*-
# N6 – Nischenseiten Mi 2.12.2026, ab jetzt je Seite 2 Rezeptbilder um 12:00 und 20:00 (Kev 30.11.), dazu 1 Reel um 18:45.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos: Hugging Face Inference (Qwen-Image) über Kevs HF-Guthaben
# (Kev 30.11.: „Mit Huggingface guthaben“), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N5.
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-02']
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
P('KH',0,0,'KHBienenstich','Omas Bienenstich','Omas Bienenstich',['Mit Vanillecreme!','Knusprige Mandeln!','Der Bäcker-Klassiker!'],
 ['375 g Mehl','200 ml Milch (lauwarm)','½ Würfel Hefe','60 g Zucker','1 Ei','60 g Butter (weich)','150 g Mandelblättchen','2 Pck. Vanillepudding'],['100 g Butter + 80 g Zucker + 2 EL Honig für die Mandeldecke','800 ml Milch + 4 EL Zucker für die Creme','1 Prise Salz'],
 '1 Blech, ca. 20 Stücke','ca. 1 Std. 15 Min. + 1 Std. Gehzeit',
 'Fluffiger Hefeteig, eine knusprige Decke aus karamellisierten Mandeln und dazwischen eine dicke Vanillecreme. So schmeckt Bienenstich wie früher beim Bäcker um die Ecke.',
 ['Hefe in der lauwarmen Milch auflösen, mit Mehl, Zucker, Ei, Salz und weicher Butter 8 Minuten zu einem glatten Teig kneten und 45 Minuten gehen lassen. Auf einem Blech mit Backpapier ausrollen und nochmals 15 Minuten gehen lassen.',
  '100 g Butter, 80 g Zucker und Honig aufkochen, die Mandelblättchen unterrühren, etwas abkühlen lassen und auf dem Teig verteilen.',
  'Bei 180 °C Ober-/Unterhitze ca. 25 Minuten goldbraun backen und auskühlen lassen.',
  'Den Pudding mit 800 ml Milch und 4 EL Zucker kochen und abkühlen lassen. Den Kuchen in Stücke schneiden, waagerecht halbieren, mit der Creme füllen und den Deckel wieder auflegen.'],
 'Bienenstich: mit Pudding- oder mit Sahnecreme?','#bienenstich #blechkuchen #backen #bäckerklassiker',
 'Several square pieces of German Bienenstich cake: a fluffy golden yeast cake base cut horizontally and filled with a thick layer of pale yellow vanilla custard cream, topped with a thick crunchy shiny golden caramel layer completely covered with many thin flaked sliced almond petals (no whole almonds), the pieces on a baking tray and one piece on a small plate in front seen from the side showing the three layers.'+PZ)
P('KH',0,1,'KHVanillekipferl','Omas Vanillekipferl','Vanillekipferl',['Zart wie bei Oma!','Mit Vanillezucker!','Zergehen auf der Zunge!'],
 ['280 g Mehl','100 g gem. Mandeln','80 g Zucker','200 g Butter (kalt)','2 Eigelb','2 Pck. Vanillezucker','100 g Puderzucker'],['1 Prise Salz','1 Pck. Vanillezucker zum Wälzen'],
 'ca. 60 Stück, 2 Backbleche','ca. 1 Std. + 1 Std. Kühlzeit',
 'Mürbe, zarte Hörnchen mit gemahlenen Mandeln, noch warm in Vanillezucker gewälzt. Sie gehören in jede Plätzchendose und sind schneller gemacht, als man denkt.',
 ['Mehl, Mandeln, Zucker, Salz, 1 Päckchen Vanillezucker, Eigelb und kalte Butter in Stückchen zügig zu einem glatten Teig verkneten und 1 Stunde kalt stellen.',
  'Den Teig zu fingerdicken Rollen formen, in 4 cm lange Stücke schneiden, zu kleinen Hörnchen biegen und auf Bleche mit Backpapier legen.',
  'Bei 170 °C Ober-/Unterhitze 10–12 Minuten backen, bis die Spitzen ganz leicht golden sind.',
  'Puderzucker mit dem restlichen Vanillezucker mischen und die noch warmen Kipferl vorsichtig darin wälzen.'],
 'Vanillekipferl: backst du sie jedes Jahr?','#vanillekipferl #plätzchen #weihnachtsbäckerei #omasrezepte',
 'Many small crescent-shaped German vanilla cookies (Vanillekipferl), pale golden and thickly coated with white powdered vanilla sugar, piled on a vintage plate and a few lying on the cloth in front, one broken in half showing the tender crumbly inside.'+PZ)
# =============================== OMAS KOCHTOPF (Mi 2.12.) ===============================
P('OK',0,0,'OKErbseneintopf','Omas Erbseneintopf','Omas Erbseneintopf',['Mit Würstchen!','Wärmt richtig auf!','Wie bei Oma!'],
 ['500 g getr. Schälerbsen','1,5 l Gemüsebrühe','400 g Kartoffeln','2 Möhren','1 Stange Lauch','1 Zwiebel','150 g Speckwürfel','4 Wiener Würstchen'],['1 TL Majoran','Salz und Pfeffer','Petersilie zum Bestreuen'],
 '4–6 Portionen','ca. 1 Std. 15 Min.',
 'Sämiger Erbseneintopf mit Kartoffeln, Speck und Wiener Würstchen. Ein Topf, der satt macht und an kalten Tagen von innen wärmt. Am nächsten Tag schmeckt er sogar noch besser.',
 ['Die Speckwürfel in einem großen Topf auslassen, die gewürfelte Zwiebel darin glasig dünsten.',
  'Die Erbsen abspülen, mit der Brühe dazugeben und zugedeckt 40 Minuten köcheln lassen.',
  'Kartoffeln, Möhren und Lauch klein schneiden, dazugeben und weitere 20 Minuten kochen, bis alles weich und der Eintopf sämig ist.',
  'Mit Majoran, Salz und Pfeffer abschmecken. Die Würstchen in Scheiben schneiden, im Eintopf erwärmen und mit Petersilie servieren.'],
 'Erbseneintopf: mit Würstchen oder mit Kassler?','#erbseneintopf #eintopf #hausmannskost #omasküche',
 'A rustic deep bowl filled with thick creamy yellow-green German pea soup (Erbseneintopf) with diced potatoes, carrot pieces, leek, bacon bits and thick slices of Wiener sausage, sprinkled with chopped parsley, a slice of rustic bread beside the bowl and a small cast iron pot with more soup in the background.'+PZ)
P('OK',0,1,'OKGruenkohl','Omas Grünkohl mit Mettenden','Grünkohl mit Mettenden',['Der Winterklassiker!','Deftig und herzhaft!','Wie bei Oma!'],
 ['1 kg Grünkohl (TK)','4 Mettenden','150 g Speckwürfel','2 Zwiebeln','500 ml Gemüsebrühe','2 EL Haferflocken','1 EL Senf','800 g Kartoffeln'],['1 EL Butterschmalz','Salz, Pfeffer und 1 Prise Zucker','1 Prise Muskat'],
 '4 Portionen','ca. 1 Std. 30 Min.',
 'Deftiger Grünkohl mit Speck, Zwiebeln und Mettenden, dazu Salzkartoffeln. Mit TK-Grünkohl gelingt der norddeutsche Winterklassiker ganz ohne Putzen.',
 ['Butterschmalz in einem großen Topf erhitzen, Speckwürfel und gewürfelte Zwiebeln darin anbraten.',
  'Den Grünkohl dazugeben, mit der Brühe ablöschen und zugedeckt 45 Minuten schmoren lassen.',
  'Die Mettenden auf den Grünkohl legen und weitere 20 Minuten mitgaren. Die Haferflocken einrühren, damit der Kohl schön sämig wird.',
  'Mit Senf, Salz, Pfeffer, Muskat und einer Prise Zucker abschmecken. Inzwischen die Kartoffeln schälen, in Salzwasser garen und dazu servieren.'],
 'Grünkohl: mit Mettenden oder mit Kassler?','#grünkohl #winteressen #hausmannskost #omasküche',
 'A rustic plate with a big heap of dark green braised chopped kale (German Gruenkohl) with bacon bits, two whole smoked Mettwurst sausages on top, and golden boiled potatoes beside, a small bowl of mustard next to the plate and a cast iron pot with more kale in the background.'+PZ)
# =============================== HEISSLUFTHELD (Mi 2.12.) ===============================
H(0,0,'HHGebrannteMandeln','Gebrannte Mandeln aus dem Airfryer','Wie vom Weihnachtsmarkt:',['GEBRANNTE','MANDELN'],
 [Z('200 g','Mandeln','mandeln'),Z('100 g','Zucker','zucker'),Z('1 Pck.','Vanillezucker','vanillezucker'),Z('1 TL','Zimt','zimt'),Z('50 ml','Wasser','wasser')],[],
 '1 große Tüte, ca. 4 Portionen','ca. 20 Minuten',
 'Knackige gebrannte Mandeln mit Zimt und Vanille, die nach Weihnachtsmarkt duften. Im Airfryer werden sie rundum knusprig, ganz ohne Rühren in der heißen Pfanne.',
 ['Zucker, Vanillezucker, Zimt und Wasser in einer Schüssel verrühren und die Mandeln darin gut wenden.',
  'Die Mandeln mit der Zuckermasse auf Backpapier in den Korb geben und im Airfryer bei 160 °C 12–14 Minuten rösten, dabei alle 4 Minuten gut durchschütteln.',
  'Sofort auf ein Backpapier schütten, mit zwei Gabeln auseinanderziehen und vollständig auskühlen lassen, bis die Zuckerschicht knackig ist.'],
 'Gebrannte Mandeln: mit Zimt oder mit Vanille?','#gebranntemandeln #airfryer #heißluftfritteuse #weihnachtsmarkt',
 'A big heap of whole almonds each fully coated in a crunchy, rough, glossy reddish-brown caramelized cinnamon sugar crust (German Christmas market gebrannte Mandeln), no plain almonds visible, fills the foreground on a white plate and spills out of a small white paper cone, and more of the same sugar-coated almonds lie on baking paper inside the pulled-out drawer basket. The food is large and close to the camera, the air fryer is smaller in the background.'+PH)
H(0,1,'HHSchlafrock','Würstchen im Schlafrock aus dem Airfryer','Der Party-Klassiker:',['WÜRSTCHEN IM','SCHLAFROCK'],
 [Z('1 Rolle','Blätterteig','blaetterteig'),Z('8 Stück','Wiener Würstchen','wiener_wuerstchen'),Z('1 Stück','Eigelb','eigelb'),Z('2 EL','Senf','senf'),Z('50 g','Reibekäse','reibekaese'),Z('1 EL','Sesam','sesam')],['Ketchup zum Dippen'],
 '8 Stück','ca. 20 Minuten',
 'Knusprig goldener Blätterteig um saftige Wiener Würstchen, mit Senf und Käse. Im Airfryer in 10 Minuten fertig und perfekt für den Feierabend, die Party oder das Kinderbuffet.',
 ['Den Blätterteig ausrollen, dünn mit Senf bestreichen, mit Käse bestreuen und in 8 lange Streifen schneiden.',
  'Jedes Würstchen spiralförmig mit einem Teigstreifen umwickeln, mit verquirltem Eigelb bestreichen und mit Sesam bestreuen.',
  'Auf Backpapier in den Korb legen und im Airfryer bei 180 °C 9–11 Minuten goldbraun backen. Mit Ketchup servieren.'],
 'Würstchen im Schlafrock: mit Senf oder mit Ketchup?','#würstchenimschlafrock #airfryer #heißluftfritteuse #fingerfood',
 'Wiener sausages each wrapped in a spiral of a long golden brown flaky puff pastry strip so that the sausage shows between the pastry windings, sprinkled with sesame seeds, fill the foreground: five on a wooden board in front with a small bowl of ketchup, and three more lying on baking paper directly in the black metal mesh drawer basket. The food is large and close to the camera, the air fryer is smaller in the background.'+PH)
