# -*- coding: utf-8 -*-
# N35 – Nischenseiten Do 31.12.2026 und Fr 1.1.2027. Kuchenherz je 2 Bilder (12:00, 20:00), Heißluftheld und Omas Kochtopf je 1 Bild um 12:00. Kein Kuchenherz-Reel (Pause seit 24.12.).
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos mit Z-Image (tools/hfbild/hf_bild.py), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N34 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-31','2027-01-01']
SEITEN={'KH':dict(name='Kuchenherz',blog='7766090',tag='#kuchenherz'),'HH':dict(name='Heißluftheld',blog='7766068',tag='#heißluftheld'),'OK':dict(name='Omas Kochtopf',blog='7766077',tag='#omaskochtopf')}
# Bildaufträge: nur beschreiben, was zu sehen ist (nie „no …“)
ST=(" The photo is taken from about one and a half meters away at eye level above the table: the platter and the food fill only the lower half of the picture, the complete upper half of the picture shows nothing but a softly blurred dark brown kitchen wall. "
    "Rustic dark brown wooden table, a folded beige linen cloth with a thin red stripe, cozy German country kitchen, warm soft natural window light, shallow depth of field, professional food photography, realistic, appetizing, homemade look.")
AF1=" next to an air fryer on a light wooden kitchen table in front of a plain warm beige wall. A compact matte black air fryer with a completely smooth plain black front and two plain round silver knobs stands at the right edge of the picture, its square drawer basket is pulled out and "
AF2=(" The left third of the picture shows only the empty light wooden table and the plain warm beige wall. The upper third of the picture shows only the plain warm beige wall with a few soft golden light spots. "
     "Warm natural evening light, shallow depth of field, professional food photography, realistic, appetizing, homemade look.")
R=[]
def P(seite,tag,slot,key,name,ptitel,herz,zl,zt,ex,aus,zeit,intro,schritte,frage,tags,prompt=''):
    assert len(zl)==len(zt)<=8,key
    R.append(dict(seite=seite,tag=tag,slot=slot,key=key,name=name,ptitel=ptitel,herz=herz,zl=zl,zt=zt,ex=ex,aus=aus,zeit=zeit,intro=intro,schritte=schritte,frage=frage,tags=tags,prompt=prompt+ST,stil='zettel'))
def H(tag,slot,key,name,hook,titel,zutaten,ex,aus,zeit,intro,schritte,frage,tags,prompt='',ztv=None,zeile2='ganz ohne Fritteuse'):
    R.append(dict(seite='HH',tag=tag,slot=slot,key=key,name=name,hook=hook,titel=titel,zutaten=zutaten,ex=ex,aus=aus,zeit=zeit,intro=intro,schritte=schritte,frage=frage,tags=tags,prompt=prompt,stil='board',ztv=ztv,zeile2=zeile2))

