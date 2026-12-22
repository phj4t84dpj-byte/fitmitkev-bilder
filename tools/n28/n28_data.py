# -*- coding: utf-8 -*-
# N28 – Nischenseiten Do 24.12.2026 (Heiligabend). Kuchenherz 2 Bilder (12:00, 20:00), Heißluftheld und Omas Kochtopf je 1 Bild um 12:00. Kein Kuchenherz-Reel (Pause ab 24.12.).
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos über Higgsfield (gpt_image_2_6), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N27 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-24']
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

# =============================== KUCHENHERZ (Do 24.12.) ===============================
P('KH',0,0,'KHSchwarzwaelder','Omas Schwarzwälder Kirschtorte','Schwarzwälder Kirsch',['Der Klassiker!','Mit ganz viel Sahne!','Für die Feiertage!'],
 ['6 Eier','220 g Zucker','120 g Mehl','50 g Backkakao','2 Gläser Kirschen','800 ml Sahne','6 EL Kirschwasser','100 g Schokoraspel'],
 ['40 g Speisestärke, 1 TL Backpulver','1 Pck. Vanillezucker, 1 Prise Salz','4 Pck. Sahnesteif'],
 '1 Springform (26 cm), 12 Stücke','ca. 1 ½ Stunden + Kühlzeit',
 'Omas Schwarzwälder Kirschtorte: drei lockere Schokoböden, saftige Sauerkirschen und ganz viel Sahne, rundherum mit Schokoraspeln. An den Feiertagen ist sie auf der Kaffeetafel meistens als Erstes weg, und am Vortag gemacht schmeckt sie noch besser.',
 ['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen, den Boden einer Springform (26 cm) mit Backpapier auslegen. Eier, 180 g Zucker, Vanillezucker und Salz 8 Minuten hell und schaumig schlagen. Mehl, Kakao und Backpulver darübersieben und vorsichtig unterheben. 30 Minuten backen, auskühlen lassen und zweimal waagerecht durchschneiden.',
  'Die Kirschen abtropfen lassen und 12 Stück für die Deko beiseitelegen. 400 ml Saft mit der Speisestärke verrühren, aufkochen, die Kirschen unterheben und abkühlen lassen.',
  'Die Sahne mit 40 g Zucker und Sahnesteif steif schlagen. Alle drei Böden mit je 2 EL Kirschwasser beträufeln. Wer keinen Alkohol möchte, nimmt Kirschsaft.',
  'Den ersten Boden mit den Kirschen belegen und dünn mit Sahne bestreichen, den zweiten daraufsetzen und mit Sahne bestreichen, den dritten auflegen. Rundherum mit Sahne einstreichen, mit Schokoraspeln bestreuen und mit 12 Sahnetupfen und den Kirschen verzieren. Mindestens 3 Stunden kalt stellen.'],
 'Schwarzwälder Kirschtorte: mit Kirschwasser oder lieber ohne?','#schwarzwälderkirschtorte #kirschtorte #torte #backen #omasrezepte',
 'A whole round Black Forest cherry torte (Schwarzwaelder Kirschtorte) about 9 cm tall on a vintage cake plate: covered with white whipped cream, dark chocolate shavings all over the sides and in the middle of the top, a ring of twelve whipped cream rosettes on top each with one dark red sour cherry, one slice cut out and lying on a vintage plate in front clearly showing from the side three layers of dark chocolate sponge with thick white cream and dark red cherries in between, no candles, no writing, no fresh cherries with stems.')
