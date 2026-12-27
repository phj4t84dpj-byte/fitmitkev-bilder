# -*- coding: utf-8 -*-
# N36 – Nischenseiten Sa 2.1. und So 3.1.2027. Kuchenherz je 2 Bilder (12:00, 20:00), Heißluftheld und Omas Kochtopf je 1 Bild um 12:00. Kein Kuchenherz-Reel (Pause seit 24.12.).
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos mit GPT Image (Higgsfield, tools/higgsfield/hole_bilder.py), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N35 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2027-01-02','2027-01-03']
SEITEN={'KH':dict(name='Kuchenherz',blog='7766090',tag='#kuchenherz'),'HH':dict(name='Heißluftheld',blog='7766068',tag='#heißluftheld'),'OK':dict(name='Omas Kochtopf',blog='7766077',tag='#omaskochtopf')}
# Bildaufträge: nur beschreiben, was zu sehen ist (nie „no …“)
ST=(" The photo is taken from about one and a half meters away at eye level above the table: the platter and the food fill only the lower half of the picture, the complete upper half of the picture shows nothing but a softly blurred dark brown kitchen wall. "
    "Rustic dark brown wooden table, a folded beige linen cloth with a thin red stripe, cozy German country kitchen, warm soft natural window light, shallow depth of field, professional food photography, realistic, appetizing, homemade look.")
AF1=" next to an air fryer on a light wooden kitchen table in front of a plain warm beige wall. A compact matte black air fryer with a completely smooth plain black front and two plain round silver knobs stands at the right edge of the picture, its square drawer basket is pulled out and "
AF2=(" The left third of the picture shows only the empty light wooden table and the plain warm beige wall. The upper third of the picture shows only the plain warm beige wall. "
     "Soft natural daylight, shallow depth of field, professional food photography, realistic, appetizing, homemade look.")
R=[]
def P(seite,tag,slot,key,name,ptitel,herz,zl,zt,ex,aus,zeit,intro,schritte,frage,tags,prompt=''):
    assert len(zl)==len(zt)<=8,key
    R.append(dict(seite=seite,tag=tag,slot=slot,key=key,name=name,ptitel=ptitel,herz=herz,zl=zl,zt=zt,ex=ex,aus=aus,zeit=zeit,intro=intro,schritte=schritte,frage=frage,tags=tags,prompt=prompt+ST,stil='zettel'))
def H(tag,slot,key,name,hook,titel,zutaten,ex,aus,zeit,intro,schritte,frage,tags,prompt='',ztv=None,zeile2='ganz ohne Fritteuse'):
    R.append(dict(seite='HH',tag=tag,slot=slot,key=key,name=name,hook=hook,titel=titel,zutaten=zutaten,ex=ex,aus=aus,zeit=zeit,intro=intro,schritte=schritte,frage=frage,tags=tags,prompt=prompt,stil='board',ztv=ztv,zeile2=zeile2))

