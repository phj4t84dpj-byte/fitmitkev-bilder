# -*- coding: utf-8 -*-
# N5 – Nischenseiten Di 1.12.2026, je Seite 5 Rezepte um 9:00 · 12:00 · 15:00 · 17:30 · 20:00.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos: Hugging Face Inference (Qwen-Image) über Kevs HF-Guthaben
# (Kev 30.11.: „Mit Huggingface guthaben“), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N4.
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['09:00','12:00','15:00','17:30','20:00']
TAGE=['2026-12-01']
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

# =============================== KUCHENHERZ (Di 1.12.) ===============================
P('KH',0,0,'KHNussecken','Omas Nussecken','Omas Nussecken',['Knusprig und nussig!','Mit Schoko-Ecken!','Der Bäcker-Klassiker!'],
 ['300 g Mehl','100 g Zucker','1 Ei','130 g Butter (kalt)','200 g gem. Haselnüsse','200 g gehackte Haselnüsse','150 g Zucker + 150 g Butter','200 g Zartbitterschoko'],['1 Pck. Vanillezucker','1 TL Backpulver','4 EL Aprikosenkonfitüre','4 EL Wasser'],
 '1 Blech, ca. 24 Ecken','ca. 1 Std. 15 Min.',
 'Mürber Boden, Aprikose, eine dicke Schicht Haselnüsse und Schokolade an den Ecken. Genau wie die Nussecken aus der Bäckerei, nur viel mehr davon.',
 ['Mehl, Backpulver, 100 g Zucker, Vanillezucker, Ei und 130 g kalte Butter in Stückchen zu einem Mürbeteig verkneten und auf einem Backblech mit Backpapier ausrollen. Mit Konfitüre bestreichen.',
  '150 g Butter mit 150 g Zucker und 4 EL Wasser schmelzen, alle Haselnüsse unterrühren und die Masse gleichmäßig auf dem Teig verteilen.',
  'Bei 175 °C Ober-/Unterhitze ca. 25 Minuten goldbraun backen. Noch warm in Quadrate und dann diagonal in Dreiecke schneiden.',
  'Auskühlen lassen und die beiden spitzen Ecken in geschmolzene Schokolade tauchen.'],
 'Nussecken: mit Schoko-Ecken oder ganz ohne?','#nussecken #blechkuchen #backen #bäckerklassiker',
 'Classic German bakery nut triangles (Nussecken): flat triangular bars cut from a sheet cake, each with a thin pale shortcrust base and a thick top layer of caramelized chopped hazelnuts, the two pointed corners of every triangle dipped in glossy dark chocolate, about eight triangles arranged on a vintage plate, one lying in front seen from the side showing the thin base and thick nut layer. They are flat bars, not filled pastries.'+PZ)
P('KH',0,1,'KHPuddingschnecken','Omas Puddingschnecken','Puddingschnecken',['Mit cremigem Pudding!','Fluffiger Hefeteig!','Wie vom Bäcker!'],
 ['500 g Mehl','250 ml Milch (lauwarm)','1 Würfel Hefe','80 g Zucker','1 Ei','80 g Butter (weich)','1 Pck. Vanillepudding','100 g Puderzucker'],['1 Prise Salz','500 ml Milch + 2 EL Zucker für den Pudding','2–3 EL Wasser für den Guss'],
 '12 Schnecken, 1 Backblech','ca. 50 Min. + 1 Std. Gehzeit',
 'Weiche Hefeschnecken mit einem dicken Klecks Vanillepudding in der Mitte und weißem Zuckerguss. So duftet es sonst nur beim Bäcker am Morgen.',
 ['Hefe in der lauwarmen Milch auflösen, mit Mehl, Zucker, Ei, Salz und Butter 8 Minuten zu einem glatten Teig kneten und abgedeckt 1 Stunde gehen lassen.',
  'Den Pudding mit 500 ml Milch und 2 EL Zucker nach Packungsangabe kochen und mit Frischhaltefolie direkt auf der Oberfläche abkühlen lassen.',
  'Den Teig zu einem Rechteck ausrollen, eng aufrollen und in 12 Scheiben schneiden. Auf ein Blech mit Backpapier legen, in die Mitte eine Mulde drücken und je einen Esslöffel Pudding hineingeben.',
  'Bei 180 °C Ober-/Unterhitze 18–20 Minuten goldbraun backen. Puderzucker mit Wasser verrühren und über die abgekühlten Schnecken ziehen.'],
 'Puddingschnecken: mit Zuckerguss oder pur?','#puddingschnecken #hefeteig #backen #wiebeimbäcker',
 'Several golden brown German yeast swirl buns (Puddingschnecken) with a thick round dollop of yellow vanilla custard in the center of each and thin white sugar icing drizzled on top, on a baking tray and one on a small plate in front, bitten, showing the soft fluffy layers.'+PZ)
