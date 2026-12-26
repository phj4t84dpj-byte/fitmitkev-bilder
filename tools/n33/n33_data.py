# -*- coding: utf-8 -*-
# N33 – Nischenseiten Di 29.12.2026. Kuchenherz 2 Bilder (12:00, 20:00), Heißluftheld und Omas Kochtopf je 1 Bild um 12:00. Kein Kuchenherz-Reel (Pause seit 24.12.).
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos über Higgsfield (gpt_image_2_6), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N32 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
# Silvester: Käsefüße (guter Rutsch) und Fantakuchen mit Schmand (Kuchenherz), Mitternachtssuppe (Omas Kochtopf), Berliner ohne Fritteuse (Heißluftheld).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-29']
SEITEN={'KH':dict(name='Kuchenherz',blog='7766090',tag='#kuchenherz'),'HH':dict(name='Heißluftheld',blog='7766068',tag='#heißluftheld'),'OK':dict(name='Omas Kochtopf',blog='7766077',tag='#omaskochtopf')}
ST=(" Homemade, on a rustic dark brown wooden table with a beige linen cloth with a thin red stripe, cozy German winter kitchen mood, warm soft natural light, shallow depth of field, "
    "professional food photography, realistic, appetizing, already served, no hands, no people, no text, no labels, no logos, no fir branches, no Christmas decoration. The food sits completely in the lower half of the image with its whole top visible, seen from a slightly elevated angle; "
    "the upper half of the image is only a softly blurred warm brown kitchen background.")
AF=(" The basket is the square pull-out drawer basket of a modern matte black air fryer: the drawer has been pulled out and stands on the table on the right, and the plain unbranded black air fryer itself with its round control dial stands directly behind it on the right and is clearly recognizable; "
    "the air fryer has no logo, no brand name and no lettering at all. All food and the air fryer are placed in the right three quarters of the image, the left quarter of the table is completely empty. Homemade, on a light wooden table, behind it a plain warm beige wall with soft golden bokeh fairy lights out of focus, "
    "cozy warm winter evening mood, natural soft warm light, shallow depth of field, professional food photography, realistic, appetizing, no hands, no people, no text, no logos, no candles, no Christmas decoration, the upper third of the image is plain warm beige background with a few bokeh lights.")
R=[]
def P(seite,tag,slot,key,name,ptitel,herz,zl,ex,aus,zeit,intro,schritte,frage,tags,prompt=''):
    R.append(dict(seite=seite,tag=tag,slot=slot,key=key,name=name,ptitel=ptitel,herz=herz,zl=zl,ex=ex,aus=aus,zeit=zeit,intro=intro,schritte=schritte,frage=frage,tags=tags,prompt=prompt+ST,stil='zettel'))
def H(tag,slot,key,name,hook,titel,zutaten,ex,aus,zeit,intro,schritte,frage,tags,prompt=''):
    R.append(dict(seite='HH',tag=tag,slot=slot,key=key,name=name,hook=hook,titel=titel,zutaten=zutaten,ex=ex,aus=aus,zeit=zeit,intro=intro,schritte=schritte,frage=frage,tags=tags,prompt=prompt+AF,stil='board'))

# =============================== KUCHENHERZ (Di 29.12.) ===============================
P('KH',0,0,'KHKaesefuesse','Omas Käsefüße','Käsefüße',['Für den guten Rutsch!','Würzig und mürbe!','Schnell weggeknabbert!'],
 ['250 g Mehl','200 g Butter','200 g Emmentaler','1 Eigelb','2 EL Milch','1 TL Paprikapulver','½ TL Salz','Kümmel, Sesam, Mohn'],
 [],
 'ca. 40 Stück','ca. 35 Minuten + Kühlzeit',
 'Omas Käsefüße: würziges, mürbes Käsegebäck in Form kleiner Füße, bestreut mit Kümmel, Sesam oder Mohn. Sie standen bei uns an Silvester in einer großen Schale auf dem Tisch, als Gruß für den guten Rutsch ins neue Jahr, und waren immer schon vor Mitternacht leer.',
 ['Mehl, kalte Butter in Stückchen, geriebenen Emmentaler, Paprikapulver und Salz rasch zu einem glatten Teig verkneten. In Folie wickeln und 30 Minuten kalt stellen.',
  'Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Den Teig auf einer bemehlten Fläche etwa 5 mm dick ausrollen und mit einem Fuß-Ausstecher Füße ausstechen. Ohne Ausstecher: Ovale ausschneiden und oben fünf kleine Teigkugeln als Zehen andrücken.',
  'Die Füße auf ein Blech mit Backpapier legen. Das Eigelb mit der Milch verquirlen, die Füße damit bestreichen und mit Kümmel, Sesam oder Mohn bestreuen.',
  '12–15 Minuten goldgelb backen und auf dem Blech abkühlen lassen. In einer Dose bleiben sie eine Woche frisch.'],
 'Käsefüße: Gab es die bei euch auch an Silvester?','#käsefüße #silvester #käsegebäck #backen #omasrezepte',
 'Many small homemade savory cheese shortbread biscuits shaped like little flat feet with five small round toes (German Käsefüße party snack), golden yellow, sprinkled with caraway seeds, sesame seeds and poppy seeds, piled in a vintage white ceramic bowl with a thin blue rim, a few of the little feet lying in front of the bowl on the table, no cheese cubes, no dip, no candles, no sparklers, no champagne.')