# =============================== KUCHENHERZ (Sa 2.1.) ===============================
P('KH',0,0,'KHVersunkenerApfel','Omas versunkener Apfelkuchen','Versunkener Apfelkuchen',['Herrlich saftig!','In 20 Minuten im Ofen!','Mit ganzen Apfelhälften!'],
 ['5 Äpfel','200 g Mehl','125 g Butter','125 g Zucker','3 Eier','2 TL Backpulver','4 EL Milch','2 EL Puderzucker'],
 ['5 kleine säuerliche Äpfel','200 g Mehl','125 g weiche Butter','125 g Zucker','3 Eier','2 TL Backpulver','4 EL Milch','2 EL Puderzucker'],
 ['1 Pck. Vanillezucker, 1 Prise Salz','Saft von ½ Zitrone'],'12 Stücke, 1 Kuchen (26 cm)','ca. 20 Minuten + 45 Minuten Backzeit',
 'Omas versunkener Apfelkuchen: lockerer Rührteig, in dem die Apfelhälften beim Backen langsam versinken. Er braucht kein Kneten und keine Ruhezeit. Oma hat ihn gemacht, wenn sich der Besuch erst am Mittag angekündigt hat.',
 ['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Springform (26 cm) einfetten. Die Äpfel schälen, halbieren und entkernen. Die runde Seite mehrmals längs einschneiden und mit Zitronensaft beträufeln.',
  'Butter, Zucker, Vanillezucker und Salz cremig rühren. Die Eier einzeln unterrühren.',
  'Mehl und Backpulver mischen und abwechselnd mit der Milch unterrühren. Den Teig in die Form streichen.',
  'Die Apfelhälften mit der runden Seite nach oben auf den Teig setzen und leicht andrücken. 45 Minuten goldbraun backen.',
  'Abkühlen lassen und mit Puderzucker bestäuben.'],
 'Apfelkuchen: lieber mit Sahne oder einfach so?','#apfelkuchen #versunkenerapfelkuchen #rührkuchen #backen #omasrezepte',
 'A homemade round German sunken apple cake (versunkener Apfelkuchen) on a low vintage white cake stand with a thin blue rim: a golden brown sponge cake with whole apple halves sunk into the top, each apple half scored with fine parallel cuts and lightly browned, dusted with powdered sugar. One wedge-shaped slice stands on a small vintage plate in front and shows the soft pale yellow crumb with a thick piece of baked apple, a cake fork lies on the plate.')
P('KH',0,1,'KHRosinenschnecken','Omas Rosinenschnecken','Rosinenschnecken',['Ganz weicher Hefeteig!','Mit dickem Zuckerguss!','Am besten noch lauwarm!'],
 ['500 g Mehl','250 ml Milch','80 g Zucker','130 g Butter','1 Ei','1 Würfel Hefe','150 g Rosinen','150 g Puderzucker'],
 ['500 g Mehl','250 ml lauwarme Milch','80 g Zucker','130 g weiche Butter','1 Ei','1 Würfel frische Hefe','150 g Rosinen','150 g Puderzucker'],
 ['1 TL Zimt, 1 Prise Salz','2–3 EL Zitronensaft'],'14 Stück','ca. 40 Minuten + 75 Minuten Gehzeit',
 'Omas Rosinenschnecken: weicher Hefeteig, viele Rosinen, ein Hauch Zimt und oben eine dicke Schicht Zuckerguss. Beim Bäcker lagen sie immer ganz vorn in der Auslage. Zu Hause durfte man sie von außen nach innen abrollen, und das Beste kam zum Schluss.',
 ['Die Hefe mit 1 TL Zucker in der lauwarmen Milch auflösen. Mit Mehl, 60 g Zucker, 80 g Butter, Ei und Salz 8 Minuten zu einem weichen Teig kneten. Zugedeckt 1 Stunde gehen lassen.',
  'Den Teig zu einem Rechteck (40 × 50 cm) ausrollen und mit der restlichen Butter bestreichen. Den übrigen Zucker mit dem Zimt mischen und mit den Rosinen darauf verteilen.',
  'Von der langen Seite aufrollen, in 14 Scheiben schneiden und mit Abstand auf zwei Bleche legen. Noch einmal 15 Minuten gehen lassen.',
  'Bei 180 °C Ober-/Unterhitze 16–18 Minuten goldbraun backen.',
  'Puderzucker und Zitronensaft zu einem dicken Guss rühren und die lauwarmen Schnecken damit bestreichen.'],
 'Rosinen: ja bitte oder lieber weglassen?','#rosinenschnecken #hefeteig #bäckerei #backen #omasrezepte',
 'Eight homemade German Rosinenschnecken (round flat spiral yeast pastries with raisins) lying close together on a vintage white ceramic platter with a thin blue rim: every pastry is a golden brown spiral with dark raisins between the layers, the top is covered with a shiny white sugar icing. In front of the platter one pastry is torn in half and shows its soft fluffy inside with raisins.')

