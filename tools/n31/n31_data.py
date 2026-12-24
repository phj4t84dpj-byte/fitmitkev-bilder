# -*- coding: utf-8 -*-
# N31 – Nischenseiten So 27.12.2026. Kuchenherz 2 Bilder (12:00, 20:00), Heißluftheld und Omas Kochtopf je 1 Bild um 12:00. Kein Kuchenherz-Reel (Pause seit 24.12.).
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos über Higgsfield (gpt_image_2_6), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N30 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
# Silvester: Berliner (Kuchenherz), Soljanka (Omas Kochtopf), Käsestangen (Heißluftheld; Thema aus dem Trend-Radar Lauf 3).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-27']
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

# =============================== KUCHENHERZ (So 27.12.) ===============================
P('KH',0,0,'KHBerliner','Omas Berliner mit Marmelade','Berliner',['Wie vom Bäcker!','Mit Marmelade gefüllt!','Für Silvester!'],
 ['500 g Mehl','1 Würfel Hefe','250 ml Milch','60 g Zucker','80 g Butter','3 Eigelb','250 g Marmelade','Fett zum Ausbacken'],
 ['1 Pck. Vanillezucker, 1 Prise Salz','Puderzucker zum Bestäuben'],
 '16 Stück','ca. 45 Minuten + Gehzeit',
 'Omas Berliner mit Marmelade: weicher Hefeteig, goldbraun ausgebacken, mit dem hellen Kragen in der Mitte und dick mit Puderzucker bestäubt. Bei uns gab es sie an Silvester, und in einem steckte immer Senf statt Marmelade.',
 ['Die Milch lauwarm erwärmen und die Hefe mit 1 TL Zucker darin auflösen. Mehl, restlichen Zucker, Vanillezucker, Salz, weiche Butter und Eigelb dazugeben und 8 Minuten zu einem glatten Teig kneten. Zugedeckt 1 Stunde an einem warmen Ort gehen lassen.',
  'Den Teig 2 cm dick ausrollen, 16 Kreise (7 cm) ausstechen und auf einem bemehlten Tuch zugedeckt weitere 30 Minuten gehen lassen.',
  'Das Fett in einem Topf auf 170 °C erhitzen. Die Berliner mit der Oberseite nach unten hineingeben, mit Deckel 2–3 Minuten backen, wenden und ohne Deckel weitere 2–3 Minuten goldbraun backen. Auf Küchenpapier abtropfen lassen.',
  'Die Marmelade glatt rühren, in einen Spritzbeutel mit langer Tülle füllen und seitlich in die Berliner spritzen. Dick mit Puderzucker bestäuben.'],
 'Berliner, Krapfen oder Pfannkuchen: Wie heißen sie bei euch?','#berliner #krapfen #silvester #backen #omasrezepte',
 'A pile of eight homemade German Berliner doughnuts (round, golden brown, without a hole, each with a pale ring around the middle) thickly dusted with white powdered sugar on a vintage cake plate, one in front torn open showing the fluffy yellow crumb and red raspberry jam filling, a small vintage bowl of red jam beside the plate, no icing glaze, no sprinkles, no chocolate, no candles.')
P('KH',0,1,'KHZitronenrolle','Omas Zitronenrolle','Zitronenrolle',['Luftiger Biskuit!','Frische Zitronencreme!','Schnell aufgerollt!'],
 ['4 Eier','120 g Zucker','100 g Mehl','2 Zitronen','250 g Magerquark','300 ml Sahne','4 Blatt Gelatine','Puderzucker'],
 ['1 Pck. Vanillezucker, 1 TL Backpulver','1 Prise Salz'],
 '1 Rolle, 12 Scheiben','ca. 40 Minuten + Kühlzeit',
 'Omas Zitronenrolle: ein luftiger Biskuit, noch warm aufgerollt, gefüllt mit einer frischen Zitronen-Quark-Sahne. Nach all den schweren Torten der Feiertage ist sie genau das Richtige, und in einer guten halben Stunde ist sie fertig zum Kühlen.',
 ['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein Backblech mit Backpapier auslegen. Die Eier mit 80 g Zucker, Vanillezucker und Salz 6 Minuten hell und dick schaumig schlagen. Mehl und Backpulver darübersieben und vorsichtig unterheben.',
  'Den Teig auf dem Blech glatt streichen und 10 Minuten backen. Sofort auf ein mit Zucker bestreutes Küchentuch stürzen, das Backpapier abziehen und den Biskuit mit dem Tuch aufrollen. Auskühlen lassen.',
  'Die Gelatine einweichen. Quark, 40 g Zucker, Saft und abgeriebene Schale der Zitronen verrühren. Die Gelatine ausdrücken, bei schwacher Hitze auflösen, mit 3 EL Creme verrühren und unter die restliche Creme ziehen. Die Sahne steif schlagen und unterheben.',
  'Den Biskuit entrollen, mit der Creme bestreichen, wieder aufrollen und 2 Stunden kalt stellen. Mit Puderzucker bestäuben und in Scheiben schneiden.'],
 'Biskuitrolle: mit Zitrone, Erdbeeren oder Schokolade?','#zitronenrolle #biskuitrolle #zitrone #backen #omasrezepte',
 'A homemade German lemon Swiss roll (Biskuitrolle) on a vintage oval cake platter: a light golden sponge rolled into a spiral with a thick white lemon cream filling, dusted with white powdered sugar, three slices cut off and lying in front clearly showing the spiral of sponge and white cream, two thin lemon slices on the platter, no berries, no chocolate, no candles.')