# =============================== KUCHENHERZ (Do 31.12.) ===============================
P('KH',0,0,'KHSpritzkuchen','Omas Spritzkuchen','Spritzkuchen',['Innen ganz luftig!','Mit Zuckerguss!','Für den Silvesterkaffee!'],
 ['250 ml Wasser','60 g Butter','150 g Mehl','4 Eier','1 Prise Salz','1 l Öl zum Backen','200 g Puderzucker','2 EL Zitronensaft'],
 ['250 ml Wasser','60 g Butter','150 g Mehl','4 Eier','1 Prise Salz','1 l Öl zum Ausbacken','200 g Puderzucker','2–3 EL Zitronensaft'],
 [],'12 Stück','ca. 45 Minuten',
 'Omas Spritzkuchen: luftige Kringel aus Brandteig, außen goldbraun, innen ganz zart und mit einer dicken Schicht Zuckerguss. Bei uns gab es sie immer zu Silvester. Oma hat sie am Nachmittag gebacken, und bis Mitternacht war kein einziger mehr übrig.',
 ['Wasser, Butter und Salz aufkochen. Das Mehl auf einmal dazugeben und mit einem Holzlöffel rühren, bis sich ein Kloß bildet und der Topfboden weiß wird. In eine Schüssel geben und 10 Minuten abkühlen lassen.',
  'Die Eier einzeln unterrühren, bis der Teig glänzt und schwer vom Löffel fällt. In einen Spritzbeutel mit großer Sterntülle füllen.',
  '12 Quadrate (10 cm) aus Backpapier schneiden, dünn mit Öl bepinseln und auf jedes einen Kringel spritzen. Das Öl in einem Topf auf 170 °C erhitzen.',
  'Die Kringel mit dem Papier nach oben ins heiße Öl geben und das Papier abziehen. Von jeder Seite 3–4 Minuten goldbraun backen und auf Küchenpapier abtropfen lassen.',
  'Puderzucker und Zitronensaft zu einem dicken Guss verrühren, die lauwarmen Spritzkuchen damit bestreichen und trocknen lassen.'],
 'Spritzkuchen: lieber mit Zuckerguss oder mit Puderzucker?','#spritzkuchen #silvester #brandteig #backen #omasrezepte',
 'Eight homemade German Spritzkuchen (ring-shaped fried choux pastry crullers) lying side by side on a vintage white ceramic platter with a thin blue rim: every ring is golden brown with deep twisted ridges from a star piping nozzle, and its top is covered with a shiny white sugar icing. In front of the platter one ring is broken in half and shows its airy pale yellow inside.')
P('KH',0,1,'KHNeujahrshoernchen','Omas Neujahrshörnchen','Neujahrshörnchen',['Knusprig gerollt!','Mit Sahne gefüllt!','Für den Neujahrskaffee!'],
 ['250 g Mehl','250 g Zucker','125 g Butter','2 Eier','400 ml Wasser','1 TL Zimt','1 Prise Salz','400 ml Sahne'],
 ['250 g Mehl','250 g Zucker','125 g Butter','2 Eier','400 ml Wasser','1 TL Zimt','1 Prise Salz','400 ml Sahne zum Füllen'],
 ['1 Pck. Vanillezucker','etwas Öl für das Eisen'],'ca. 40 Stück','ca. 90 Minuten + 1 Stunde Ruhezeit',
 'Omas Neujahrshörnchen: knusprige Waffeltüten mit einem Hauch Zimt. Sie werden im Eisen gebacken, noch heiß zur Tüte gerollt und erst kurz vor dem Essen mit Sahne gefüllt. Im Norden steht am Neujahrstag auf jedem Kaffeetisch eine große Dose davon.',
 ['Die Butter schmelzen. Wasser, Zucker, Vanillezucker und Salz erwärmen, bis sich der Zucker gelöst hat, dann abkühlen lassen.',
  'Eier, Mehl, Zimt und die flüssige Butter dazugeben und zu einem dünnen, glatten Teig rühren. 1 Stunde ruhen lassen.',
  'Ein Hörncheneisen (oder ein flaches Waffeleisen) heiß werden lassen und dünn einfetten. Je 1 EL Teig in die Mitte geben, schließen und in 1–2 Minuten goldbraun backen.',
  'Die Waffel sofort zur Tüte rollen, am besten um einen Holzkegel. Sie wird in Sekunden fest. Auskühlen lassen und in einer Blechdose aufbewahren.',
  'Kurz vor dem Servieren die Sahne steif schlagen und die Hörnchen damit füllen.'],
 'Neujahrshörnchen, Krüllkuchen oder Hippen: Wie heißen sie bei euch?','#neujahrshörnchen #neujahr #waffeln #norddeutschland #omasrezepte',
 'About ten homemade German Neujahrshoernchen lying on a vintage white ceramic platter with a thin blue rim: very thin crispy golden brown round waffles with a fine embossed lattice pattern, each one rolled into a pointed cone, half of them filled with a swirl of fluffy white whipped cream at the wide open end. A small vintage white cup of black coffee stands behind the platter.')