# =============================== OMAS KOCHTOPF (Sa 2.1.) ===============================
P('OK',0,0,'OKSchnitzelBratkartoffeln','Omas Schnitzel mit Bratkartoffeln','Schnitzel mit Bratkartoffeln',['Goldbraun und knusprig!','Mit Speck und Zwiebeln!','Das Lieblingsessen am Samstag!'],
 ['4 Schweineschnitzel','800 g Kartoffeln','150 g Paniermehl','100 g Mehl','2 Eier','100 g Speckwürfel','2 Zwiebeln','1 Zitrone'],
 ['4 Schweineschnitzel (je ca. 150 g)','800 g festkochende Kartoffeln','150 g Paniermehl','100 g Mehl','2 Eier','100 g Speckwürfel','2 Zwiebeln','1 Zitrone'],
 ['ca. 150 g Butterschmalz','Salz, Pfeffer, etwas Petersilie'],'4 Portionen','ca. 60 Minuten',
 'Omas Schnitzel mit Bratkartoffeln: dünn geklopft, goldbraun gebraten und so groß, dass es fast über den Tellerrand hängt. Daneben knusprige Bratkartoffeln mit Speck und Zwiebeln. Wenn es samstags nach Butterschmalz gerochen hat, saßen alle pünktlich am Tisch.',
 ['Die Kartoffeln mit Schale 20 Minuten kochen, pellen, auskühlen lassen und in Scheiben schneiden. Am besten schon am Vortag kochen.',
  'In einer großen Pfanne 2 EL Butterschmalz erhitzen und die Kartoffeln bei mittlerer Hitze 15 Minuten goldbraun braten. Nach 10 Minuten Speck und Zwiebelwürfel dazugeben, mit Salz und Pfeffer würzen.',
  'Die Schnitzel flach klopfen, salzen und pfeffern. Nacheinander in Mehl, verquirltem Ei und Paniermehl wenden. Die Panade nur leicht andrücken.',
  'Das restliche Butterschmalz in einer zweiten Pfanne erhitzen und die Schnitzel von jeder Seite 3–4 Minuten goldbraun braten. Auf Küchenpapier abtropfen lassen.',
  'Mit Zitrone, Petersilie und den Bratkartoffeln servieren.'],
 'Schnitzel: lieber mit Zitrone oder mit Soße?','#schnitzel #bratkartoffeln #hausmannskost #mittagessen #omasrezepte',
 'A large vintage white plate with a thin blue rim with one big thin golden brown breaded German pork schnitzel with a crispy wavy crust, a wedge of lemon and a small sprig of parsley lie on top. Beside it on the same plate a generous portion of crispy golden brown fried potato slices with small bacon cubes and browned onions.')

# =============================== HEISSLUFTHELD (Sa 2.1.) ===============================
H(0,0,'HHGefuelltePaprika','Gefüllte Paprika aus dem Airfryer','Mit Hack und Feta:',['GEFÜLLTE','PAPRIKA'],
 [Z('3 Stück','Rote Paprika','rote_paprika'),Z('300 g','Rinderhack','rinderhack'),Z('150 g','Reis (gekocht)','reis'),Z('100 g','Feta','feta_light'),Z('80 g','Käse (gerieben)','reibekaese'),Z('1 Stück','Zwiebel','zwiebel'),Z('2 EL','Tomatenmark','tomatenmark'),Z('1 TL','Paprikapulver','paprikapulver')],
 ['Salz, Pfeffer','1 EL Öl','etwas Petersilie'],
 '3 Portionen, 6 Hälften','ca. 35 Minuten',
 'Gefüllte Paprika aus dem Airfryer: würziges Hackfleisch mit Reis und Feta, oben goldbraun überbackener Käse. Die Paprika wird weich, behält aber noch etwas Biss. Und du brauchst dafür keinen großen Topf und keinen vorgeheizten Backofen.',
 ['Die Paprika längs halbieren, entkernen und innen leicht salzen. Die Zwiebel fein würfeln.',
  'Das Öl in einer Pfanne erhitzen, Hackfleisch und Zwiebel darin krümelig braten. Tomatenmark und Paprikapulver kurz mitrösten.',
  'Vom Herd nehmen, den gekochten Reis und den zerbröselten Feta unterheben und mit Salz und Pfeffer würzen. In die Paprikahälften füllen.',
  'Bei 180 °C 12 Minuten im Airfryer garen. Den geriebenen Käse darauf verteilen und weitere 4–5 Minuten goldbraun überbacken. Mit Petersilie bestreuen.'],
 'Gefüllte Paprika: rot, gelb oder grün?','#gefülltepaprika #hackfleisch #airfryer #heißluftfritteuse',
 'Stuffed red bell pepper halves'+AF1+'holds two red bell pepper halves filled with ground meat and rice and covered with melted golden brown cheese. In front of it, right of the center, stands a round white plate with three red bell pepper halves filled with ground meat, rice and small crumbles of white feta cheese, covered with melted golden brown bubbling cheese and sprinkled with chopped parsley.'+AF2,
 ztv=['3 große rote Paprika','300 g Rinderhackfleisch','150 g gekochter Reis','100 g Feta','80 g geriebener Käse','1 Zwiebel','2 EL Tomatenmark','1 TL Paprikapulver','1 EL Öl','Salz, Pfeffer, etwas Petersilie'],zeile2='ganz ohne Backofen')