P('KH',0,1,'KHFantakuchen','Omas Fantakuchen mit Schmand','Fantakuchen',['Saftig durch die Limo!','Mit Schmand und Sahne!','Ein Blech für alle!'],
 ['4 Eier','250 g Zucker','125 ml Speiseöl','150 ml Fanta','300 g Mehl','2 Dosen Mandarinen','600 g Schmand','400 ml Sahne'],
 ['1 Pck. Backpulver, 4 Pck. Vanillezucker','2 Pck. Sahnesteif, Zimt und Zucker zum Bestreuen'],
 '20 Stücke, 1 Blech','ca. 45 Minuten + Kühlzeit',
 'Omas Fantakuchen mit Schmand: ein saftiger Rührteig mit Orangenlimonade, darauf Mandarinen, eine dicke Schicht Schmand-Sahne und obendrauf Zimt und Zucker. Dieses Blech gab es bei uns auf jeder Feier, und an Silvester war es als Erstes leer.',
 ['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und ein tiefes Backblech mit Backpapier auslegen. Die Eier mit dem Zucker und 1 Pck. Vanillezucker schaumig schlagen, Öl und Fanta unterrühren. Mehl und Backpulver mischen und kurz unterrühren.',
  'Den Teig auf dem Blech verstreichen und 20–25 Minuten goldgelb backen. Ganz auskühlen lassen.',
  'Die Mandarinen gut abtropfen lassen und auf dem Boden verteilen. Die Sahne mit Sahnesteif und 3 Pck. Vanillezucker steif schlagen, den Schmand glatt rühren und die Sahne unterheben.',
  'Die Creme über den Mandarinen verstreichen, mit Zimt und Zucker bestreuen und mindestens 2 Stunden kalt stellen.'],
 'Fantakuchen: mit Mandarinen oder mit Pfirsichen?','#fantakuchen #blechkuchen #schmandkuchen #backen #omasrezepte',
 'Six square pieces of homemade German Fanta sheet cake (Fantakuchen) on a vintage white rectangular serving platter: a golden yellow sponge base, a layer of orange mandarin segments and a thick white sour cream layer on top dusted with brown cinnamon sugar, one piece lying on a small vintage plate in front clearly showing from the side the yellow sponge, the mandarin segments and the thick white cream, a cake fork beside the plate, no bottle, no can, no drinking glass, no orange slices, no candles.')

# =============================== OMAS KOCHTOPF (Di 29.12.) ===============================
P('OK',0,0,'OKMitternachtssuppe','Omas Mitternachtssuppe','Mitternachtssuppe',['Wärmt um Mitternacht!','Ein Topf für alle!','Am Vortag gekocht!'],
 ['500 g Hackfleisch','2 Zwiebeln','2 rote Paprika','1 Dose Mais','1 Dose Kidneybohnen','1 gr. Dose Tomaten','750 ml Brühe','3 EL Tomatenmark'],
 ['2 EL Öl, 2 Knoblauchzehen, 2 TL Paprikapulver','Salz, Pfeffer, 1 Prise Zucker, nach Geschmack etwas Chili'],
 '8 Portionen','ca. 45 Minuten',
 'Omas Mitternachtssuppe: kräftig, tomatig und schön sämig, mit Hackfleisch, Paprika, Mais und Bohnen. Sie wird am Vortag gekocht, zieht über Nacht durch und steht an Silvester nach dem Feuerwerk heiß auf dem Tisch. Dazu gab es bei uns immer frisches Baguette.',
 ['Zwiebeln und Knoblauch fein würfeln, die Paprika in kleine Würfel schneiden. Das Öl in einem großen Topf erhitzen und das Hackfleisch darin krümelig anbraten.',
  'Zwiebeln, Knoblauch und Paprika dazugeben und 5 Minuten mitbraten. Tomatenmark und Paprikapulver einrühren und kurz anrösten.',
  'Mit den Tomaten und der Brühe ablöschen, aufkochen und zugedeckt 20 Minuten leise köcheln lassen.',
  'Mais und Kidneybohnen abtropfen lassen, dazugeben und weitere 10 Minuten köcheln. Mit Salz, Pfeffer, Zucker und Chili kräftig abschmecken.'],
 'Mitternachtssuppe: Was gibt es bei euch an Silvester nach dem Feuerwerk?','#mitternachtssuppe #silvester #partysuppe #eintopf #omasrezepte',
 'A large vintage white enamel pot with a thin blue rim filled with hearty red German midnight soup (Mitternachtssuppe): a thick tomato broth with browned minced meat, red bell pepper cubes, yellow corn kernels and dark red kidney beans, a ladle resting in the pot, in front a vintage soup bowl filled with the same soup with a spoon beside it, a few slices of baguette on a small wooden board, no sour cream, no cheese, no candles, no sparklers, no champagne.')

