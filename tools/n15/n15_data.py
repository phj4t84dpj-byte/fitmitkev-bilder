# -*- coding: utf-8 -*-
# N15 – Nischenseiten Fr 11.12.2026. Kev 4.12., 10:22: „Heißluftheld und Omas Kochtopf 1 Bild am Tag“ → Kuchenherz 2 Bilder (12:00, 20:00) + Reel 18:45,
# Heißluftheld und Omas Kochtopf je 1 Bild um 12:00.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos: Hugging Face Inference (Qwen-Image) über Kevs HF-Guthaben
# (Kev 30.11.: „Mit Huggingface guthaben“), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N14 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-11']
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


# =============================== KUCHENHERZ (Fr 11.12.) ===============================
P('KH',0,0,'KHNusskuchen','Omas Nusskuchen vom Blech','Nusskuchen',['Schön saftig!','Mit Schokoguss!','Wie bei Oma!'],
 ['250 g Butter','250 g Zucker','5 Eier','200 g Mehl','250 g Haselnüsse','1 Päckchen Backpulver','100 ml Milch','200 g Zartbitterschoko'],
 ['Haselnüsse gemahlen','1 Päckchen Vanillezucker','1 Prise Salz','1 EL Kokosöl für den Guss','Gehackte Haselnüsse zum Bestreuen'],
 '1 Backblech (ca. 25 × 35 cm), 20 Stücke','ca. 1 Stunde',
 'Omas Nusskuchen vom Blech ist der Kuchen, der auf keiner Kaffeetafel fehlen darf: ein saftiger Rührteig mit ganz viel gemahlenen Haselnüssen und obendrauf ein glänzender Schokoguss. Er hält sich in der Dose mehrere Tage und schmeckt am zweiten Tag sogar noch besser.',
 ['Butter, Zucker, Vanillezucker und Salz cremig rühren, die Eier einzeln unterrühren.',
  'Mehl, gemahlene Haselnüsse und Backpulver mischen und abwechselnd mit der Milch unterrühren.',
  'Den Teig auf ein gefettetes Backblech streichen und bei 175 °C Ober-/Unterhitze 25–30 Minuten backen. Auskühlen lassen.',
  'Die Schokolade mit dem Kokosöl schmelzen, auf dem Kuchen verstreichen, mit gehackten Haselnüssen bestreuen und fest werden lassen. In 20 Stücke schneiden.'],
 'Nusskuchen: mit Schokoguss oder mit Puderzucker?','#nusskuchen #blechkuchen #kuchen #backen #omasrezepte',
 'A rectangular German hazelnut sheet cake (Nusskuchen vom Blech) on a vintage baking tray, covered with a glossy dark chocolate glaze sprinkled with chopped hazelnuts, cut into neat squares, two squares lying in front on a small vintage plate clearly showing the moist golden brown nutty sponge with the thin dark chocolate layer on top, a few whole hazelnuts beside the plate.'+PZ)
P('KH',0,1,'KHMandelhoernchen','Omas Mandelhörnchen','Mandelhörnchen',['Wie vom Bäcker!','Mit Schokolade!','Schön saftig!'],
 ['200 g Marzipan-Rohmasse','80 g Puderzucker','1 Eiweiß','100 g Mandelblättchen','100 g Zartbitterschoko','1 EL Mehl','1 Prise Salz','Etwas Wasser'],
 ['Puderzucker gesiebt','Schokolade zum Eintauchen der Spitzen'],
 'ca. 14 Stück, 1 Backblech','ca. 40 Minuten + Abkühlzeit',
 'Omas Mandelhörnchen sind wie vom Bäcker: innen weich und saftig aus Marzipan, außen knusprig mit gerösteten Mandelblättchen und mit Schokoladenspitzen. Mit nur wenigen Zutaten sind sie schnell gemacht und ein schönes Geschenk aus der Küche.',
 ['Das Marzipan grob raspeln und mit Puderzucker, Eiweiß, Mehl und einer Prise Salz zu einer glatten, festen Masse verkneten.',
  'Die Masse in 14 Portionen teilen, mit nassen Händen zu kleinen Rollen formen und in den Mandelblättchen wälzen. Zu Hörnchen biegen und auf ein Backblech mit Backpapier legen.',
  'Bei 180 °C Ober-/Unterhitze 12–15 Minuten goldbraun backen und auf dem Blech auskühlen lassen.',
  'Die Schokolade schmelzen, die Enden der Hörnchen hineintauchen und auf Backpapier fest werden lassen.'],
 'Mandelhörnchen: mit Schokospitzen oder ganz ohne?','#mandelhörnchen #marzipan #weihnachtsbäckerei #backen #omasrezepte',
 'Many golden crescent-shaped German almond horns (Mandelhörnchen) covered with toasted sliced almonds, both ends dipped in glossy dark chocolate, piled on a vintage plate, one almond horn broken in half in front showing the soft moist pale marzipan inside, a small bowl of sliced almonds beside the plate.'+PZ)

