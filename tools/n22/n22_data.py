# -*- coding: utf-8 -*-
# N22 – Nischenseiten Fr 18.12.2026. Kev 4.12., 10:22: „Heißluftheld und Omas Kochtopf 1 Bild am Tag“ → Kuchenherz 2 Bilder (12:00, 20:00) + Reel 18:45,
# Heißluftheld und Omas Kochtopf je 1 Bild um 12:00.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos: Hugging Face Inference (Qwen-Image) über Kevs HF-Guthaben
# (Kev 30.11.: „Mit Huggingface guthaben“), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N21 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-18']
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





# =============================== KUCHENHERZ (Fr 18.12.) ===============================
P('KH',0,0,'KHSelters','Omas Selterskuchen vom Blech','Selterskuchen',['Fluffig & saftig!','Vom Blech!','Wie bei Oma!'],
 ['4 Eier','300 g Zucker','200 ml Öl','200 ml Sprudel','400 g Mehl','1 Pck. Backpulver','+ 250 g Puderzucker','+ 4 EL Zitronensaft'],
 ['1 Pck. Vanillezucker','1 Prise Salz'],
 '1 Backblech, ca. 20 Stücke','ca. 45 Minuten',
 'Omas Selterskuchen vom Blech: ein ganz einfacher Rührteig, der durch das Mineralwasser mit Kohlensäure herrlich fluffig und saftig wird. Obendrauf kommt ein Zitronenguss. Der Kuchen gelingt immer und bleibt tagelang frisch.',
 ['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein tiefes Backblech mit Backpapier auslegen.',
  'Eier, Zucker, Vanillezucker und Salz 5 Minuten hell und schaumig schlagen. Erst das Öl, dann den Sprudel (Mineralwasser mit Kohlensäure) kurz unterrühren.',
  'Mehl und Backpulver mischen, darübersieben und nur kurz unterrühren, bis ein glatter Teig entsteht. Auf dem Blech verstreichen.',
  '25–30 Minuten goldgelb backen (Stäbchenprobe) und abkühlen lassen. Puderzucker mit Zitronensaft zu einem dicken Guss verrühren, auf dem Kuchen verstreichen und fest werden lassen.'],
 'Selterskuchen: mit Zitronenguss oder mit Schokoguss?','#selterskuchen #blechkuchen #rührkuchen #backen #omasrezepte',
 'A rectangular German Selterskuchen sheet cake cut into squares on a vintage wooden cutting board: a fluffy pale golden sponge sheet cake about 3 cm high with a smooth opaque white lemon sugar icing on top, one square in front on a vintage plate clearly showing the airy light yellow crumb from the side under the white icing, no fruit, no chocolate, no sprinkles, no cream, no powdered sugar dusting.'+PZ)
P('KH',0,1,'KHRumkugeln','Omas Rumkugeln','Rumkugeln',['Ohne Backen!','Zartschmelzend!','Wie bei Oma!'],
 ['200 g Schokolade','100 g weiche Butter','100 g Puderzucker','3 EL Rum','100 g Schokostreusel'],
 ['1 EL Backkakao','1 Pck. Vanillezucker','1 Prise Salz'],
 'ca. 30 Stück','ca. 30 Minuten + 2 Stunden Kühlzeit',
 'Omas Rumkugeln: zartschmelzende Schokokugeln mit einem Schuss Rum, in Schokostreuseln gewälzt. Sie werden nicht gebacken, nur gerührt, gekühlt und gerollt. Für Kinder einfach den Rum durch Orangensaft ersetzen.',
 ['Die Schokolade (am besten Zartbitter) in Stücke brechen, über dem warmen Wasserbad schmelzen und lauwarm abkühlen lassen.',
  'Die weiche Butter mit Puderzucker, Vanillezucker und Salz cremig rühren. Die Schokolade, den Kakao und den Rum unterrühren.',
  'Die Masse zugedeckt etwa 2 Stunden kalt stellen, bis sie sich formen lässt.',
  'Mit einem Teelöffel kleine Portionen abstechen, mit kühlen Händen zu Kugeln rollen und in den Schokostreuseln wälzen. In einer Dose im Kühlschrank aufbewahren.'],
 'Rumkugeln: mit Rum oder lieber ohne?','#rumkugeln #pralinen #ohnebacken #weihnachtsbäckerei #omasrezepte',
 'Many small round German rum truffle balls (Rumkugeln) piled on a vintage plate: dark chocolate balls about 3 cm, each completely coated in dark chocolate sprinkles (chocolate vermicelli), a few more in small white paper praline cups on the cloth in front, one ball cut in half showing the smooth dark chocolate inside, no cocoa powder dusting, no coconut, no nuts, no bottle, no glasses.'+PZ)