# =============================== KUCHENHERZ (So 3.1.) ===============================
P('KH',1,0,'KHAmeisenkuchen','Omas Ameisenkuchen','Ameisenkuchen',['Mit einem Schuss Eierlikör!','Bleibt tagelang saftig!','Mit dicker Schokolade!'],
 ['300 g Mehl','250 g Butter','200 g Zucker','4 Eier','3 TL Backpulver','150 ml Eierlikör','150 g Schokostreusel','150 g Schokolade'],
 ['300 g Mehl','250 g weiche Butter','200 g Zucker','4 Eier','3 TL Backpulver','150 ml Eierlikör','150 g Zartbitter-Schokostreusel','150 g Zartbitterschokolade'],
 ['1 Pck. Vanillezucker, 1 Prise Salz'],'16 Scheiben, 1 Kastenkuchen (30 cm)','ca. 20 Minuten + 60 Minuten Backzeit',
 'Omas Ameisenkuchen: saftiger Rührkuchen mit einem ordentlichen Schuss Eierlikör und lauter kleinen Schokostreuseln, die in der Scheibe aussehen wie Ameisen. Als Kinder haben wir sie gezählt, bevor wir abgebissen haben. Und natürlich hat immer jemand geschummelt.',
 ['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und eine Kastenform (30 cm) einfetten und mit Mehl ausstäuben.',
  'Butter, Zucker, Vanillezucker und Salz 5 Minuten cremig rühren. Die Eier einzeln unterrühren.',
  'Mehl und Backpulver mischen und abwechselnd mit dem Eierlikör unterrühren. Die Schokostreusel nur kurz unterheben, dann färben sie den Teig nicht.',
  'In die Form füllen und 55–60 Minuten backen. Mit einem Holzstäbchen prüfen, ob der Kuchen durch ist, dann auskühlen lassen.',
  'Die Schokolade schmelzen und den Kuchen damit überziehen.'],
 'Ameisenkuchen: mit Eierlikör oder ohne?','#ameisenkuchen #eierlikör #rührkuchen #backen #omasrezepte',
 'A homemade German loaf cake (Ameisenkuchen) on a long vintage white ceramic platter with a thin blue rim: the cake is covered with a shiny dark chocolate glaze, its front end is cut open and shows a moist pale yellow crumb evenly speckled with many tiny short dark chocolate sprinkles. Two slices lie flat in front of the loaf on the platter.')