P('KH',0,2,'KHLinzerTorte','Omas Linzer Torte','Linzer Torte',['Mit Gitter obendrauf!','Fruchtig und nussig!','Der Adventsklassiker!'],
 ['250 g Mehl','200 g gem. Haselnüsse','150 g Zucker','200 g Butter (kalt)','1 Ei + 1 Eigelb','1 TL Zimt','350 g Himbeerkonfitüre','2 EL Mandelblättchen'],['1 Prise Nelke','1 TL Backpulver','Puderzucker zum Bestäuben'],
 '1 Springform 26 cm, ca. 12 Stücke','ca. 1 Std. 10 Min.',
 'Der Klassiker aus Österreich: ein mürber Nussteig mit Zimt, Himbeerkonfitüre und dem typischen Teiggitter obendrauf. Schmeckt nach zwei Tagen sogar noch besser.',
 ['Mehl, Haselnüsse, Zucker, Zimt, Nelke, Backpulver, Butter in Stückchen und das Ei zu einem Mürbeteig verkneten und 30 Minuten kalt stellen.',
  'Zwei Drittel des Teigs in eine gefettete Springform (26 cm) drücken und dabei einen kleinen Rand formen. Die Konfitüre darauf verstreichen.',
  'Den restlichen Teig ausrollen, in Streifen schneiden und als Gitter auflegen. Mit Eigelb bestreichen und den Rand mit Mandelblättchen bestreuen.',
  'Bei 175 °C Ober-/Unterhitze ca. 40 Minuten backen, auskühlen lassen und mit Puderzucker bestäuben.'],
 'Linzer Torte: frisch oder erst nach zwei Tagen?','#linzertorte #advent #backen #omasrezepte',
 'A round Austrian Linzer torte with a dark golden nutty shortcrust lattice on top over glossy red raspberry jam, the edge sprinkled with sliced almonds and lightly dusted with powdered sugar, one slice cut and lying on a small plate in front.'+PZ)
P('KH',0,3,'KHHeidesand','Omas Heidesand','Omas Heidesand',['Zart und butterig!','Mit Zuckerrand!','Zergeht auf der Zunge!'],
 ['250 g Butter','150 g Zucker','2 Pck. Vanillezucker','350 g Mehl','2 EL Milch','80 g Zucker zum Wälzen'],['1 Prise Salz'],
 'ca. 50 Stück, 2 Backbleche','ca. 45 Min. + 2 Std. Kühlzeit',
 'Die zartesten Plätzchen aus Omas Dose: Heidesand mit gebräunter Butter und einem knusprigen Zuckerrand. Einfach Rolle formen, kalt stellen, schneiden, backen.',
 ['Die Butter in einem Topf aufschäumen lassen, bis sie leicht braun ist und nussig duftet. Abkühlen lassen, bis sie wieder fest, aber weich ist.',
  'Butter mit Zucker, Vanillezucker und Salz cremig rühren, Mehl und Milch zugeben und zu einem glatten Teig verkneten.',
  'Den Teig zu zwei Rollen (4 cm Durchmesser) formen, im Zucker wälzen und mindestens 2 Stunden kalt stellen.',
  'In 1 cm dicke Scheiben schneiden, auf Backbleche mit Backpapier legen und bei 175 °C Ober-/Unterhitze 12–14 Minuten hell backen.'],
 'Heidesand: mit gebräunter Butter oder ganz klassisch?','#heidesand #plätzchen #weihnachtsbäckerei #backen',
 'Many small round solid pale golden German butter cookies (Heidesand), flat discs about 4 cm wide without any hole, each with a sparkling coarse sugar crust only around the outer edge, scattered on a vintage plate and a few lying on the table, one broken in half showing a fine crumbly inside. No tin, no box, no packaging, no writing anywhere.'+PZ)
