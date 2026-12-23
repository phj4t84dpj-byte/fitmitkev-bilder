# -*- coding: utf-8 -*-
# N29 – Nischenseiten Fr 25.12.2026 (1. Weihnachtsfeiertag). Kuchenherz 2 Bilder (12:00, 20:00), Heißluftheld und Omas Kochtopf je 1 Bild um 12:00. Kein Kuchenherz-Reel (Pause seit 24.12.).
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos über Higgsfield (gpt_image_2_6), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N28 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-25']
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

# =============================== KUCHENHERZ (Fr 25.12.) ===============================
P('KH',0,0,'KHKaeseSahne','Omas Käse-Sahne-Torte mit Mandarinen','Käse-Sahne-Torte',['Der Torten-Klassiker!','Cremig wie früher!','Für die Feiertage!'],
 ['4 Eier','250 g Zucker','120 g Mehl','500 g Magerquark','500 ml Sahne','1 Dose Mandarinen','1 Zitrone','9 Blatt Gelatine'],
 ['1 TL Backpulver, 1 Prise Salz','2 Pck. Vanillezucker','Puderzucker zum Bestäuben'],
 '1 Springform (26 cm), 12 Stücke','ca. 1 Stunde + Kühlzeit',
 'Omas Käse-Sahne-Torte mit Mandarinen: zwei lockere Biskuitböden, dazwischen eine hohe, cremige Schicht aus Quark und Sahne mit saftigen Mandarinen. Sie lässt sich gut am Vortag machen und ist nach dem Festessen genau richtig, weil sie so schön frisch schmeckt.',
 ['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und den Boden einer Springform (26 cm) mit Backpapier auslegen. Eier, 120 g Zucker, 1 Päckchen Vanillezucker und Salz 8 Minuten hell und schaumig schlagen. Mehl und Backpulver darübersieben und vorsichtig unterheben. 25 Minuten backen, auskühlen lassen und einmal waagerecht durchschneiden.',
  'Die Gelatine 5 Minuten in kaltem Wasser einweichen. Quark, 130 g Zucker, 1 Päckchen Vanillezucker, Saft und abgeriebene Schale der Zitrone glatt rühren. Die Gelatine ausdrücken und bei kleiner Hitze auflösen, erst 3 EL Quark hineinrühren, dann alles zügig unter den restlichen Quark rühren.',
  'Die Sahne steif schlagen und unterheben, sobald der Quark am Rand anfängt fest zu werden. Die Mandarinen gut abtropfen lassen und vorsichtig unterziehen.',
  'Einen Tortenring um den unteren Boden legen und die Creme einfüllen. Den oberen Boden in 12 Stücke schneiden und auflegen, dann lässt sich die Torte später sauber teilen. Mindestens 4 Stunden kalt stellen und mit Puderzucker bestäuben.'],
 'Käse-Sahne-Torte: mit Mandarinen oder lieber ohne?','#käsesahnetorte #mandarinen #torte #backen #omasrezepte',
 'A whole round German cream cheese torte (Kaese-Sahne-Torte) about 9 cm tall on a vintage cake plate: a thin pale yellow sponge cake layer at the bottom, a very thick smooth white quark cream layer with orange mandarin segments inside visible at the sides, a thin golden sponge layer on top cut into twelve wedges and dusted with white powdered sugar, one slice cut out and lying on a vintage plate in front clearly showing from the side the thin sponge layers, the thick white cream and the orange mandarin segments, no writing, no candles.')