P('KH',0,1,'KHDonauwelle','Omas Donauwelle vom Blech','Donauwelle vom Blech',['Wie früher bei Oma!','Mit echter Buttercreme!','Reicht für alle!'],
 ['450 g Butter','300 g Zucker','5 Eier','375 g Mehl','20 g Backkakao','2 Gläser Kirschen','500 ml Milch','200 g Zartbitter'],
 ['1 Pck. Vanillepuddingpulver','5 EL Milch (für den Teig)','3 TL Backpulver, 1 Pck. Vanillezucker','1 EL Öl'],
 '1 Blech, 20 Stücke','ca. 1 ½ Stunden + Kühlzeit',
 'Omas Donauwelle vom Blech: heller und dunkler Rührteig, saftige Sauerkirschen, darauf Vanille-Buttercreme und eine Schokoladendecke mit Wellen. Ein Blech reicht für die ganze Familie, und am nächsten Tag ist sie genauso gut.',
 ['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein tiefes Blech mit Backpapier auslegen. 250 g weiche Butter, 250 g Zucker und Vanillezucker cremig rühren, die Eier einzeln unterrühren. Mehl, Backpulver und 3 EL Milch zugeben und kurz glatt rühren.',
  'Zwei Drittel des Teigs auf das Blech streichen. Unter den Rest Kakao und 2 EL Milch rühren und daraufstreichen. Die abgetropften Kirschen verteilen und leicht eindrücken. 30 Minuten backen und auskühlen lassen.',
  'Aus 500 ml Milch, Puddingpulver und 50 g Zucker einen Pudding kochen, direkt mit Folie abdecken und auf Zimmertemperatur abkühlen lassen. 200 g weiche Butter cremig schlagen, den Pudding löffelweise unterrühren, auf dem Kuchen verstreichen und 1 Stunde kalt stellen.',
  'Die Schokolade mit dem Öl schmelzen, kurz abkühlen lassen, auf der Creme verteilen und mit einer Gabel Wellen ziehen. Vor dem Schneiden fest werden lassen.'],
 'Donauwelle oder Bienenstich: Was kommt bei euch aufs Blech?','#donauwelle #blechkuchen #buttercreme #backen #omasrezepte',
 'A German Donauwelle sheet cake on a rustic wooden board: a rectangular cake with a smooth glossy dark chocolate glaze on top with a decorative wavy line pattern drawn with a fork, cut into squares, two squares lifted out and lying in front on a vintage plate clearly showing from the side the layers: marbled sponge with light vanilla cake and dark chocolate cake in waves, dark red sour cherries sunk into the sponge, a thick pale yellow vanilla buttercream layer and the thin dark chocolate glaze on top, no whipped cream, no fresh cherries, no candles.')

# =============================== OMAS KOCHTOPF (Do 24.12.) ===============================
P('OK',0,0,'OKKrustenbraten','Omas Krustenbraten mit Semmelknödeln','Krustenbraten',['Kruste wie im Gasthaus!','Mit Semmelknödeln!','Für die Feiertage!'],
 ['1,5 kg Schweinebraten','3 Zwiebeln','2 Karotten','500 ml Brühe','6 Brötchen (alt)','300 ml Milch','3 Eier','1 Bund Petersilie'],
 ['1 TL Kümmel, Salz, Pfeffer','1 EL Butter','1 EL Speisestärke'],
 '4 bis 6 Portionen','ca. 3 Stunden, die meiste Zeit im Ofen',
 'Omas Krustenbraten mit Semmelknödeln: außen eine Kruste, die beim Schneiden richtig kracht, innen zartes, saftiges Fleisch, dazu dunkle Soße und Knödel aus Brötchen vom Vortag. Mehr Feiertagsessen geht kaum.',
 ['Den Ofen auf 160 °C Ober-/Unterhitze vorheizen. Die Brühe erhitzen, zur Hälfte in einen Bräter gießen und den Braten mit der Schwarte nach unten 30 Minuten hineinlegen. So wird die Schwarte weich und lässt sich leicht rautenförmig einschneiden.',
  'Den Braten rundherum mit Salz, Pfeffer und Kümmel einreiben. 2 Zwiebeln und die Karotten grob würfeln, in den Bräter geben, den Braten mit der Schwarte nach oben daraufsetzen und 2 Stunden garen. Nach und nach die restliche Brühe angießen, die Schwarte dabei trocken lassen.',
  'Die Brötchen würfeln, mit der heißen Milch übergießen und 15 Minuten ziehen lassen. Eine Zwiebel fein würfeln, in der Butter glasig dünsten und mit Eiern, gehackter Petersilie, Salz und Pfeffer untermischen. 8 Knödel formen und 20 Minuten in leicht siedendem Salzwasser ziehen lassen.',
  'Zum Schluss den Ofen auf 230 °C Oberhitze stellen und die Schwarte 10–15 Minuten knusprig werden lassen, dabei daneben stehen bleiben. Den Bratensaft durch ein Sieb gießen, mit der Speisestärke binden und mit dem Braten und den Knödeln servieren.'],
 'Zum Braten: Semmelknödel oder lieber Kartoffelklöße?','#krustenbraten #semmelknödel #schweinebraten #weihnachtsessen #omasrezepte',
 'A vintage oval serving platter with a German roast pork with crackling (Krustenbraten): a large roast pork shoulder with a very crispy golden brown puffed crackling crust scored in a diamond pattern, four thick slices cut off lying in front showing juicy light meat with the crunchy crust on top, three round pale bread dumplings (Semmelknoedel) with visible bread pieces and green parsley specks, glossy dark brown gravy poured around the meat, a vintage gravy boat behind, no potatoes, no red cabbage, no salad, no beer, no candles.')