P('KH',0,4,'KHZupfkuchen','Russischer Zupfkuchen','Zupfkuchen',['Cremig und schokoladig!','Mit Kakao-Tupfen!','Jeder liebt ihn!'],
 ['300 g Mehl','2 EL Kakao','200 g Zucker','4 Eier','200 g Butter','500 g Magerquark','1 Pck. Vanillepudding','1 TL Backpulver'],['1 Pck. Vanillezucker','1 Prise Salz'],
 '1 Springform 26 cm, ca. 12 Stücke','ca. 1 Std. 30 Min.',
 'Schokoladiger Mürbeteig, eine cremige Quarkfüllung und obendrauf gezupfte Teigstücke. Der russische Zupfkuchen gehört auf jede Kaffeetafel.',
 ['Mehl, Kakao, Backpulver, 100 g Zucker, 1 Ei und 125 g Butter zu einem Teig verkneten. Zwei Drittel in eine gefettete Springform (26 cm) drücken, einen Rand hochziehen.',
  'Quark, restlichen Zucker, Vanillezucker, Puddingpulver, 3 Eier und 75 g geschmolzene Butter glatt rühren und auf den Boden füllen.',
  'Den restlichen Teig in kleine Stücke zupfen und auf der Füllung verteilen.',
  'Bei 170 °C Ober-/Unterhitze ca. 60 Minuten backen und in der Form auskühlen lassen.'],
 'Zupfkuchen: lauwarm oder kalt aus dem Kühlschrank?','#zupfkuchen #käsekuchen #backen #kuchenliebe',
 'A round Russian pluck cake (Zupfkuchen) with a creamy pale yellow cheesecake filling and dark chocolate crumb pieces scattered on top, one slice cut and lying on a small plate in front showing the dark chocolate base and the creamy white layer.'+PZ)

# =============================== OMAS KOCHTOPF (Di 1.12.) ===============================
P('OK',0,0,'OKApfelpfannkuchen','Omas Apfelpfannkuchen','Apfelpfannkuchen',['Mit Zimt und Zucker!','Goldbraun gebraten!','Wie früher bei Oma!'],
 ['200 g Mehl','3 Eier','350 ml Milch','2 Äpfel','2 EL Zucker','1 TL Zimt','2 EL Butter'],['1 Pck. Vanillezucker','1 Prise Salz'],
 'ca. 6 Pfannkuchen','ca. 35 Minuten',
 'Dicke, saftige Pfannkuchen mit dünnen Apfelscheiben, in Butter goldbraun gebraten und mit Zimt und Zucker bestreut. So fing der Tag bei Oma an.',
 ['Mehl, Eier, Milch, Vanillezucker und Salz zu einem glatten Teig verrühren und 10 Minuten quellen lassen.',
  'Die Äpfel schälen, entkernen und in dünne Scheiben schneiden. Zucker und Zimt mischen.',
  'Etwas Butter in einer Pfanne erhitzen, eine Kelle Teig hineingeben, einige Apfelscheiben darauflegen und bei mittlerer Hitze goldbraun backen. Wenden und fertig braten.',
  'Mit Zimt und Zucker bestreuen und warm servieren.'],
 'Apfelpfannkuchen: mit Zimt und Zucker oder mit Apfelmus?','#apfelpfannkuchen #pfannkuchen #omasrezepte #frühstück',
 'A stack of thick golden brown German apple pancakes with thin caramelized apple slices baked into them, sprinkled with cinnamon sugar, on a white plate with a fork, one pancake folded in front showing the apple slices.'+PZ)
