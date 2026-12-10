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
 ['250 g Butter','250 g Zucker','5 Eier','200 g Mehl','250 g Haselnüsse','1 Pck. Backpulver','100 ml Milch','200 g Schokolade'],
 ['Haselnüsse gemahlen, Schokolade zartbitter','1 Päckchen Vanillezucker','1 Prise Salz','1 EL Kokosöl für den Guss','Gehackte Haselnüsse zum Bestreuen'],
 '1 Backblech (ca. 25 × 35 cm), 20 Stücke','ca. 1 Stunde',
 'Omas Nusskuchen vom Blech ist der Kuchen, der auf keiner Kaffeetafel fehlen darf: ein saftiger Rührteig mit ganz viel gemahlenen Haselnüssen und obendrauf ein glänzender Schokoguss. Er hält sich in der Dose mehrere Tage und schmeckt am zweiten Tag sogar noch besser.',
 ['Butter, Zucker, Vanillezucker und Salz cremig rühren, die Eier einzeln unterrühren.',
  'Mehl, gemahlene Haselnüsse und Backpulver mischen und abwechselnd mit der Milch unterrühren.',
  'Den Teig auf ein gefettetes Backblech streichen und bei 175 °C Ober-/Unterhitze 25–30 Minuten backen. Auskühlen lassen.',
  'Die Schokolade mit dem Kokosöl schmelzen, auf dem Kuchen verstreichen, mit gehackten Haselnüssen bestreuen und fest werden lassen. In 20 Stücke schneiden.'],
 'Nusskuchen: mit Schokoguss oder mit Puderzucker?','#nusskuchen #blechkuchen #kuchen #backen #omasrezepte',
 'A rectangular German hazelnut sheet cake (Nusskuchen vom Blech) on a vintage baking tray, covered with a glossy dark chocolate glaze sprinkled with chopped hazelnuts, cut into neat squares, two squares lying in front on a small vintage plate clearly showing the moist golden brown nutty sponge with the thin dark chocolate layer on top, a few whole hazelnuts beside the plate.'+PZ)
P('KH',0,1,'KHMandelhoernchen','Omas Marzipan-Hörnchen','Marzipan-Hörnchen',['Mit Marzipan!','Schokospitzen!','Schnell gemacht!'],
 ['1 Rolle Blätterteig','150 g Marzipan','1 Eigelb','2 EL Milch','30 g Mandeln','100 g Schokolade','1 EL Puderzucker','1 Prise Zimt'],
 ['Marzipan-Rohmasse, Mandeln als Blättchen, Schokolade zartbitter'],
 '12 Stück, 1 Backblech','ca. 35 Minuten + Abkühlzeit',
 'Omas Marzipan-Hörnchen sind schnell gemacht und schmecken wie vom Bäcker: knuspriger Blätterteig, innen eine weiche Marzipanfüllung, obendrauf Mandelblättchen und die Spitzen in Schokolade getaucht. Perfekt zum Kaffee im Advent.',
 ['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Den Blätterteig entrollen und in 12 lange Dreiecke schneiden.',
  'Das Marzipan mit Puderzucker und Zimt verkneten, in 12 Stücke teilen und zu kleinen Rollen formen. Je eine Rolle auf die breite Seite eines Dreiecks legen, zur Spitze hin aufrollen und zum Hörnchen biegen.',
  'Die Hörnchen auf ein Backblech mit Backpapier setzen, mit Eigelb und Milch bestreichen, mit Mandelblättchen bestreuen und 15–18 Minuten goldbraun backen.',
  'Auskühlen lassen, die Schokolade schmelzen und beide Spitzen hineintauchen. Auf Backpapier fest werden lassen.'],
 'Marzipan: liebst du es oder lässt du es lieber weg?','#marzipan #hörnchen #weihnachtsbäckerei #backen #omasrezepte',
 'Golden puff pastry crescents filled with marzipan, sprinkled with sliced almonds, both ends dipped in dark chocolate, piled on a vintage plate.'+PZ)