# =============================== HEISSLUFTHELD (Do 24.12.) ===============================
H(0,0,'HHBackcamembert','Backcamembert mit Preiselbeeren aus dem Airfryer','Außen knusprig:',['BACK-','CAMEMBERT'],
 [Z('4 Stück','Camembert (je 100 g)','camembert'),Z('2 Stück','Eier','eier'),Z('50 g','Mehl','mehl'),Z('100 g','Semmelbrösel','semmelbroesel'),Z('2 EL','Öl','oel'),Z('120 g','Preiselbeeren','preiselbeeren')],['Pfeffer'],
 '4 Portionen','ca. 20 Minuten + Kühlzeit',
 'Backcamembert mit Preiselbeeren aus dem Airfryer: außen eine goldene, knusprige Panade, innen läuft der Käse. Ohne Fettbad und ohne Spritzer auf dem Herd, dafür schnell auf dem Tisch, wenn an Heiligabend niemand lange in der Küche stehen möchte.',
 ['Den Camembert 20 Minuten ins Gefrierfach legen, dann läuft er beim Garen nicht so schnell aus. Die Semmelbrösel mit dem Öl mischen, so werden sie später gleichmäßig goldbraun.',
  'Drei tiefe Teller bereitstellen: Mehl, verquirlte Eier mit etwas Pfeffer und die Brösel. Den Käse zuerst in Mehl wenden, dann in Ei und Bröseln. Ei und Brösel noch einmal wiederholen und dabei den Rand gut andrücken.',
  'Den Airfryer auf 180 °C vorheizen. Den Camembert mit etwas Abstand in den Korb legen und 8–10 Minuten goldbraun backen.',
  'Sofort mit den Preiselbeeren servieren, dann ist der Käse innen noch schön flüssig. Dazu passen Toast oder ein grüner Salat.'],
 'Backcamembert: mit Preiselbeeren oder lieber mit Honig?','#backcamembert #heiligabend #airfryer #heißluftfritteuse',
 'Three round golden brown crispy breaded baked camembert cheeses on a wooden board, each about 8 cm wide, the front one cut open with creamy pale yellow melted cheese flowing out, a small white bowl of dark red lingonberry sauce with whole small berries beside them, one more golden breaded camembert sitting in the air fryer basket behind, no bread, no salad, no fries.')

ZT={'KHSchwarzwaelder':['6 Eier','220 g Zucker','120 g Mehl','50 g Backkakao','2 Gläser Sauerkirschen (je 350 g abgetropft)','800 ml Sahne','6 EL Kirschwasser (oder Kirschsaft)','100 g Zartbitter-Schokoraspel'],
    'KHDonauwelle':['450 g Butter (weich)','300 g Zucker','5 Eier','375 g Mehl','20 g Backkakao','2 Gläser Sauerkirschen (je 350 g abgetropft)','500 ml Milch','200 g Zartbitterschokolade'],
    'OKKrustenbraten':['1,5 kg Schweineschulter mit Schwarte','3 Zwiebeln','2 Karotten','500 ml Fleischbrühe (oder dunkles Bier)','6 Brötchen vom Vortag','300 ml heiße Milch','3 Eier','1 Bund Petersilie']}
for _r in R:
    if _r['key'] in ZT: assert len(ZT[_r['key']])==len(_r['zl']); _r['zt']=ZT[_r['key']]