P('OK',0,1,'OKGulaschsuppe','Omas Gulaschsuppe','Gulaschsuppe',['Kräftig und würzig!','Wärmt von innen!','Mit Brot ein Genuss!'],
 ['600 g Rindergulasch','3 Zwiebeln','2 Paprika','3 Kartoffeln','2 EL Tomatenmark','2 EL Paprikapulver','1,2 l Rinderbrühe','2 EL Öl'],['1 Zehe Knoblauch','1 TL Kümmel','1 TL Majoran','Salz, Pfeffer','Schmand zum Servieren'],
 '4 Teller','ca. 1 Std. 45 Min.',
 'Kräftige Gulaschsuppe mit zartem Rindfleisch, Paprika und Kartoffeln, so wie sie auf dem Weihnachtsmarkt aus dem großen Kessel kommt. Dazu ein frisches Brötchen.',
 ['Das Fleisch in kleine Würfel schneiden und im heißen Öl portionsweise kräftig anbraten. Die gewürfelten Zwiebeln dazugeben und glasig dünsten.',
  'Tomatenmark und Paprikapulver kurz mitrösten, mit der Brühe ablöschen, Knoblauch, Kümmel und Majoran zugeben und zugedeckt 60 Minuten köcheln lassen.',
  'Kartoffeln und Paprika würfeln, dazugeben und weitere 25 Minuten köcheln lassen. Mit Salz und Pfeffer abschmecken und mit einem Klecks Schmand servieren.'],
 'Gulaschsuppe: mit Brötchen oder mit Brot?','#gulaschsuppe #suppe #omasrezepte #hausmannskost',
 'A rustic bowl of thick dark red Hungarian goulash soup with tender beef cubes, potato cubes and red bell pepper pieces, a little sour cream on top, a crusty bread roll beside the bowl.'+PZ)
P('OK',0,2,'OKBratkartoffeln','Bratkartoffeln mit Spiegelei','Bratkartoffeln',['Richtig knusprig!','Mit Speck und Zwiebeln!','Omas Geheimtipp!'],
 ['1 kg Kartoffeln','100 g Speckwürfel','2 Zwiebeln','4 Eier','3 EL Butterschmalz','1 Bund Schnittlauch'],['Salz, Pfeffer','1 TL Paprikapulver','Kartoffeln am besten festkochend'],
 '4 Portionen','ca. 45 Minuten',
 'Knusprige Bratkartoffeln mit Speck und Zwiebeln, dazu ein Spiegelei mit flüssigem Eigelb. Omas Trick: die Kartoffeln am Vortag kochen.',
 ['Die Kartoffeln mit Schale kochen, abkühlen lassen (am besten über Nacht), pellen und in Scheiben schneiden.',
  'Das Butterschmalz in einer großen Pfanne erhitzen, die Kartoffeln darin bei mittlerer Hitze 15 Minuten braten und nur selten wenden.',
  'Speck und Zwiebelwürfel dazugeben und weitere 5 Minuten braten. Mit Salz, Pfeffer und Paprika würzen.',
  'In einer zweiten Pfanne die Spiegeleier braten und mit Schnittlauch auf den Bratkartoffeln servieren.'],
 'Bratkartoffeln: mit Spiegelei oder mit Sülze?','#bratkartoffeln #spiegelei #omasrezepte #hausmannskost',
 'A plate of golden crispy German fried potatoes cut into round thin slices (Bratkartoffeln, not wedges) mixed with small bacon cubes and golden white onion pieces, topped with a sunny side up fried egg with a runny yolk and fresh chopped chives, behind it a black cast iron pan full of the same golden fried potato slices.'+PZ)
