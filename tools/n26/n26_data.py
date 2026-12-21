# -*- coding: utf-8 -*-
# N26 – Nischenseiten Di 22.12.2026. Kev 4.12., 10:22: „Heißluftheld und Omas Kochtopf 1 Bild am Tag“ → Kuchenherz 2 Bilder (12:00, 20:00) + Reel 18:45,
# Heißluftheld und Omas Kochtopf je 1 Bild um 12:00.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos heute alle über Higgsfield (gpt_image_2_6, je 0,75 Credits; Qwen malte zuletzt Eier und Croissants dazu), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N25 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-22']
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







# =============================== KUCHENHERZ (Di 22.12.) ===============================
P('KH',0,0,'KHKirschSchmand','Omas Kirsch-Schmand-Kuchen vom Blech','Kirsch-Schmand-Kuchen',['Wie bei Oma!','Saftig & cremig!','Fürs ganze Blech!'],
 ['300 g Mehl','150 g Butter','200 g Zucker','4 Eier','2 Gläser Kirschen','600 g Schmand','2 Pck. Pudding','+ Zimt'],
 ['1 Pck. Backpulver, 1 Pck. Vanillezucker','500 ml Kirschsaft (aus den Gläsern)','1 Prise Salz'],
 '1 Blech, ca. 20 Stücke','ca. 1 Stunde 15 Minuten + Abkühlzeit',
 'Omas Kirsch-Schmand-Kuchen vom Blech: ein lockerer Rührteig, darauf Sauerkirschen im Pudding und obendrauf eine dicke Schicht Schmandcreme mit einem Hauch Zimt. Saftig, cremig und genau richtig für die Kaffeetafel an den Feiertagen.',
 ['Die Kirschen abtropfen lassen und den Saft auffangen. Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech mit Backpapier auslegen.',
  'Weiche Butter, 120 g Zucker, Vanillezucker und Salz cremig rühren, 2 Eier einzeln unterrühren. Mehl und Backpulver unterrühren und den Teig auf das Blech streichen.',
  '500 ml Kirschsaft mit 1 Pck. Puddingpulver und 30 g Zucker unter Rühren aufkochen, die Kirschen unterheben und auf dem Teig verteilen.',
  'Schmand mit 2 Eiern, restlichem Zucker und dem zweiten Puddingpulver glatt rühren und über die Kirschen streichen. 40–45 Minuten backen, auskühlen lassen und mit etwas Zimt bestäuben.'],
 'Kirschkuchen: mit Schmand oder lieber mit Streuseln?','#kirschkuchen #schmandkuchen #blechkuchen #backen #omasrezepte',
 'A German cherry sour cream sheet cake (Kirsch-Schmand-Kuchen) on a vintage baking tray and wooden board: a golden sponge base, a layer of dark red sour cherries in glossy red pudding, a thick smooth pale white sour cream layer on top lightly dusted with cinnamon, cut into squares, two squares lifted out and lying in front on a vintage plate clearly showing the three layers from the side, a cake server beside, no whipped cream, no fresh cherries with stems.'+PZ)
P('KH',0,1,'KHBaumkuchen','Omas Baumkuchen-Schnitten vom Blech','Baumkuchen-Schnitten',['Wie vom Bäcker!','Schicht für Schicht!','Zu Weihnachten!'],
 ['250 g Butter','200 g Zucker','6 Eier','150 g Mehl','100 g Speisestärke','100 g Marzipan','200 g Zartbitter','+ Aprikosen'],
 ['1 Pck. Vanillezucker, 1 Prise Salz','1 TL Backpulver'],
 '1 Blech, ca. 24 Stücke','ca. 1 Stunde 15 Minuten',
 'Omas Baumkuchen-Schnitten vom Blech: Der feine Teig wird Schicht für Schicht unter dem Grill gebacken, bis viele goldene Ringe entstehen. In Stücke geschnitten und in Schokolade getaucht, schmecken sie wie die Baumkuchenspitzen vom Bäcker.',
 ['Butter, Marzipan, Zucker, Vanillezucker und Salz 5 Minuten cremig rühren. Die Eier einzeln unterrühren, dann Mehl, Speisestärke und Backpulver kurz unterheben.',
  'Den Backofengrill vorheizen. Ein Blech mit Backpapier auslegen, 3–4 EL Teig dünn verstreichen und auf der mittleren Schiene 2–3 Minuten goldbraun grillen.',
  'Die nächste dünne Schicht daraufstreichen und wieder grillen. So weitermachen, bis der Teig aufgebraucht ist (ca. 12 Schichten). Dabei immer am Ofen bleiben, die Schichten bräunen schnell.',
  'Abkühlen lassen, mit der Aprikosenkonfitüre bestreichen und in Rauten schneiden. Die Schokolade schmelzen und die Stücke damit überziehen. Fest werden lassen.'],
 'Baumkuchen: mit Zartbitter oder mit Vollmilch?','#baumkuchen #weihnachtsbäckerei #blechkuchen #backen #omasrezepte',
 'German Baumkuchen pieces (Baumkuchenspitzen) on a vintage plate: small diamond-shaped pieces of layered cake fully coated in glossy dark chocolate, several pieces cut open in front clearly showing many thin golden and light yellow horizontal layers like tree rings inside, a few more chocolate-coated pieces stacked behind, no whole round Baumkuchen, no fruit, no candles.'+PZ)