# =============================== OMAS KOCHTOPF (Do 31.12.) ===============================
P('OK',0,0,'OKRussischeEier','Omas Russische Eier','Russische Eier',['In 30 Minuten fertig!','Für die kalte Platte!','Immer als Erstes weg!'],
 ['8 Eier','3 EL Mayonnaise','2 EL Schmand','1 EL Senf','1 TL Essig','4 Gewürzgurken','1 Bund Schnittlauch','50 g Kaviar'],
 ['8 Eier','3 EL Mayonnaise','2 EL Schmand','1 EL mittelscharfer Senf','1 TL Essig','4 kleine Gewürzgurken','1 Bund Schnittlauch','50 g deutscher Kaviar (Seehasenrogen)'],
 ['Paprikapulver, Salz, Pfeffer','ein paar Salatblätter zum Anrichten'],'16 Hälften','ca. 30 Minuten',
 'Omas Russische Eier: halbierte Eier mit einer cremigen Füllung aus Eigelb, Senf und Mayonnaise, schön aufgespritzt wie früher auf jeder kalten Platte. An Silvester standen sie bei uns immer auf dem Tisch, und sie waren jedes Mal als Erstes weg.',
 ['Die Eier 10 Minuten hart kochen, kalt abschrecken, pellen und längs halbieren.',
  'Die Eigelbe vorsichtig herauslösen und durch ein Sieb streichen. Mit Mayonnaise, Schmand, Senf und Essig glatt rühren und mit Salz und Pfeffer kräftig abschmecken.',
  'Die Creme in einen Spritzbeutel mit Sterntülle füllen und in die Eihälften spritzen.',
  'Mit Gurkenscheiben, Kaviar, Schnittlauch und etwas Paprikapulver verzieren und auf Salatblättern anrichten. Bis zum Servieren kalt stellen.'],
 'Russische Eier: mit Kaviar oder ohne?','#russischeeier #gefüllteeier #silvester #kalteplatte #omasrezepte',
 'Ten halved hard-boiled eggs (German Russische Eier) arranged on green lettuce leaves on a vintage white ceramic platter with a thin blue rim: every white egg half is filled with a high swirl of creamy yellow egg yolk filling piped with a star nozzle, topped with a small spoon of black caviar and chopped green chives and lightly dusted with red paprika powder. A few round slices of pickled gherkin lie between the eggs.')

# =============================== HEISSLUFTHELD (Do 31.12.) ===============================
H(0,0,'HHKaesebaellchen','Käsebällchen aus dem Airfryer','Perfekt für heute Abend:',['KNUSPRIGE','KÄSEBÄLLCHEN'],
 [Z('250 g','Gouda (gerieben)','reibekaese'),Z('100 g','Frischkäse','frischkaese_light'),Z('100 g','Mehl','mehl'),Z('2 Stück','Eier','eier'),Z('100 g','Paniermehl','semmelbroesel'),Z('1 TL','Backpulver','backpulver'),Z('1 TL','Paprikapulver','paprikapulver'),Z('1 Bund','Schnittlauch','schnittlauch')],
 ['Salz, Pfeffer','etwas Öl zum Besprühen','200 g Kräuterquark zum Dippen'],
 '24 Stück','ca. 25 Minuten + 20 Minuten Kühlzeit',
 'Käsebällchen aus dem Airfryer: außen knusprig paniert, innen zerlaufener Gouda, der beim Auseinanderziehen lange Fäden zieht. Sie lassen sich am Nachmittag vorbereiten und sind in acht Minuten heiß auf dem Tisch. Genau richtig, wenn heute Abend alle in der Küche stehen.',
 ['Gouda, Frischkäse, Mehl, Backpulver, 1 Ei, die Hälfte vom Schnittlauch, Salz und Pfeffer zu einer festen Masse verkneten.',
  'Etwa 24 walnussgroße Kugeln formen. Das zweite Ei verquirlen, das Paniermehl mit dem Paprikapulver mischen. Die Kugeln erst im Ei, dann im Paniermehl wenden und die Panade gut andrücken, dann läuft der Käse nicht aus.',
  '20 Minuten in den Kühlschrank stellen. Den Airfryer auf 190 °C vorheizen.',
  'Die Bällchen mit etwas Abstand in den Korb legen (in zwei Durchgängen), mit Öl besprühen und 7–8 Minuten goldbraun backen. Heiß mit dem Kräuterquark und dem restlichen Schnittlauch servieren.'],
 'Welcher Dip gehört für euch dazu?','#käsebällchen #silvester #airfryer #heißluftfritteuse',
 'Homemade cheese balls'+AF1+'filled with round golden brown crispy breaded cheese balls. In front of it, right of the center, stands a round white plate with golden brown crispy breaded cheese balls, one ball in front is pulled apart into two halves with long strings of melted yellow cheese between them, and next to it a small white bowl with white herb quark dip topped with chopped chives.'+AF2,
 ztv=['250 g geriebener Gouda','100 g Frischkäse','100 g Mehl','2 Eier','100 g Paniermehl','1 TL Backpulver','1 TL Paprikapulver edelsüß','1 Bund Schnittlauch','Salz, Pfeffer','etwas Öl zum Besprühen','200 g Kräuterquark zum Dippen'])