P('KH',0,1,'KHWindbeutel','Omas Windbeutel mit Kirschen und Sahne','Windbeutel mit Kirschen',['Luftig und leicht!','Mit ganz viel Sahne!','Schmecken allen!'],
 ['250 ml Wasser','75 g Butter','150 g Mehl','4 Eier','500 ml Sahne','1 Glas Kirschen','2 EL Speisestärke','40 g Zucker'],
 ['1 Prise Salz','2 Pck. Vanillezucker, 2 Pck. Sahnesteif','Puderzucker zum Bestäuben'],
 '12 Stück','ca. 1 Stunde',
 'Omas Windbeutel mit Kirschen und Sahne: außen goldbraun, innen luftig, gefüllt mit Sauerkirschen und einer dicken Portion Vanillesahne. Den Teig rührt man im Topf, das hat Oma immer nebenbei gemacht, während der Kaffee durchlief.',
 ['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein Blech mit Backpapier auslegen. Wasser, Butter und Salz aufkochen. Das Mehl auf einmal hineingeben und mit einem Kochlöffel rühren, bis sich ein Kloß bildet und am Topfboden ein weißer Belag entsteht.',
  'Den Teig in eine Schüssel geben und 5 Minuten abkühlen lassen. Die Eier einzeln unterrühren, bis der Teig glänzt und schwer vom Löffel fällt. 12 Häufchen mit viel Abstand auf das Blech setzen.',
  '25–30 Minuten goldbraun backen. Die Ofentür dabei geschlossen lassen, sonst fallen sie zusammen. Sofort aufschneiden und auskühlen lassen.',
  'Die Kirschen abtropfen lassen. 150 ml Saft mit Zucker und Speisestärke verrühren, aufkochen, die Kirschen unterheben und abkühlen lassen. Die Sahne mit Vanillezucker und Sahnesteif steif schlagen. Kirschen und Sahne einfüllen, den Deckel aufsetzen und mit Puderzucker bestäuben.'],
 'Windbeutel: mit Kirschen oder nur mit Sahne?','#windbeutel #kirschen #sahne #backen #omasrezepte',
 'Five large golden brown cream puffs (Windbeutel) on a vintage oval serving plate, each cut open horizontally and filled with a layer of glossy dark red sour cherries and a thick swirl of white whipped cream, the crispy choux lid sitting on top of the cream dusted with white powdered sugar, one cream puff standing in front on a small vintage plate clearly showing the cherries and the thick cream, no fresh cherries with stems, no candles.')

# =============================== OMAS KOCHTOPF (Fr 25.12.) ===============================
P('OK',0,0,'OKHochzeitssuppe','Omas Hochzeitssuppe mit Eierstich','Hochzeitssuppe',['Nicht nur zur Hochzeit!','Mit Eierstich!','Wärmt von innen!'],
 ['1 Suppenhuhn','300 g Rinderhack','4 Eier','3 Karotten','1 Stange Lauch','¼ Knollensellerie','150 g Suppennudeln','1 Bund Petersilie'],
 ['125 ml Milch','2 EL Semmelbrösel','1 Zwiebel, 1 Lorbeerblatt','Salz, Pfeffer, Muskat'],
 '6 bis 8 Teller','ca. 2 ½ Stunden, die meiste Zeit köchelt sie allein',
 'Omas Hochzeitssuppe mit Eierstich: eine klare, kräftige Hühnerbrühe mit kleinen Fleischklößchen, zartem Eierstich, Gemüse und Nudeln. Früher gab es sie zu jedem großen Fest als Erstes, und am Tag danach wurde der Rest wieder warm gemacht.',
 ['Das Suppenhuhn mit 2,5 Litern kaltem Wasser, Zwiebel, Lorbeerblatt und 2 TL Salz aufsetzen. Sellerie und eine Karotte grob schneiden und dazugeben. 2 Stunden leise köcheln lassen und den Schaum abschöpfen. Das Huhn herausnehmen, die Brühe durch ein Sieb gießen und das Fleisch klein schneiden.',
  'Für den Eierstich 3 Eier mit der Milch, etwas Salz und Muskat verquirlen und in eine gefettete Schale gießen. Abdecken und in einem Topf mit heißem Wasser 25–30 Minuten stocken lassen, das Wasser darf nicht kochen. Auf ein Brett stürzen und würfeln.',
  'Das Hackfleisch mit 1 Ei, Semmelbröseln, Salz und Pfeffer verkneten und kirschgroße Klößchen formen. In der leicht siedenden Brühe 8 Minuten gar ziehen lassen. Die restlichen Karotten in Scheiben und den Lauch in Ringe schneiden und mitgaren.',
  'Die Nudeln extra kochen, damit die Brühe klar bleibt. Nudeln, Hühnerfleisch und Eierstich auf die Teller verteilen, die heiße Suppe darübergießen und mit Petersilie bestreuen.'],
 'Hochzeitssuppe: bei euch mit Nudeln oder mit Reis?','#hochzeitssuppe #eierstich #festtagssuppe #weihnachtsessen #omasrezepte',
 'A wide deep vintage soup plate with a thin floral rim filled with clear golden German wedding soup (Hochzeitssuppe): small round browned beef meatballs, small pale yellow firm egg custard cubes, thin orange carrot slices, light green leek rings, short thin soup noodles and small pieces of chicken in a clear shiny golden broth, sprinkled with fresh green parsley, a vintage enamel soup pot with the same soup and a ladle blurred behind it, no bread, no cream, no candles.')

