# -*- coding: utf-8 -*-
# N30 – Nischenseiten Sa 26.12.2026 (2. Weihnachtsfeiertag). Kuchenherz 2 Bilder (12:00, 20:00), Heißluftheld und Omas Kochtopf je 1 Bild um 12:00. Kein Kuchenherz-Reel (Pause seit 24.12.).
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos über Higgsfield (gpt_image_2_6), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N29 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-26']
SEITEN={'KH':dict(name='Kuchenherz',blog='7766090',tag='#kuchenherz'),'HH':dict(name='Heißluftheld',blog='7766068',tag='#heißluftheld'),'OK':dict(name='Omas Kochtopf',blog='7766077',tag='#omaskochtopf')}
ST=(" Homemade, on a rustic dark brown wooden table with a beige linen cloth with a thin red stripe and a few fir branches, cozy German Christmas kitchen mood, warm soft natural light, shallow depth of field, "
    "professional food photography, realistic, appetizing, already served, no hands, no people, no text, no labels, no logos. The food sits completely in the lower half of the image with its whole top visible, seen from a slightly elevated angle; "
    "the upper half of the image is only a softly blurred warm brown kitchen background.")
AF=(" The basket is the square pull-out drawer basket of a modern matte black air fryer: the drawer has been pulled out and stands on the table on the right, and the plain unbranded black air fryer itself with its round control dial stands directly behind it on the right and is clearly recognizable; "
    "the air fryer has no logo, no brand name and no lettering at all. All food and the air fryer are placed in the right three quarters of the image, the left quarter of the table is completely empty. Homemade, on a light wooden table, behind it a plain warm beige wall with soft golden bokeh fairy lights out of focus, "
    "cozy warm Christmas mood, natural soft warm light, shallow depth of field, professional food photography, realistic, appetizing, no hands, no people, no text, no logos, no candles, the upper third of the image is plain warm beige background with a few bokeh lights.")
R=[]
def P(seite,tag,slot,key,name,ptitel,herz,zl,ex,aus,zeit,intro,schritte,frage,tags,prompt=''):
    R.append(dict(seite=seite,tag=tag,slot=slot,key=key,name=name,ptitel=ptitel,herz=herz,zl=zl,ex=ex,aus=aus,zeit=zeit,intro=intro,schritte=schritte,frage=frage,tags=tags,prompt=prompt+ST,stil='zettel'))
def H(tag,slot,key,name,hook,titel,zutaten,ex,aus,zeit,intro,schritte,frage,tags,prompt=''):
    R.append(dict(seite='HH',tag=tag,slot=slot,key=key,name=name,hook=hook,titel=titel,zutaten=zutaten,ex=ex,aus=aus,zeit=zeit,intro=intro,schritte=schritte,frage=frage,tags=tags,prompt=prompt+AF,stil='board'))

# =============================== KUCHENHERZ (Sa 26.12.) ===============================
P('KH',0,0,'KHButtercreme','Omas Buttercremetorte mit Kirschkonfitüre','Buttercremetorte',['Mit echter Butter!','Vanille und Kirsche!','Zu jedem Fest!'],
 ['6 Eier','200 g Zucker','150 g Mehl','250 g Butter','500 ml Milch','1 Pck. Vanillepudding','4 EL Kirschkonfitüre','Schokostreusel'],
 ['50 g Speisestärke, 2 TL Backpulver','1 Pck. Vanillezucker, 1 Prise Salz'],
 '1 Springform (26 cm), 12 Stücke','ca. 1 ½ Stunden + Kühlzeit',
 'Omas Buttercremetorte: drei lockere Biskuitböden, dazwischen Kirschkonfitüre und echte Buttercreme mit Vanillepudding, außen herum Schokostreusel. Sie stand bei jedem Geburtstag und an jedem Feiertag auf dem Tisch, und um das Stück mit der größten Rosette wurde immer ein bisschen gestritten.',
 ['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und den Boden einer Springform (26 cm) mit Backpapier auslegen. Eier, 150 g Zucker, Vanillezucker und Salz 8 Minuten hell und schaumig schlagen. Mehl, Speisestärke und Backpulver darübersieben und vorsichtig unterheben. 30 Minuten backen, auskühlen lassen und zweimal waagerecht durchschneiden.',
  'Das Puddingpulver mit 50 g Zucker und 50 ml Milch glatt rühren. Die restliche Milch aufkochen, das Pulver einrühren und 1 Minute köcheln lassen. Frischhaltefolie direkt auf den Pudding legen, damit keine Haut entsteht, und auf Zimmertemperatur abkühlen lassen.',
  'Die weiche Butter 5 Minuten weiß und schaumig schlagen und den Pudding löffelweise unterrühren. Butter und Pudding müssen gleich warm sein, sonst gerinnt die Creme.',
  'Den unteren Boden mit Kirschkonfitüre und etwas Creme bestreichen, den zweiten Boden auflegen, wieder mit Creme bestreichen und den dritten Boden aufsetzen. Rundherum mit Creme einstreichen, den Rand mit Schokostreuseln verzieren und 12 Rosetten aufspritzen. 2 Stunden kalt stellen.'],
 'Buttercremetorte: Vanille, Schokolade oder Mokka?','#buttercremetorte #torte #kaffeetafel #backen #omasrezepte',
 'A whole round German buttercream torte (Buttercremetorte) about 9 cm tall on a vintage cake plate: pale yellow vanilla buttercream spread smoothly all around, the lower half of the side covered with dark chocolate sprinkles, twelve piped buttercream rosettes along the top edge, one slice cut out and lying on a vintage plate in front clearly showing from the side three light yellow sponge layers with pale yellow buttercream and a thin dark red cherry jam line, no writing, no cherries on top, no candles.')