# =============================== OMAS KOCHTOPF (Fr 11.12.) ===============================
P('OK',0,0,'OKSchinkennudeln','Omas Schinkennudeln mit Ei','Schinkennudeln',['Schnell gemacht!','Wie früher!','Schön deftig!'],
 ['500 g Bandnudeln','200 g Kochschinken','4 Eier','1 Zwiebel','2 EL Butter','100 ml Milch','Salz und Pfeffer','Etwas Schnittlauch'],
 ['1 Prise Muskat','Wer mag: 50 g geriebener Käse'],
 '4 Portionen','ca. 25 Minuten',
 'Omas Schinkennudeln sind das schnelle Essen von früher: Bandnudeln in Butter angebraten, mit Kochschinken und Zwiebeln, und zum Schluss stocken die Eier in der Pfanne. Dazu ein grüner Salat, und alle sind glücklich.',
 ['Die Nudeln in Salzwasser bissfest kochen und abgießen. Zwiebel fein würfeln, den Schinken in Streifen schneiden.',
  'Die Butter in einer großen Pfanne erhitzen, Zwiebel und Schinken darin 3 Minuten anbraten. Die Nudeln dazugeben und unter Wenden 5 Minuten leicht anrösten.',
  'Die Eier mit Milch, Salz, Pfeffer und Muskat verquirlen, über die Nudeln gießen und unter vorsichtigem Wenden stocken lassen.',
  'Mit Schnittlauch bestreuen und sofort servieren.'],
 'Schinkennudeln: mit Ei oder mit Käse überbacken?','#schinkennudeln #nudeln #hausmannskost #schnellerezepte #omasrezepte',
 'A big black cast iron pan filled with golden pan-fried German ribbon noodles (Schinkennudeln) with strips of pink ham, soft onion pieces and soft scrambled egg mixed through, sprinkled with fresh chopped chives, a wooden spatula in the pan, one full rustic plate of the noodles standing in front with ham strips and egg clearly visible.'+PZ)

# =============================== HEISSLUFTHELD (Fr 11.12.) ===============================
H(0,0,'HHSmashed','Smashed Potatoes aus dem Airfryer','Außen knusprig, innen cremig:',['SMASHED POTATOES','AUS DEM AIRFRYER'],
 [Z('800 g','Kleine Kartoffeln','kartoffeln'),Z('2 EL','Olivenöl','olivenoel'),Z('40 g','Parmesan (gerieben)','parmesan'),Z('2 Zehen','Knoblauch','knoblauch'),Z('1 TL','Paprikapulver','paprikapulver'),Z('150 g','Joghurt oder Skyr','skyr')],['Salz und Pfeffer','Etwas Schnittlauch für den Dip'],
 '4 Portionen als Beilage','ca. 40 Minuten',
 'Smashed Potatoes sind gekochte kleine Kartoffeln, die platt gedrückt und dann knusprig gebacken werden: außen goldbraun mit Parmesan-Kruste, innen weich und cremig. Im Airfryer brauchen sie nur wenig Öl und werden rundherum kross.',
 ['Die Kartoffeln mit Schale in Salzwasser 15–20 Minuten weich kochen und kurz ausdampfen lassen.',
  'Jede Kartoffel mit einem Glas oder einem Kartoffelstampfer flach drücken. Olivenöl mit gepresstem Knoblauch, Paprikapulver, Salz und Pfeffer verrühren und die Kartoffeln damit bestreichen.',
  'Nebeneinander in den Korb legen, mit Parmesan bestreuen und im Airfryer bei 200 °C 12–15 Minuten goldbraun und knusprig backen.',
  'Für den Dip Joghurt mit Salz, Pfeffer und gehacktem Schnittlauch verrühren und zu den heißen Kartoffeln servieren.'],
 'Smashed Potatoes: als Beilage oder als Snack mit Dip?','#smashedpotatoes #airfryer #heißluftfritteuse #kartoffeln',
 'A white plate with many golden brown crispy smashed potatoes (small boiled potatoes pressed flat and roasted with a golden parmesan crust and crispy edges) in the foreground, one potato broken in half showing the soft fluffy inside, a small bowl of white yogurt dip with chopped chives beside them on the plate, a few more smashed potatoes lie inside the black non-stick drawer basket that is pulled out of the air fryer. The food is large and close to the camera. Exactly one air fryer is visible in the whole picture, there is no second appliance anywhere in the background.'+PH)