# =============================== KUCHENHERZ (Fr 1.1.) ===============================
P('KH',1,0,'KHGoldtroepfchen','Omas Goldtröpfchentorte','Goldtröpfchentorte',['Mit goldenen Tropfen!','Dick und cremig!','Zartes Baiser oben!'],
 ['200 g Mehl','250 g Zucker','75 g Butter','4 Eier','500 g Quark','500 ml Milch','100 ml Öl','1 Pck. Vanillepudding'],
 ['200 g Mehl','250 g Zucker','75 g weiche Butter','4 Eier','500 g Magerquark','500 ml Milch','100 ml neutrales Öl','1 Pck. Vanillepudding-Pulver'],
 ['1 TL Backpulver, 1 Prise Salz','Saft von ½ Zitrone'],'12 Stücke, 1 Torte (26 cm)','ca. 30 Minuten + 75 Minuten Backzeit',
 'Omas Goldtröpfchentorte: knuspriger Mürbeteig, eine dicke cremige Quarkschicht und obendrauf zartes Baiser mit goldenen Tropfen. Die kommen von ganz allein, wenn der Kuchen langsam auskühlt. Oma nannte ihn Tränenkuchen, dabei hat bei uns nie jemand geweint, wenn er auf dem Tisch stand.',
 ['Mehl, Backpulver, 75 g Zucker, Butter und 1 Ei zu einem glatten Teig kneten. Eine gefettete Springform (26 cm) damit auslegen, dabei einen 4 cm hohen Rand formen, und 30 Minuten kalt stellen.',
  'Den Ofen auf 160 °C Ober-/Unterhitze vorheizen. Die restlichen 3 Eier trennen. Quark, Eigelbe, 125 g Zucker, Puddingpulver, Öl und Zitronensaft verrühren, dann nach und nach die Milch einrühren. Die Masse ist sehr flüssig, das gehört so.',
  'In die Form gießen und 60 Minuten backen.',
  'Die Eiweiße mit 1 Prise Salz steif schlagen und die restlichen 50 g Zucker einrieseln lassen. Das Baiser locker auf dem Kuchen verstreichen und weitere 12–15 Minuten hellbraun backen.',
  'Den Ofen ausschalten, die Tür einen Spalt öffnen und den Kuchen darin auskühlen lassen. Nach ein paar Stunden im Kühlschrank erscheinen die goldenen Tröpfchen.'],
 'Goldtröpfchentorte oder Tränenkuchen: Wie heißt er bei euch?','#goldtröpfchentorte #tränenkuchen #käsekuchen #backen #omasrezepte',
 'A homemade round German cheesecake with a baked meringue top (Traenenkuchen) on a low vintage white cake stand with a thin blue rim. The top is one flat soft light golden brown meringue layer, and its whole surface is densely covered with hundreds of tiny glistening amber-colored droplets like golden dew. Below it a very thick smooth pale yellow curd cheese layer and a golden shortcrust base and side. One wedge-shaped slice stands on a small vintage plate in front and shows the layers from the side: shortcrust, thick pale yellow curd cheese and light meringue with amber droplets on top, a cake fork lies on the plate.')