P('KH',1,1,'KHNusskranz','Omas Nusskranz','Nusskranz',['Dicke Nussfüllung!','Ganz ohne Hefe!','Für den Sonntagskaffee!'],
 ['300 g Mehl','250 g Haselnüsse','150 g Quark','175 g Zucker','2 Eier','6 EL Milch','6 EL Öl','100 g Puderzucker'],
 ['300 g Mehl','250 g gemahlene Haselnüsse','150 g Magerquark','175 g Zucker','2 Eier','6 EL Milch','6 EL neutrales Öl','100 g Puderzucker'],
 ['1 Pck. Backpulver, 1 Prise Salz','1 TL Zimt','4 EL Sahne','1–2 EL Zitronensaft'],'16 Stücke, 1 Kranz','ca. 30 Minuten + 40 Minuten Backzeit',
 'Omas Nusskranz: zarter Quark-Öl-Teig, der nicht gehen muss, und innen eine dicke Schicht Haselnüsse mit Zimt. Oma hat ihn oben eingeschnitten, damit man die Füllung schon von Weitem sieht. Am zweiten Tag schmeckt er fast noch besser, wenn dann noch etwas da ist.',
 ['Haselnüsse, 100 g Zucker, Zimt, 1 Ei und die Sahne zu einer streichfähigen Füllung verrühren.',
  'Quark, Milch, Öl, 75 g Zucker, Salz und das zweite Ei verrühren. Mehl und Backpulver mischen, dazugeben und zu einem glatten Teig kneten.',
  'Auf etwas Mehl zu einem Rechteck (35 × 45 cm) ausrollen, mit der Füllung bestreichen und von der langen Seite aufrollen.',
  'Die Rolle auf einem Blech mit Backpapier zum Kranz legen, die Enden gut zusammendrücken und die Oberseite rundherum einschneiden. Bei 180 °C Ober-/Unterhitze 35–40 Minuten backen.',
  'Puderzucker und Zitronensaft verrühren und den noch warmen Kranz damit bestreichen.'],
 'Nusskranz oder Nusszopf: Was gab es bei euch?','#nusskranz #haselnuss #quarkölteig #backen #omasrezepte',
 'A homemade German Nusskranz (ring-shaped hazelnut pastry wreath) on a round vintage white ceramic platter with a thin blue rim: a golden brown baked dough ring with diagonal cuts all around the top that show the dark brown hazelnut filling, brushed with a shiny white sugar icing. A piece is cut out of the ring at the front and one thick slice lies on a small vintage plate in front, showing a spiral of pale dough and dark brown hazelnut filling.')

# =============================== OMAS KOCHTOPF (So 3.1.) ===============================
P('OK',1,0,'OKBrathaehnchen','Omas Brathähnchen aus dem Ofen','Brathähnchen aus dem Ofen',['Knusprige Haut!','Alles aus einem Bräter!','Das Sonntagsessen!'],
 ['1 Brathähnchen','800 g Kartoffeln','500 g Möhren','2 Zwiebeln','50 g Butter','250 ml Brühe','1 EL Paprikapulver','1 Bund Petersilie'],
 ['1 Brathähnchen (ca. 1,4 kg)','800 g kleine Kartoffeln','500 g Möhren','2 Zwiebeln','50 g Butter','250 ml Hühnerbrühe','1 EL Paprikapulver edelsüß','1 Bund Petersilie'],
 ['Salz, Pfeffer','2 EL Öl'],'4 Portionen','ca. 20 Minuten + 75 Minuten Garzeit',
 'Omas Brathähnchen: knusprige Haut mit Paprika und Butter, darunter Kartoffeln und Möhren, die im Bratensaft weich werden. Am Sonntag stand es in der Mitte vom Tisch, und um die Keulen wurde jedes Mal verhandelt. Der Ofen macht dabei fast die ganze Arbeit.',
 ['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Kartoffeln halbieren, Möhren in dicke Stücke und Zwiebeln in Spalten schneiden. Mit Öl, Salz und Pfeffer in einen Bräter geben.',
  'Das Hähnchen innen und außen mit Küchenpapier trocken tupfen, innen salzen und mit der Hälfte der Petersilie füllen.',
  'Die Butter schmelzen, mit Paprikapulver, 1 TL Salz und Pfeffer verrühren und das Hähnchen damit rundherum bestreichen. Mit der Brust nach oben auf das Gemüse setzen und die Brühe an den Rand gießen.',
  '70–75 Minuten braten und dabei zweimal mit dem Bratensaft begießen. Das Hähnchen ist fertig, wenn an der dicksten Stelle der Keule klarer Saft austritt (Kerntemperatur ca. 80 °C).',
  '10 Minuten ruhen lassen, zerteilen und mit der restlichen Petersilie bestreuen.'],
 'Brathähnchen: Seid ihr Team Keule oder Team Brust?','#brathähnchen #sonntagsessen #ofengericht #hausmannskost #omasrezepte',
 'A whole roast chicken with crispy shiny golden brown skin in an oval vintage white enamel roasting dish with a thin blue rim, breast side up with the two drumsticks at the front, surrounded by golden roasted halved small potatoes, thick orange carrot pieces and browned onion wedges, sprinkled with chopped parsley.')