# =============================== OMAS KOCHTOPF (Fr 11.12.) ===============================
P('OK',0,0,'OKSchinkennudeln','Omas Schinkennudeln mit Spiegelei','Schinkennudeln',['Schnell gemacht!','Wie früher!','Mit Spiegelei!'],
 ['500 g Bandnudeln','200 g Kochschinken','6 Eier','1 Zwiebel','3 EL Butter','Salz und Pfeffer','1 Prise Muskat','Etwas Schnittlauch'],
 ['Wer mag: 50 g geriebener Käse'],
 '4 Portionen','ca. 25 Minuten',
 'Omas Schinkennudeln sind das schnelle Essen von früher: Bandnudeln in Butter angebraten, mit Kochschinken und Zwiebeln, ein paar Eier in der Pfanne mit gestockt, und obendrauf kommt für jeden ein Spiegelei. Dazu ein grüner Salat, und alle sind glücklich.',
 ['Die Nudeln in Salzwasser bissfest kochen und abgießen. Die Zwiebel in feine Ringe, den Schinken in Streifen schneiden.',
  '2 EL Butter in einer großen Pfanne erhitzen, Zwiebel und Schinken darin 3 Minuten anbraten. Die Nudeln dazugeben und unter Wenden 5 Minuten leicht anrösten.',
  '2 Eier mit Salz, Pfeffer und Muskat verquirlen, über die Nudeln gießen und unter Wenden stocken lassen.',
  'In einer zweiten Pfanne in der restlichen Butter 4 Spiegeleier braten. Die Nudeln auf Teller verteilen, je ein Spiegelei daraufsetzen und mit Schnittlauch bestreuen.'],
 'Schinkennudeln: mit Spiegelei oder mit Käse überbacken?','#schinkennudeln #nudeln #hausmannskost #schnellerezepte #omasrezepte',
 'German ham noodles in a black cast iron pan with scrambled egg, a plate in front with a fried egg on top.'+PZ)

# =============================== HEISSLUFTHELD (Fr 11.12.) ===============================
H(0,0,'HHSmashed','Parmesan-Kartoffeln aus dem Airfryer','Außen knusprig, innen cremig:',['PARMESAN-','KARTOFFELN'],
 [Z('800 g','Kleine Kartoffeln (Drillinge)','kartoffeln'),Z('2 EL','Olivenöl','olivenoel'),Z('40 g','Parmesan (gerieben)','parmesan'),Z('2 Zehen','Knoblauch','knoblauch'),Z('1 TL','Paprikapulver','paprikapulver'),Z('150 g','Joghurt oder Skyr','skyr')],['Salz und Pfeffer','Etwas Schnittlauch für den Dip'],
 '4 Portionen als Beilage','ca. 30 Minuten',
 'Parmesan-Kartoffeln aus dem Airfryer sind die Beilage, die immer zuerst weg ist: kleine Kartoffeln mit Schale, halbiert und mit der Schnittfläche in Parmesan gedrückt. Außen goldbraun mit knuspriger Käsekruste, innen weich und cremig, und das mit nur wenig Öl.',
 ['Die Kartoffeln waschen, trocken tupfen und halbieren. Olivenöl mit gepresstem Knoblauch, Paprikapulver, Salz und Pfeffer verrühren und die Kartoffeln darin wenden.',
  'Die Schnittflächen fest in den Parmesan drücken.',
  'Die Kartoffeln mit der Käseseite nach oben in den Korb legen und im Airfryer bei 200 °C 18–20 Minuten goldbraun und knusprig backen.',
  'Für den Dip Joghurt mit Salz, Pfeffer und gehacktem Schnittlauch verrühren und zu den heißen Kartoffeln servieren.'],
 'Parmesan-Kartoffeln: als Beilage oder als Snack mit Dip?','#parmesankartoffeln #airfryer #heißluftfritteuse #kartoffeln',
 'A white plate with many golden brown crispy smashed potatoes (small boiled potatoes pressed flat and roasted with a golden parmesan crust and crispy edges) in the foreground, one potato broken in half showing the soft fluffy inside, a small bowl of white yogurt dip with chopped chives beside them on the plate, a few more smashed potatoes lie inside the black non-stick drawer basket that is pulled out of the air fryer. The food is large and close to the camera. Exactly one air fryer is visible in the whole picture, there is no second appliance anywhere in the background.'+PH)