P('KH',1,1,'KHAmerikaner','Omas Amerikaner','Amerikaner',['Wie beim Bäcker!','Innen ganz weich!','Mit Zuckerguss oder Schoko!'],
 ['250 g Mehl','100 g Zucker','100 g Butter','2 Eier','100 ml Milch','1 Pck. Vanillepudding','200 g Puderzucker','100 g Schokolade'],
 ['250 g Mehl','100 g Zucker','100 g weiche Butter','2 Eier','100 ml Milch','1 Pck. Vanillepudding-Pulver','200 g Puderzucker','100 g Zartbitterschokolade'],
 ['3 TL Backpulver, 1 Prise Salz','3 EL Zitronensaft'],'12 Stück','ca. 40 Minuten',
 'Omas Amerikaner: weicher Rührteig, die flache Seite dick bestrichen, die einen mit Zuckerguss und die anderen mit Schokolade. Beim Bäcker haben wir als Kinder immer zuerst auf sie gezeigt. Selbst gebacken sind sie in einer guten halben Stunde fertig und noch viel weicher.',
 ['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und zwei Bleche mit Backpapier auslegen. Butter, Zucker und Salz cremig rühren, dann die Eier einzeln unterrühren.',
  'Mehl, Puddingpulver und Backpulver mischen und abwechselnd mit der Milch unterrühren. Der Teig soll schwer vom Löffel fallen.',
  'Mit zwei Löffeln 12 runde Häufchen mit viel Abstand auf die Bleche setzen und 15–18 Minuten hellgelb backen. Auskühlen lassen und umdrehen.',
  'Puderzucker und Zitronensaft zu einem dicken Guss rühren und die flache Seite von 6 Amerikanern damit bestreichen. Die Schokolade schmelzen und die anderen 6 damit überziehen. Fest werden lassen.'],
 'Amerikaner: lieber mit Zuckerguss oder mit Schokolade?','#amerikaner #bäckerei #backen #nostalgie #omasrezepte',
 'Eight homemade German Amerikaner pastries (soft round flat cake cookies about ten centimeters wide) lying close together on a vintage white ceramic platter with a thin blue rim: the flat round top of each one is iced exactly half with shiny white sugar icing and half with shiny dark chocolate icing, a straight line runs through the middle. In front of the platter one Amerikaner is broken in half and shows its soft pale yellow crumb.')