P('KH',0,1,'KHEierlikoertorte','Omas Eierlikörtorte mit Nussboden','Eierlikörtorte',['Mit saftigem Nussboden!','Eierlikör bis zum Rand!','Für die Großen!'],
 ['5 Eier','150 g Zucker','200 g Haselnüsse','100 g Zartbitterschoko','600 ml Sahne','200 ml Eierlikör','3 Pck. Sahnesteif','1 TL Backpulver'],
 ['1 Pck. Vanillezucker, 1 Prise Salz'],
 '1 Springform (26 cm), 12 Stücke','ca. 1 Stunde + Kühlzeit',
 'Omas Eierlikörtorte mit Nussboden: unten ein saftiger Boden aus Haselnüssen und Schokolade ganz ohne Mehl, darauf eine dicke Schicht Sahne und obendrauf ein goldgelber Spiegel aus Eierlikör. Die gab es bei uns zwischen Weihnachten und Silvester, wenn die Nachbarn zum Kaffee kamen.',
 ['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und den Boden einer Springform (26 cm) mit Backpapier auslegen. Die Eier trennen. Eigelb mit 120 g Zucker hell und schaumig rühren. Gemahlene Haselnüsse, geraspelte Schokolade und Backpulver mischen und unterrühren.',
  'Das Eiweiß mit dem Salz steif schlagen und vorsichtig unterheben. In die Form füllen, 35 Minuten backen und vollständig auskühlen lassen.',
  'Die Sahne mit 30 g Zucker, Vanillezucker und Sahnesteif steif schlagen. Zwei Drittel auf dem Boden glatt streichen. Den Rest in einen Spritzbeutel füllen und rundherum einen Rand aus Rosetten aufspritzen.',
  'Den Eierlikör vorsichtig in die Mitte gießen und bis zum Rand laufen lassen. 1 Stunde kalt stellen. Die Torte enthält Alkohol und ist nur für Erwachsene.'],
 'Eierlikörtorte: ein Stück oder lieber zwei?','#eierlikörtorte #eierlikör #torte #silvester #omasrezepte',
 'A whole round German egg liqueur torte (Eierlikoertorte) on a vintage cake plate: a dark brown hazelnut chocolate cake base, a thick layer of white whipped cream, a ring of piped white cream rosettes around the top edge and a smooth shiny bright yellow egg liqueur mirror filling the whole middle, one slice cut out and lying on a vintage plate in front clearly showing the dark nut base, the thick white cream and the yellow liqueur running slightly down the side, no writing, no candles, no bottles, no glasses.')