P('OK',0,3,'OKJaegerschnitzel','Jägerschnitzel mit Spätzle','Jägerschnitzel',['Mit Pilzrahmsoße!','Zart und knusprig!','Der Sonntagsklassiker!'],
 ['4 Schweineschnitzel','2 Eier','100 g Semmelbrösel','400 g Champignons','1 Zwiebel','200 ml Sahne','200 ml Brühe','500 g Spätzle'],['3 EL Mehl','Butterschmalz zum Braten','Salz, Pfeffer','Petersilie'],
 '4 Portionen','ca. 50 Minuten',
 'Paniertes Schnitzel mit cremiger Champignon-Rahmsoße und Spätzle. So gab es das bei Oma am Sonntag und so schmeckt es heute noch am besten.',
 ['Die Schnitzel dünn klopfen, salzen und pfeffern und nacheinander in Mehl, verquirlten Eiern und Semmelbröseln wenden. In heißem Butterschmalz von jeder Seite 3–4 Minuten goldbraun braten.',
  'Zwiebel würfeln, Champignons in Scheiben schneiden und in etwas Butterschmalz kräftig anbraten. Mit Brühe und Sahne ablöschen, 5 Minuten einköcheln lassen und abschmecken.',
  'Die Spätzle nach Packungsangabe zubereiten und mit Schnitzel und Pilzsoße anrichten. Mit Petersilie bestreuen.'],
 'Jägerschnitzel: paniert oder natur?','#jägerschnitzel #schnitzel #spätzle #omasrezepte',
 'A golden crispy breaded pork schnitzel on a white plate covered half with creamy mushroom cream sauce with sliced champignons, a portion of buttery German egg noodles (Spätzle) beside it, sprinkled with fresh parsley.'+PZ)
P('OK',0,4,'OKGefuelltePaprika','Omas gefüllte Paprika','Gefüllte Paprika',['In Tomatensoße!','Saftig und würzig!','Wie bei Oma!'],
 ['4 Paprikaschoten','400 g Hackfleisch','100 g Reis','1 Zwiebel','1 Ei','500 g passierte Tomaten','100 g Reibekäse','1 TL Paprikapulver'],['1 Zehe Knoblauch','1 TL Zucker','Salz, Pfeffer','Petersilie'],
 '4 Portionen, 1 Auflaufform','ca. 1 Std. 10 Min.',
 'Bunte Paprika gefüllt mit Hackfleisch und Reis, im Ofen in fruchtiger Tomatensoße geschmort und mit Käse überbacken. Ein Gericht wie aus Omas Kochbuch.',
 ['Den Reis nach Packungsangabe halb gar kochen. Hack mit Reis, gewürfelter Zwiebel, Knoblauch, Ei, Paprikapulver, Salz und Pfeffer verkneten.',
  'Von den Paprika einen Deckel abschneiden, die Kerne entfernen und die Schoten mit der Hackmasse füllen.',
  'Die passierten Tomaten mit Zucker, Salz und Pfeffer in eine Auflaufform geben, die Paprika hineinsetzen, mit Käse bestreuen und die Deckel daneben legen.',
  'Bei 180 °C Ober-/Unterhitze ca. 45 Minuten backen.'],
 'Gefüllte Paprika: mit Reis oder mit Kartoffelpüree?','#gefülltepaprika #hackfleisch #omasrezepte #auflauf',
 'Four stuffed red, yellow and green bell peppers filled with minced meat and rice, topped with melted golden cheese, standing in a rustic baking dish in a rich red tomato sauce, one pepper cut open on a plate in front showing the filling.'+PZ)