# =============================== OMAS KOCHTOPF (So 27.12.) ===============================
P('OK',0,0,'OKSoljanka','Omas Soljanka','Soljanka',['Schön würzig!','Mit saurer Sahne!','Für die Silvesternacht!'],
 ['300 g Jagdwurst','200 g Kasseler','150 g Salami','4 Gewürzgurken','2 Zwiebeln','3 EL Tomatenmark','1 Glas Letscho','1 l Fleischbrühe'],
 ['2 EL Öl, 100 ml Gurkenwasser, 2 Lorbeerblätter','Saure Sahne, 1 Zitrone, 1 TL Paprikapulver'],
 '6 Portionen','ca. 45 Minuten',
 'Omas Soljanka: Jagdwurst, Kasseler und Salami, kräftig angebraten, dazu Gewürzgurken, Letscho und ein guter Schuss Gurkenwasser. Bei uns stand der große Topf in der Silvesternacht auf dem Herd, und nach Mitternacht hat sich jeder noch einen Teller geholt.',
 ['Jagdwurst, Kasseler und Salami in feine Streifen schneiden. Die Zwiebeln würfeln, die Gewürzgurken in kleine Stücke schneiden.',
  'Das Öl in einem großen Topf erhitzen und Wurst und Fleisch darin kräftig anbraten. Die Zwiebeln dazugeben und glasig dünsten, dann Tomatenmark und Paprikapulver kurz mitrösten.',
  'Mit der Brühe ablöschen. Letscho, Gurken, Gurkenwasser und Lorbeerblätter dazugeben und 25 Minuten leise köcheln lassen. Mit Salz und Pfeffer abschmecken.',
  'In Teller füllen und mit einem Klecks saurer Sahne und einer Zitronenscheibe servieren.'],
 'Soljanka: mit Zitrone und saurer Sahne oder pur?','#soljanka #silvester #ddrrezepte #suppe #omasrezepte',
 'A deep vintage soup plate with a thin floral rim filled with hearty red-orange German Soljanka soup with many thin strips of sausage, ham and salami, small green pickle pieces and red pepper strips, a dollop of white sour cream and one thin lemon slice on top, a slice of rustic bread beside the plate and an old enamel pot with more soup softly blurred behind it, no candles, no herb bouquet.')

# =============================== HEISSLUFTHELD (So 27.12.) ===============================
H(0,0,'HHKaesestangen','Käsestangen aus dem Airfryer','Fürs Silvester-Buffet:',['KÄSE-','STANGEN'],
 [Z('1 Rolle','Blätterteig','blaetterteig'),Z('100 g','Reibekäse','reibekaese'),Z('1 Stück','Ei','ei'),Z('2 EL','Sesam','sesam'),Z('1 TL','Paprikapulver','paprikapulver')],['Salz, nach Geschmack etwas Kümmel'],
 '16 Stück','ca. 20 Minuten',
 'Käsestangen aus dem Airfryer: eine Rolle Blätterteig, Käse, ein Ei und Sesam, mehr braucht es nicht. Gedreht, 8 Minuten in den Korb, und sie kommen goldbraun und knusprig heraus. Auf dem Silvester-Buffet sind sie als Erstes weg, also besser gleich die zweite Rolle bereitlegen.',
 ['Den Blätterteig entrollen und mit verquirltem Ei bestreichen. Eine Hälfte mit Käse und Paprikapulver bestreuen, die andere Hälfte darüberklappen und leicht andrücken.',
  'Die Oberseite mit Ei bestreichen und mit Sesam bestreuen. In 16 Streifen schneiden und jeden Streifen zwei- bis dreimal um sich selbst drehen.',
  'Den Airfryer auf 180 °C vorheizen. Die Stangen mit etwas Abstand in den Korb legen (in zwei Durchgängen) und 8–9 Minuten goldbraun backen.',
  'Kurz abkühlen lassen und aufrecht in einem Becher servieren.'],
 'Käsestangen: mit Sesam, Mohn oder Kümmel?','#käsestangen #silvester #airfryer #heißluftfritteuse',
 'A wooden board on the right with long twisted golden brown puff pastry cheese straws sprinkled with sesame seeds and baked cheese, a bundle of them standing upright in a plain white ceramic mug on the board, a few lying on the board in front, more cheese straws sitting in the air fryer basket behind, no dip, no bread.')
for _r in R:
    if _r['stil']=='board': _r['zeile2']='aus nur 5 Zutaten'   # auf dem Bild statt der Zeit (lange Zeiten nicht hervorheben), im Kommentar steht sie weiter

ZT={'KHBerliner':['500 g Mehl (Type 550)','1 Würfel frische Hefe (42 g)','250 ml Milch','60 g Zucker','80 g Butter (weich)','3 Eigelb','250 g Marmelade (z. B. Himbeere oder Pflaumenmus)','ca. 1 l Frittierfett oder Butterschmalz zum Ausbacken'],
    'KHZitronenrolle':['4 Eier','120 g Zucker','100 g Mehl','2 Zitronen (unbehandelt)','250 g Magerquark','300 ml Sahne','4 Blatt Gelatine','Puderzucker zum Bestäuben'],
    'OKSoljanka':['300 g Jagdwurst','200 g Kasseler (gekocht)','150 g Salami','4 Gewürzgurken','2 Zwiebeln','3 EL Tomatenmark','1 Glas Letscho (ca. 400 g)','1 l Fleischbrühe']}
for _r in R:
    if _r['key'] in ZT: assert len(ZT[_r['key']])==len(_r['zl']); _r['zt']=ZT[_r['key']]