# =============================== OMAS KOCHTOPF (Sa 26.12.) ===============================
P('OK',0,0,'OKZwiebelrostbraten','Omas Zwiebelrostbraten mit Spätzle','Zwiebelrostbraten',['Knusprige Zwiebeln!','Mit dunkler Soße!','Für die Feiertage!'],
 ['4 Scheiben Rumpsteak','5 Zwiebeln','400 ml Rinderbrühe','100 ml Rotwein','2 EL Mehl','2 EL Butterschmalz','500 g Spätzle','1 EL Senf'],
 ['1 TL Paprikapulver','Salz, Pfeffer, etwas Petersilie'],
 '4 Portionen','ca. 45 Minuten',
 'Omas Zwiebelrostbraten mit Spätzle: zartes Rindfleisch, eine dunkle Zwiebelsoße und obendrauf ein Berg knuspriger Röstzwiebeln. Den gab es bei uns am zweiten Feiertag, wenn alle noch einmal am großen Tisch zusammenkamen.',
 ['Die Zwiebeln schälen und in feine Ringe schneiden. Die Hälfte mit 1 EL Mehl und dem Paprikapulver mischen, in 1 EL Butterschmalz knusprig braten und auf Küchenpapier abtropfen lassen.',
  'Den Ofen auf 80 °C vorheizen. Den Fettrand der Rumpsteaks einschneiden, das Fleisch trocken tupfen und im restlichen heißen Butterschmalz von jeder Seite 2–3 Minuten scharf anbraten. Mit Salz und Pfeffer würzen, dünn mit Senf bestreichen und im Ofen ruhen lassen.',
  'Die übrigen Zwiebeln im Bratensatz goldbraun schmoren, mit 1 EL Mehl bestäuben und mit dem Rotwein ablöschen. Die Brühe angießen, 10 Minuten einkochen lassen und mit Salz und Pfeffer abschmecken.',
  'Die Spätzle nach Packungsangabe zubereiten. Das Fleisch mit der Zwiebelsoße anrichten, die Röstzwiebeln darübergeben und mit Petersilie bestreuen.'],
 'Zum Zwiebelrostbraten: Spätzle, Bratkartoffeln oder Brot?','#zwiebelrostbraten #spätzle #sonntagsessen #weihnachtsessen #omasrezepte',
 'A vintage dinner plate with a thin floral rim with one thick juicy pan-fried beef rump steak covered with glossy dark brown onion gravy and a big heap of thin crispy golden brown fried onion rings on top, beside it a generous portion of golden yellow German spaetzle noodles, sprinkled with fresh green parsley, an old cast iron pan with onion gravy softly blurred behind it, no bread, no salad, no candles.')

# =============================== HEISSLUFTHELD (Sa 26.12.) ===============================
H(0,0,'HHRacletteKartoffeln','Raclette-Kartoffeln aus dem Airfryer','Silvester in kleiner Runde:',['RACLETTE-','KARTOFFELN'],
 [Z('1 kg','Kleine Kartoffeln','kartoffeln'),Z('200 g','Raclettekäse','kaesescheiben'),Z('100 g','Speckwürfel','speck'),Z('150 g','Gewürzgurken','gewuerzgurken'),Z('1 TL','Paprikapulver','paprikapulver'),Z('2 EL','Öl','oel'),Z('1 Bund','Schnittlauch','schnittlauch')],['Salz, Pfeffer'],
 '3 bis 4 Portionen','ca. 30 Minuten',
 'Raclette-Kartoffeln aus dem Airfryer: Für eine kleine Runde holt niemand das große Raclette-Gerät aus dem Keller. Die Kartoffeln werden im Airfryer knusprig, dann kommen Speck und Raclettekäse darauf, bis alles zerläuft. Dazu Gewürzgurken, und der Silvesterabend ist gerettet.',
 ['Die Kartoffeln waschen, halbieren und mit Öl, Paprikapulver und Salz mischen.',
  'Den Airfryer auf 200 °C vorheizen. Die Kartoffeln in den Korb geben und 18 Minuten garen, nach der Hälfte schütteln.',
  'Die Speckwürfel darüberstreuen und 4 Minuten mitgaren. Den Käse in Stücken auf die Kartoffeln legen und 2–3 Minuten überbacken, bis er zerläuft.',
  'Mit Pfeffer, Gurkenscheiben und Schnittlauch bestreuen und sofort essen.'],
 'Raclette: im Pfännchen oder direkt auf die Kartoffel?','#raclette #silvester #airfryer #heißluftfritteuse',
 'A wooden board on the right with a heap of roasted small potato halves with golden brown crispy edges, covered with melted stretchy pale yellow raclette cheese with a few golden spots, small crispy bacon cubes, thin round green pickle slices and chopped chives on top, more cheesy potato halves sitting in the air fryer basket behind, no raclette grill, no bread.')
for _r in R:
    if _r['stil']=='board': _r['zeile2']='ohne Raclette-Gerät'   # auf dem Bild statt der Zeit (lange Zeiten nicht hervorheben), im Kommentar steht sie weiter

ZT={'KHButtercreme':['6 Eier','200 g Zucker','150 g Mehl','250 g Butter (weich)','500 ml Milch','1 Pck. Vanillepudding-Pulver','4 EL Kirschkonfitüre','Schokostreusel für den Rand'],
    'KHEierlikoertorte':['5 Eier','150 g Zucker','200 g gemahlene Haselnüsse','100 g Zartbitterschokolade','600 ml Sahne','200 ml Eierlikör','3 Pck. Sahnesteif','1 TL Backpulver'],
    'OKZwiebelrostbraten':['4 Scheiben Rumpsteak (à ca. 180 g)','5 Zwiebeln','400 ml Rinderbrühe','100 ml Rotwein (oder mehr Brühe)','2 EL Mehl','2 EL Butterschmalz','500 g Spätzle (Kühlregal)','1 EL Senf']}
for _r in R:
    if _r['key'] in ZT: assert len(ZT[_r['key']])==len(_r['zl']); _r['zt']=ZT[_r['key']]