# =============================== HEISSLUFTHELD (Di 29.12.) ===============================
H(0,0,'HHBerliner','Berliner aus dem Airfryer','Der Silvester-Klassiker:',['FLUFFIGE','BERLINER'],
 [Z('500 g','Mehl','mehl'),Z('1 Würfel','Frische Hefe','frische_hefe'),Z('200 ml','Milch','milch'),Z('60 g','Zucker','zucker'),Z('60 g','Butter','butter'),Z('2 Stück','Eier','eier'),Z('200 g','Marmelade','erdbeer_fruchtaufstrich'),Z('2 EL','Puderzucker','puderzucker')],
 ['1 Prise Salz, 1 Pck. Vanillezucker','30 g flüssige Butter zum Bestreichen'],
 '10 Stück','ca. 30 Minuten + Gehzeit',
 'Berliner aus dem Airfryer: weicher Hefeteig, mit Butter bestrichen und im Korb goldbraun gebacken, danach mit Marmelade gefüllt und dick mit Puderzucker bestäubt. Kein Topf mit heißem Fett, kein Fettgeruch in der Wohnung, und zu Silvester kommen sie noch warm auf den Tisch.',
 ['Die Milch lauwarm erwärmen und die Hefe mit 1 TL Zucker darin auflösen. Mehl, restlichen Zucker, Vanillezucker, Salz, weiche Butter und Eier dazugeben und 8 Minuten zu einem glatten Teig kneten. Zugedeckt 1 Stunde an einem warmen Ort gehen lassen.',
  'Den Teig in 10 Stücke teilen, zu glatten Kugeln formen und auf kleine Stücke Backpapier setzen. Zugedeckt weitere 30 Minuten gehen lassen.',
  'Den Airfryer auf 170 °C vorheizen. Die Kugeln mit flüssiger Butter bestreichen und mit dem Backpapier in den Korb setzen (in zwei bis drei Durchgängen). 8–10 Minuten backen, nach 5 Minuten wenden und das Papier entfernen.',
  'Die Marmelade glatt rühren, in einen Spritzbeutel mit langer Tülle füllen und seitlich in die noch warmen Berliner spritzen. Dick mit Puderzucker bestäuben.'],
 'Berliner, Krapfen oder Pfannkuchen: Wie heißen sie bei euch?','#berliner #silvester #airfryer #heißluftfritteuse',
 'A wooden board on the right with a pile of golden brown round jam doughnuts (German Berliner) thickly dusted with white powdered sugar, one of them broken open in front showing fluffy yellow yeast dough and bright red jam, two more plain golden doughnuts sitting in the air fryer basket behind, no sprinkles, no chocolate glaze, no icing, no candles, no sparklers, no champagne.')
for _r in R:
    if _r['stil']=='board': _r['zeile2']='ganz ohne Fritteuse'   # auf dem Bild statt der Zeit (lange Zeiten nicht hervorheben), im Kommentar steht sie weiter

ZT={'KHKaesefuesse':['250 g Mehl','200 g kalte Butter','200 g geriebener Emmentaler','1 Eigelb','2 EL Milch','1 TL Paprikapulver edelsüß','½ TL Salz','Kümmel, Sesam oder Mohn zum Bestreuen'],
    'KHFantakuchen':['4 Eier','250 g Zucker','125 ml Öl','150 ml Fanta (Orangenlimonade)','300 g Mehl','2 Dosen Mandarinen (je 175 g Abtropfgewicht)','600 g Schmand','400 ml Sahne'],
    'OKMitternachtssuppe':['500 g gemischtes Hackfleisch','2 Zwiebeln','2 rote Paprika','1 Dose Mais (285 g)','1 Dose Kidneybohnen (400 g)','1 große Dose stückige Tomaten (800 g)','750 ml Fleischbrühe','3 EL Tomatenmark']}
ZTV={'HHBerliner':['500 g Mehl','1 Würfel frische Hefe (42 g)','200 ml Milch','60 g Zucker','60 g weiche Butter','2 Eier','200 g Marmelade (Erdbeere oder Himbeere)','2 EL Puderzucker','1 Prise Salz, 1 Pck. Vanillezucker','30 g flüssige Butter zum Bestreichen']}
for _r in R:
    if _r['key'] in ZTV: _r['ztv']=ZTV[_r['key']]      # Zutatenliste im Kommentar (auf dem Bild stehen die Kachel-Namen)
for _r in R:
    if _r['key'] in ZT: assert len(ZT[_r['key']])==len(_r['zl']); _r['zt']=ZT[_r['key']]