# =============================== OMAS KOCHTOPF (Fr 1.1.) ===============================
P('OK',1,0,'OKStrammerMax','Omas Strammer Max','Strammer Max',['In 15 Minuten fertig!','Macht richtig satt!','Das Neujahrsfrühstück!'],
 ['4 Scheiben Bauernbrot','200 g roher Schinken','8 Eier','40 g Butter','1 EL Senf','4 Gewürzgurken','2 Tomaten','1 Bund Schnittlauch'],
 ['4 Scheiben Bauernbrot','200 g roher Schinken in Scheiben','8 Eier','40 g Butter','1 EL mittelscharfer Senf','4 Gewürzgurken','2 Tomaten','1 Bund Schnittlauch'],
 ['Salz, Pfeffer'],'4 Portionen','ca. 15 Minuten',
 'Omas Strammer Max: geröstetes Bauernbrot, eine dicke Lage Schinken und obendrauf zwei Spiegeleier mit weichem Dotter. Am Neujahrsmorgen war das bei uns das beste Frühstück des Jahres. In einer Viertelstunde steht er auf dem Tisch, und danach sind alle wieder wach.',
 ['Die Hälfte der Butter in einer großen Pfanne schmelzen und die Brotscheiben darin von beiden Seiten goldbraun rösten. Herausnehmen und dünn mit Senf bestreichen.',
  'Den Schinken in der heißen Pfanne kurz von beiden Seiten anbraten und auf den Broten verteilen.',
  'Die restliche Butter in die Pfanne geben, die Eier hineinschlagen und 3–4 Minuten bei mittlerer Hitze braten, bis das Eiweiß fest und das Eigelb noch weich ist.',
  'Je zwei Spiegeleier auf jedes Brot setzen und mit wenig Salz, Pfeffer und Schnittlauch bestreuen. Mit Gewürzgurken und Tomaten servieren.'],
 'Strammer Max: mit rohem oder mit gekochtem Schinken?','#strammermax #neujahr #spiegelei #frühstück #omasrezepte',
 'A vintage white plate with a thin blue rim with one big German Strammer Max: a thick slice of evenly toasted golden light brown farmhouse bread covered with several folded slices of dark pink cured ham and two fried eggs side by side on top with shiny golden yolks and clean white edges, sprinkled with chopped green chives and black pepper. On the plate beside the bread lie two sliced pickled gherkins and two tomato wedges.')

# =============================== HEISSLUFTHELD (Fr 1.1.) ===============================
H(1,0,'HHPizzatoast','Pizza-Toast aus dem Airfryer','Für den Neujahrstag:',['KNUSPRIGER','PIZZA-TOAST'],
 [Z('8 Scheiben','Toastbrot','toastbrot'),Z('200 g','Passierte Tomaten','passierte_tomaten'),Z('100 g','Salami','salami'),Z('200 g','Käse (gerieben)','reibekaese'),Z('1 Stück','Rote Paprika','rote_paprika'),Z('1 EL','Olivenöl','olivenoel'),Z('1 TL','Oregano','oregano'),Z('1 Zehe','Knoblauch','knoblauch')],
 ['Salz, Pfeffer'],
 '8 Scheiben','ca. 20 Minuten',
 'Pizza-Toast aus dem Airfryer: unten knusprig, oben würzige Tomatensoße, Salami und jede Menge zerlaufener Käse. In sechs Minuten sind die ersten Scheiben fertig. Genau das Richtige für den ersten Tag im Jahr, wenn keiner lange in der Küche stehen möchte.',
 ['Die passierten Tomaten mit Olivenöl, Oregano und gepresstem Knoblauch verrühren und mit Salz und Pfeffer würzen. Die Paprika in feine Streifen schneiden.',
  'Den Airfryer auf 180 °C vorheizen und die Toastscheiben im Korb 2 Minuten vorrösten, dann weichen sie nicht durch.',
  'Mit der Soße bestreichen und mit Salami, Paprika und Käse belegen. Der Käse kommt nach oben, so bleibt die Salami liegen.',
  'In zwei Durchgängen je 5–6 Minuten backen, bis der Käse goldbraun zerläuft.'],
 'Was kommt auf euren Pizza-Toast?','#pizzatoast #neujahr #airfryer #heißluftfritteuse',
 'Homemade pizza toasts'+AF1+'holds two square slices of toast covered with melted golden brown cheese and salami. In front of it, right of the center, stands a round white plate with three square slices of crispy toast topped with red tomato sauce, small round salami slices, thin red bell pepper strips and plenty of melted golden brown bubbling cheese.'+AF2,
 ztv=['8 Scheiben Toastbrot','200 g passierte Tomaten','100 g Salami in dünnen Scheiben','200 g geriebener Käse (Gouda)','1 rote Paprika','1 EL Olivenöl','1 TL getrockneter Oregano','1 Zehe Knoblauch','Salz, Pfeffer'],zeile2='in 20 Minuten fertig')

for _r in R:
    _w=_r['prompt'].lower(); assert 'glass' not in _w and ' no ' not in _w and 'without' not in _w,(_r['key'],'Prompt nur positiv beschreiben')