# =============================== HEISSLUFTHELD (Di 1.12.) ===============================
H(0,0,'HHLaugenbrezeln','Laugenbrezeln aus dem Airfryer','Wie vom Bäcker:',['LAUGEN-','BREZELN'],
 [Z('500 g','Mehl','mehl'),Z('250 ml','Milch','milch'),Z('½ Würfel','Hefe','frische_hefe'),Z('40 g','Butter','butter'),Z('1 TL','Salz','salz'),Z('3 EL','Natron','natron'),Z('2 EL','Grobes Salz','salz_grobes_salz')],['1 TL Zucker','1 l Wasser für die Lauge'],
 '8 Brezeln','ca. 45 Min. + 1 Std. Gehzeit',
 'Knusprige Laugenbrezeln mit grobem Salz wie frisch vom Bäcker. Im Airfryer werden sie außen glänzend braun und innen schön weich.',
 ['Hefe und Zucker in der lauwarmen Milch auflösen, mit Mehl, weicher Butter und Salz 8 Minuten zu einem glatten Teig kneten und 1 Stunde gehen lassen.',
  'Den Teig in 8 Stücke teilen, zu langen Strängen rollen und zu Brezeln schlingen. 1 l Wasser mit dem Natron aufkochen und jede Brezel 30 Sekunden darin baden.',
  'Mit grobem Salz bestreuen, oben einschneiden und auf Backpapier in den Korb legen. Im Airfryer bei 180 °C 10–12 Minuten backen.'],
 'Brezeln: mit Butter oder pur?','#laugenbrezeln #airfryer #heißluftfritteuse #backen',
 'Large glossy dark brown German lye pretzels sprinkled with coarse white salt fill the foreground: four big pretzels on a wooden board in the front and two more pretzels clearly visible lying inside the pulled-out drawer basket, one pretzel torn open showing the soft white crumb. The food is large and close to the camera, the air fryer is smaller in the background.'+PH)
H(0,1,'HHKraeuterhaehnchen','Hähnchenbrust mit Kräuterkruste aus dem Airfryer','Saftig mit Kruste:',['KRÄUTER-','HÄHNCHEN'],
 [Z('4 Stück','Hähnchenbrust','haehnchenbrust'),Z('50 g','Semmelbrösel','semmelbroesel'),Z('30 g','Parmesan','parmesan'),Z('2 TL','Ital. Kräuter','italienische_kraeuter'),Z('3 EL','Olivenöl','olivenoel'),Z('1 Zehe','Knoblauch','knoblauch'),Z('1 TL','Salz','salz')],['Pfeffer','Zitronenspalten zum Servieren'],
 '4 Portionen','ca. 25 Minuten',
 'Saftige Hähnchenbrust mit einer goldenen Kruste aus Bröseln, Parmesan und Kräutern. Im Airfryer bleibt das Fleisch innen zart und wird außen schön knusprig.',
 ['Semmelbrösel, geriebenen Parmesan, Kräuter, gepressten Knoblauch und 2 EL Olivenöl zu einer krümeligen Masse mischen.',
  'Die Hähnchenbrüste salzen und pfeffern, mit dem restlichen Öl bestreichen und die Kräutermasse fest andrücken.',
  'In den Korb legen und im Airfryer bei 190 °C 16–18 Minuten garen, bis die Kruste goldbraun ist. 3 Minuten ruhen lassen und mit Zitrone servieren.'],
 'Hähnchen: mit Salat oder mit Kartoffeln?','#hähnchenbrust #airfryer #heißluftfritteuse #schnelleküche',
 'Juicy chicken breasts with a golden brown crunchy herb and parmesan crust, two in the basket and one sliced on a plate in front showing the juicy white meat, with lemon wedges.'+PH)
H(0,2,'HHLebkuchenMuffins','Lebkuchen-Muffins aus dem Airfryer','Duften nach Advent:',['LEBKUCHEN-','MUFFINS'],
 [Z('200 g','Mehl','mehl'),Z('100 g','Zucker','zucker'),Z('2 Stück','Eier','eier'),Z('100 g','Butter','butter'),Z('2 TL','Lebkuchengewürz','lebkuchengewuerz'),Z('2 EL','Backkakao','backkakao'),Z('2 TL','Backpulver','backpulver'),Z('100 ml','Milch','milch')],['Puderzucker zum Bestäuben'],
 '12 Mini-Muffins','ca. 30 Minuten',
 'Kleine, saftige Muffins mit Lebkuchengewürz und Kakao, die die ganze Küche nach Weihnachten duften lassen. Im Airfryer in Silikonförmchen in 12 Minuten fertig.',
 ['Weiche Butter mit Zucker cremig rühren und die Eier einzeln unterrühren.',
  'Mehl, Kakao, Lebkuchengewürz und Backpulver mischen und abwechselnd mit der Milch unterrühren.',
  'Den Teig in Silikon-Muffinförmchen füllen, in den Korb stellen und im Airfryer bei 160 °C 11–13 Minuten backen (Stäbchenprobe). Mit Puderzucker bestäuben.'],
 'Lebkuchen-Muffins: mit Puderzucker oder mit Schokoguss?','#lebkuchen #muffins #airfryer #heißluftfritteuse',
 'Small dark brown gingerbread muffins dusted with white powdered sugar fill the foreground: six muffins in red silicone muffin cups clearly visible inside the pulled-out drawer basket and four muffins on a plate in front, one broken open showing the moist dark spiced crumb. The food is large and close to the camera, the air fryer is smaller in the background.'+PH)