# =============================== HEISSLUFTHELD (Fr 25.12.) ===============================
H(0,0,'HHKlossscheiben','Knusprige Kloßscheiben aus dem Airfryer','Klöße übrig?',['KNUSPRIGE','KLOSS-SCHEIBEN'],
 [Z('6 Stück','Klöße vom Vortag','kartoffelkloesse'),Z('2 EL','Öl','oel'),Z('40 g','Parmesan','parmesan'),Z('1 TL','Paprikapulver','paprikapulver'),Z('200 g','Schmand','schmand'),Z('1 Bund','Schnittlauch','schnittlauch')],['Salz, Pfeffer','1 Spritzer Zitronensaft'],
 '3 bis 4 Portionen','ca. 20 Minuten',
 'Knusprige Kloßscheiben aus dem Airfryer: Vom Festessen sind Klöße übrig? Schneide sie in Scheiben, ein bisschen Öl und Parmesan darauf, und nach einer Viertelstunde sind sie außen goldbraun und innen weich. Dazu ein Dip aus Schmand und Schnittlauch, und aus dem Rest ist ein neues Essen geworden.',
 ['Die kalten Klöße in 1 cm dicke Scheiben schneiden und mit Küchenpapier trocken tupfen. Direkt aus dem Kühlschrank lassen sie sich am besten schneiden.',
  'Öl, Paprikapulver und etwas Salz verrühren, die Scheiben von beiden Seiten damit bestreichen und mit dem Parmesan bestreuen.',
  'Den Airfryer auf 200 °C vorheizen. Die Scheiben nebeneinander in den Korb legen und 12–14 Minuten knusprig backen, nach der Hälfte wenden.',
  'Schmand, Schnittlauch, Zitronensaft, Salz und Pfeffer verrühren und zu den heißen Kloßscheiben servieren.'],
 'Klöße am nächsten Tag: gebraten oder einfach aufgewärmt?','#klöße #resteverwertung #airfryer #heißluftfritteuse',
 'About ten round thick golden brown crispy pan-fried looking potato dumpling slices on a wooden board, each about 6 cm wide, crunchy browned surface with a thin melted parmesan crust and fine red paprika specks, one slice broken in half in front showing the soft pale potato inside, a small white bowl of creamy white sour cream dip with green chives beside them on the right, more crispy golden dumpling slices sitting in the air fryer basket behind, no salad, no meat, no fries.')

ZT={'KHKaeseSahne':['4 Eier','250 g Zucker','120 g Mehl','500 g Magerquark','500 ml Sahne','1 Dose Mandarinen (175 g abgetropft)','1 Bio-Zitrone','9 Blatt Gelatine'],
    'KHWindbeutel':['250 ml Wasser','75 g Butter','150 g Mehl','4 Eier','500 ml Sahne','1 Glas Sauerkirschen (350 g abgetropft)','2 EL Speisestärke','40 g Zucker'],
    'OKHochzeitssuppe':['1 Suppenhuhn (ca. 1,3 kg)','300 g Rinderhackfleisch','4 Eier','3 Karotten','1 Stange Lauch','¼ Knollensellerie','150 g feine Suppennudeln','1 Bund Petersilie']}
for _r in R:
    if _r['key'] in ZT: assert len(ZT[_r['key']])==len(_r['zl']); _r['zt']=ZT[_r['key']]