# =============================== OMAS KOCHTOPF (Fr 18.12.) ===============================
P('OK',0,0,'OKSzegediner','Omas Szegediner Gulasch','Szegediner Gulasch',['Mit Sauerkraut!','Aus einem Topf!','Wie bei Oma!'],
 ['800 g Gulaschfleisch','500 g Sauerkraut','3 Zwiebeln','2 EL Paprikapulver','500 ml Fleischbrühe','200 g Schmand','800 g Kartoffeln'],
 ['2 EL Öl','1 EL Tomatenmark','1 TL Kümmel','2 Lorbeerblätter','Salz und Pfeffer','Etwas Petersilie'],
 '4 Portionen, großer Topf','ca. 1 Stunde 45 Minuten',
 'Omas Szegediner Gulasch: zartes Schweinegulasch, das mit Sauerkraut, Paprika und Kümmel langsam im Topf schmort. Zum Schluss kommt ein Klecks Schmand dazu. Mit Salzkartoffeln ein richtiges Winteressen, das aufgewärmt noch besser schmeckt.',
 ['Die Zwiebeln würfeln. Das Fleisch im heißen Öl portionsweise kräftig anbraten, dann die Zwiebeln dazugeben und glasig dünsten.',
  'Tomatenmark und Paprikapulver kurz mitrösten, mit der Brühe ablöschen, Kümmel und Lorbeer dazugeben und zugedeckt 45 Minuten leise schmoren.',
  'Das Sauerkraut etwas ausdrücken, untermischen und weitere 40 Minuten schmoren, bis das Fleisch zart ist. In der Zeit die Kartoffeln schälen und in Salzwasser kochen.',
  'Mit Salz und Pfeffer abschmecken, die Hälfte vom Schmand unterrühren und mit dem restlichen Schmand, Salzkartoffeln und etwas Petersilie servieren.'],
 'Szegediner Gulasch: mit Kartoffeln oder mit Knödeln?','#szegedinergulasch #gulasch #sauerkraut #hausmannskost #omasrezepte',
 'A vintage enamel pot and a deep vintage plate with German Szegediner goulash: tender browned pork goulash cubes in a thick reddish-brown paprika sauce mixed with pale sauerkraut strands, a dollop of white sour cream on top, three boiled peeled yellow potatoes beside the goulash on the plate, sprinkled with a little chopped parsley, a ladle in the pot, no noodles, no dumplings, no eggs, no bread, no sausages.'+PZ)

# =============================== HEISSLUFTHELD (Fr 18.12.) ===============================
H(0,0,'HHFetaTaschen','Feta im Blätterteig mit Honig aus dem Airfryer','Nur 5 Zutaten:',['FETA IM','BLÄTTERTEIG'],
 [Z('1 Rolle','Blätterteig','blaetterteig'),Z('2 Stück','Feta (je 180 g)','feta_light'),Z('1 Stück','Ei','ei'),Z('2 EL','Sesam','sesam'),Z('2 EL','Honig','honig')],[],
 '4 Stück','ca. 20 Minuten',
 'Feta im Blätterteig aus dem Airfryer: außen knuspriger Blätterteig mit Sesam, innen warmer, cremiger Feta und obendrauf ein Löffel Honig. Süß und salzig zusammen, mit nur 5 Zutaten und in 12 Minuten fertig. Passt als Vorspeise, zum Salat oder aufs Silvester-Buffet.',
 ['Den Blätterteig entrollen und in 4 Rechtecke schneiden. Die beiden Feta-Stücke quer halbieren.',
  'Je ein Stück Feta auf ein Teigrechteck legen, den Teig wie einen Briefumschlag darüberklappen und die Ränder gut andrücken.',
  'Die Päckchen mit verquirltem Ei bestreichen und mit Sesam bestreuen.',
  'Mit etwas Abstand in den Korb legen und im Airfryer bei 180 °C 10–12 Minuten goldbraun backen. Mit Honig beträufeln und warm servieren.'],
 'Feta mit Honig: süß und salzig zusammen, magst du das?','#feta #blätterteig #airfryer #heißluftfritteuse',
 'A wooden board with four flat rectangular golden brown puff pastry parcels folded like small envelopes, glossy egg-washed, sprinkled with white sesame seeds and drizzled with glossy golden honey, one parcel cut in half in front showing a thick block of soft white feta cheese inside the flaky pastry, a small white bowl of golden honey beside, two more parcels in the air fryer basket behind, not croissants, not rolls, no salad, no tomatoes, no olives, no fried eggs.'+PH)