H(0,3,'HHSuesskartoffelPommes','Süßkartoffel-Pommes aus dem Airfryer','Knusprig ohne Fritteuse:',['SÜSSKARTOFFEL-','POMMES'],
 [Z('800 g','Süßkartoffeln','suesskartoffeln'),Z('1 EL','Speisestärke','speisestaerke'),Z('2 EL','Olivenöl','olivenoel'),Z('1 TL','Paprikapulver','paprikapulver'),Z('1 Zehe','Knoblauch','knoblauch'),Z('1 TL','Salz','salz')],['Pfeffer','Kräuterdip zum Servieren'],
 '4 Portionen','ca. 30 Minuten',
 'Knusprige Süßkartoffel-Pommes mit Paprika und Knoblauch, ganz ohne Frittierfett. Der Trick mit der Stärke macht sie außen richtig kross.',
 ['Die Süßkartoffeln schälen und in gleich dicke Stifte schneiden. 30 Minuten in kaltem Wasser einweichen und gut trocken tupfen.',
  'Mit der Stärke bestäuben, dann mit Öl, Paprikapulver, gepresstem Knoblauch, Salz und Pfeffer mischen.',
  'In zwei Portionen locker in den Korb geben und im Airfryer bei 200 °C 14–16 Minuten knusprig garen, dabei zweimal schütteln. Mit Dip servieren.'],
 'Süßkartoffel-Pommes: mit Kräuterdip oder mit Ketchup?','#süßkartoffelpommes #airfryer #heißluftfritteuse #pommes',
 'A big pile of crispy orange sweet potato fries seasoned with paprika fills the foreground on a plate with a small bowl of white herb dip, and more sweet potato fries are clearly visible inside the pulled-out drawer basket. The food is large and close to the camera, the air fryer is smaller in the background.'+PH)
H(0,4,'HHGefuellteChampignons','Gefüllte Champignons aus dem Airfryer','Perfekt als Snack:',['GEFÜLLTE','CHAMPIGNONS'],
 [Z('12 Stück','Champignons (groß)','champignons'),Z('150 g','Frischkäse','frischkaese_light'),Z('80 g','Kochschinken','kochschinken'),Z('50 g','Reibekäse','reibekaese'),Z('1 Zehe','Knoblauch','knoblauch'),Z('1 EL','Schnittlauch','schnittlauch'),Z('1 Prise','Salz','salz')],['Pfeffer'],
 '12 Stück','ca. 25 Minuten',
 'Große Champignons gefüllt mit Frischkäse, Schinken und Kräutern, mit Käse überbacken. Der perfekte Snack für den Feierabend oder fürs Buffet.',
 ['Die Champignons putzen, die Stiele herausdrehen und fein hacken.',
  'Frischkäse mit gewürfeltem Schinken, den Pilzstielen, gepresstem Knoblauch, Schnittlauch, Salz und Pfeffer verrühren und in die Pilzköpfe füllen.',
  'Mit Reibekäse bestreuen, in den Korb setzen und im Airfryer bei 180 °C 10–12 Minuten garen, bis der Käse goldbraun ist.'],
 'Gefüllte Champignons: als Snack oder als Beilage?','#gefülltechampignons #airfryer #heißluftfritteuse #fingerfood',
 'Twelve large white mushroom caps stuffed with a creamy cheese and ham filling and topped with golden melted bubbling cheese and chopped chives, some in the basket and six on a plate in front, one cut in half showing the creamy filling.'+PH)