# =============================== OMAS KOCHTOPF (Di 22.12.) ===============================
P('OK',0,0,'OKHirschgulasch','Omas Hirschgulasch mit Preiselbeeren und Spätzle','Hirschgulasch mit Spätzle',['Für die Festtage!','Butterzart!','Wie bei Oma!'],
 ['1 kg Hirschgulasch','3 Zwiebeln','2 Karotten','250 ml Rotwein','500 ml Wildfond','2 EL Tomatenmark','4 EL Preiselbeeren','500 g Spätzle'],
 ['2 EL Öl, 1 EL Mehl','Salz, Pfeffer, 2 Lorbeerblätter, 5 Wacholderbeeren','1 TL Thymian, etwas Petersilie'],
 '4 Portionen, Bräter','ca. 2 Stunden 30 Minuten',
 'Omas Hirschgulasch für die Feiertage: zartes Wildfleisch, langsam in Rotwein und Wildfond geschmort, mit Wacholder und Lorbeer. Dazu Spätzle und ein Löffel Preiselbeeren. Lässt sich wunderbar am Vortag kochen.',
 ['Das Fleisch trocken tupfen und portionsweise im heißen Öl im Bräter rundherum kräftig anbraten. Herausnehmen, salzen und pfeffern.',
  'Zwiebeln und Karotten würfeln und im Bratfett anrösten. Tomatenmark und Mehl kurz mitrösten und mit dem Rotwein ablöschen.',
  'Fleisch, Wildfond, Lorbeer, angedrückte Wacholderbeeren und Thymian dazugeben und zugedeckt bei kleiner Hitze 2 Stunden schmoren, bis das Fleisch weich ist. 2 EL Preiselbeeren einrühren, abschmecken.',
  'Die Spätzle nach Packungsangabe zubereiten. Gulasch mit Spätzle anrichten, mit Petersilie bestreuen und mit den restlichen Preiselbeeren servieren.'],
 'Wild an Weihnachten: Hirschgulasch oder Rehbraten?','#hirschgulasch #wildgericht #spätzle #festessen #omasrezepte',
 'A vintage plate with German venison goulash: tender dark brown pieces of venison in a glossy dark red-brown wine gravy, a generous heap of golden egg spaetzle beside it, a spoonful of red lingonberries on the side, chopped parsley sprinkled over, a cast iron pot with more goulash behind, a fork beside the plate, no dumplings, no red cabbage, no wine glass.'+PZ)

# =============================== HEISSLUFTHELD (Di 22.12.) ===============================
H(0,0,'HHSchweinebauch','Knuspriger Schweinebauch aus dem Airfryer','Krosse Kruste:',['KNUSPRIGER','SCHWEINEBAUCH'],
 [Z('1 kg','Schweinebauch (mit Schwarte)','schweinebauch'),Z('2 EL','Grobes Salz','salz_grobes_salz'),Z('2 Zehen','Knoblauch','knoblauch'),Z('2 EL','Honig','honig'),Z('1 EL','Senf','senf'),Z('1 TL','Paprikapulver','paprikapulver')],['Pfeffer, 1 TL Kümmel'],
 '4 Portionen','ca. 1 Stunde 15 Minuten',
 'Knuspriger Schweinebauch aus dem Airfryer: innen saftig, außen eine Kruste, die beim Anschneiden kracht. Der Trick ist das grobe Salz auf der trockenen Schwarte, den Rest macht die heiße Luft. Dazu passt ein Honig-Senf-Dip.',
 ['Die Schwarte mit einem scharfen Messer im Abstand von 1 cm rautenförmig einschneiden, ohne ins Fleisch zu schneiden. Mit Küchenpapier sehr gut trocken tupfen.',
  'Die Fleischseite mit Pfeffer, Paprikapulver, Kümmel und gepresstem Knoblauch einreiben. Die Schwarte dick mit grobem Salz bestreuen.',
  'Mit der Schwarte nach oben in den Korb legen und bei 160 °C 40 Minuten garen. Das Salz abklopfen und bei 200 °C weitere 15–20 Minuten knusprig backen, bis die Kruste aufpoppt.',
  'Für den Dip Honig und Senf verrühren. Den Schweinebauch 5 Minuten ruhen lassen, in dicke Scheiben schneiden und mit dem Dip servieren.'],
 'Schweinebauch: mit Honig-Senf-Dip oder mit Sauerkraut?','#schweinebauch #krustenbraten #airfryer #heißluftfritteuse',
 'A piece of crispy roasted pork belly with a golden puffed crackling crust on a wooden board, cut into thick slices showing juicy meat layers and the crunchy bubbly crackling on top, a small white bowl of honey mustard dip beside, a few coarse salt flakes on the board, a second piece of crispy pork belly sitting in the air fryer basket behind.'+PH)

ZT={'KHKirschSchmand':['300 g Mehl','150 g Butter (weich)','200 g Zucker','4 Eier','2 Gläser Sauerkirschen (je 350 g abgetropft)','600 g Schmand','2 Päckchen Vanillepuddingpulver','1 TL Zimt zum Bestäuben'],
    'KHBaumkuchen':['250 g Butter (weich)','200 g Zucker','6 Eier','150 g Mehl','100 g Speisestärke','100 g Marzipanrohmasse','200 g Zartbitterschokolade','4 EL Aprikosenkonfitüre'],
    'OKHirschgulasch':['1 kg Hirschgulasch','3 Zwiebeln','2 Karotten','250 ml Rotwein (trocken)','500 ml Wildfond','2 EL Tomatenmark','4 EL Preiselbeeren','500 g Spätzle']}
for _r in R:
    if _r['key'] in ZT: assert len(ZT[_r['key']])==len(_r['zl']); _r['zt']=ZT[_r['key']]