# =============================== HEISSLUFTHELD (So 3.1.) ===============================
H(1,0,'HHMarmorkuchen','Marmorkuchen aus dem Airfryer','Für den Sonntagskaffee:',['SAFTIGER','MARMORKUCHEN'],
 [Z('150 g','Mehl','mehl'),Z('100 g','Butter (weich)','butter'),Z('100 g','Zucker','zucker'),Z('2 Stück','Eier','eier'),Z('5 EL','Milch','milch'),Z('1 EL','Backkakao','backkakao'),Z('1 TL','Backpulver','backpulver'),Z('1 EL','Puderzucker','puderzucker')],
 ['1 Pck. Vanillezucker','1 Prise Salz'],
 '8 Stücke, 1 kleiner Kuchen (18 cm)','ca. 15 Minuten + 35 Minuten Backzeit',
 'Marmorkuchen aus dem Airfryer: außen goldbraun, innen saftig und mit einem schönen Schokowirbel. Die kleine Form reicht genau für den Sonntagskaffee zu viert. Der große Backofen bleibt aus, und das Vorheizen sparst du dir auch.',
 ['Butter, Zucker, Vanillezucker und Salz cremig rühren. Die Eier einzeln unterrühren.',
  'Mehl und Backpulver mischen und abwechselnd mit 4 EL Milch unterrühren.',
  'Zwei Drittel vom Teig in eine gefettete kleine Gugelhupfform (18 cm, vorher prüfen, ob sie in den Korb passt) füllen. Den Rest mit Kakao und 1 EL Milch verrühren, daraufgeben und mit einer Gabel spiralförmig durchziehen.',
  'Bei 160 °C 30–35 Minuten backen. Wird die Oberfläche zu dunkel, locker mit Backpapier abdecken, das am Rand gut festgesteckt ist. Mit einem Holzstäbchen prüfen, ob der Kuchen durch ist.',
  'Auskühlen lassen, stürzen und mit Puderzucker bestäuben.'],
 'Marmorkuchen: lieber mit Puderzucker oder mit Schokoguss?','#marmorkuchen #backen #airfryer #heißluftfritteuse',
 'A homemade small marble cake'+AF1+'holds a small dark fluted bundt cake pan. In front of it, right of the center, stands a round white plate with a small golden brown fluted bundt marble cake dusted with powdered sugar, a wedge is cut out of it and the cut side shows a clear swirl of pale yellow and dark brown chocolate crumb, one slice lies in front of the cake on the plate.'+AF2,
 ztv=['150 g Mehl','100 g weiche Butter','100 g Zucker','2 Eier','5 EL Milch','1 EL Backkakao','1 TL Backpulver','1 Pck. Vanillezucker','1 Prise Salz','1 EL Puderzucker'],zeile2='ganz ohne Backofen')

for _r in R:
    _w=_r['prompt'].lower(); assert 'glass' not in _w and ' no ' not in _w and 'without' not in _w,(_r['key'],'Prompt nur positiv beschreiben')
