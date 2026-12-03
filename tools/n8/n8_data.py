# -*- coding: utf-8 -*-
# N8 – Nischenseiten Fr 4.12.2026, ab jetzt je Seite 2 Rezeptbilder um 12:00 und 20:00 (Kev 30.11.), dazu 1 Reel um 18:45.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos: Hugging Face Inference (Qwen-Image) über Kevs HF-Guthaben
# (Kev 30.11.: „Mit Huggingface guthaben“), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N7.
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-04']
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

# =============================== KUCHENHERZ (Fr 4.12.) ===============================
P('KH',0,0,'KHMandarinenSchmand','Omas Mandarinen-Schmand-Kuchen','Mandarinen-Schmand',['Mit Mandarinen!','Cremiger Schmand-Guss!','Wie bei Oma!'],
 ['250 g Mehl','100 g Zucker','125 g Butter (weich)','1 Ei','1 TL Backpulver','2 Dosen Mandarinen (je 175 g)','2 Pck. Vanillepudding','600 g Schmand'],
 ['Für die Füllung: 500 ml Milch, 80 g Zucker','Für den Guss: 2 EL Zucker, 1 Pck. Vanillezucker','1 Prise Salz'],
 '1 Springform (26 cm), 12 Stücke','ca. 1 Std. 30 Min. + 3 Std. Kühlzeit',
 'Ein mürber Boden, darauf eine dicke Vanillepudding-Schicht voller Mandarinen und obendrauf ein cremiger, leicht säuerlicher Schmand-Guss. Der Klassiker von jeder Familienfeier.',
 ['Mehl, 100 g Zucker, weiche Butter, Ei, Backpulver und Salz zu einem glatten Teig verkneten. Eine Springform (26 cm) damit auslegen und einen 3 cm hohen Rand hochziehen.',
  'Die Mandarinen gut abtropfen lassen. Den Pudding mit 500 ml Milch und 80 g Zucker kochen, 300 g Schmand unterrühren, die Hälfte der Mandarinen unterheben und alles auf den Boden füllen.',
  'Bei 175 °C Ober-/Unterhitze ca. 50 Minuten backen. Den restlichen Schmand mit 2 EL Zucker und Vanillezucker glatt rühren, auf den heißen Kuchen streichen und mit den restlichen Mandarinen belegen.',
  'Weitere 10 Minuten backen, in der Form auskühlen lassen und mindestens 3 Stunden kalt stellen.'],
 'Mandarinen-Schmand-Kuchen: Gab es den bei euch auch auf jedem Geburtstag?','#mandarinenkuchen #schmandkuchen #omasrezepte #kuchenliebe',
 'A round German mandarin sour cream cake (Mandarinen-Schmand-Kuchen) on a cake plate: a golden shortcrust base with a high rim, a thick creamy pale yellow vanilla pudding layer with mandarin segments inside and a smooth white sour cream topping covered with shiny orange mandarin segments, one slice cut out and lying on a small plate in front clearly showing the layers.'+PZ)
P('KH',0,1,'KHFlorentiner','Omas Florentiner','Florentiner',['Knusprige Mandeln!','Mit Schokoboden!','Wie vom Konditor!'],
 ['200 g Mandelblättchen','100 g Zucker','100 g Sahne','50 g Butter','2 EL Honig','50 g Orangeat','30 g Mehl','150 g Zartbitterschokolade'],
 ['1 Pck. Vanillezucker','1 Prise Salz'],
 'ca. 25 Stück, 2 Backbleche','ca. 45 Minuten + Abkühlzeit',
 'Hauchdünne, knusprige Mandeltaler mit Karamell und Orangeat, die Unterseite in Zartbitterschokolade getaucht. Bei Oma gab es sie nur in der Weihnachtszeit und sie waren immer als Erstes weg.',
 ['Zucker, Sahne, Butter, Honig, Vanillezucker und Salz in einem Topf aufkochen und unter Rühren 2 Minuten köcheln lassen.',
  'Den Topf vom Herd nehmen, Mandelblättchen, fein gehacktes Orangeat und Mehl unterrühren.',
  'Mit einem Teelöffel kleine Häufchen mit viel Abstand auf Bleche mit Backpapier setzen und flach drücken. Bei 180 °C Ober-/Unterhitze 8–10 Minuten goldbraun backen und auf dem Blech abkühlen lassen.',
  'Die Schokolade schmelzen, die Unterseiten der Florentiner hineintauchen und mit einer Gabel Wellen hineinziehen. Fest werden lassen.'],
 'Florentiner: mit oder ohne Orangeat?','#florentiner #plätzchen #weihnachtsbäckerei #omasrezepte',
 'Many thin round golden caramelized almond florentine cookies with sliced almonds and small pieces of candied orange peel, some turned over showing a dark chocolate underside with wavy fork lines, arranged on a vintage plate and a few lying on the cloth in front.'+PZ)
# =============================== OMAS KOCHTOPF (Fr 4.12.) ===============================
P('OK',0,0,'OKKohlrouladen','Omas Kohlrouladen','Kohlrouladen',['Mit Hackfleisch!','In würziger Soße!','Wie bei Oma!'],
 ['1 Weißkohl','500 g gem. Hackfleisch','1 Brötchen vom Vortag','1 Ei','2 Zwiebeln','500 ml Brühe','2 EL Tomatenmark','2 EL Butterschmalz'],
 ['1 TL Senf','1 TL Paprikapulver','100 ml Sahne','Salz und Pfeffer','Küchengarn','Salzkartoffeln zum Servieren'],
 '4 Portionen (8 Rouladen)','ca. 1 Std. 30 Minuten',
 'Zarte Weißkohlblätter, gefüllt mit würzigem Hackfleisch, rundherum angebraten und in einer kräftigen Soße geschmort. Dazu Salzkartoffeln, so wie es sie bei Oma an kalten Tagen gab.',
 ['Den Strunk aus dem Kohl schneiden, den Kohl in Salzwasser 10 Minuten kochen und 8 große Blätter ablösen. Die dicken Blattrippen flach schneiden.',
  'Das Brötchen einweichen und ausdrücken. 1 Zwiebel fein würfeln und mit Hackfleisch, Brötchen, Ei, Senf, Paprikapulver, Salz und Pfeffer verkneten. Auf die Blätter verteilen, die Seiten einschlagen, aufrollen und mit Küchengarn zubinden.',
  'Die Rouladen im Butterschmalz rundherum kräftig anbraten. Die zweite Zwiebel würfeln, mit dem Tomatenmark kurz mitrösten und mit der Brühe ablöschen.',
  'Zugedeckt 50 Minuten schmoren lassen, dabei einmal wenden. Die Rouladen herausnehmen, die Soße mit Sahne verfeinern, abschmecken und mit Salzkartoffeln servieren.'],
 'Kohlrouladen: mit Kartoffeln oder mit Püree?','#kohlrouladen #omasrezepte #hausmannskost #wintergericht',
 'A deep vintage plate with two browned German cabbage rolls (Kohlrouladen) made of tender light green white cabbage leaves tied with kitchen string, in a rich reddish brown sauce, one roll cut open in front showing the juicy minced meat filling, served with boiled peeled yellow potatoes, the braising pan with more cabbage rolls blurred behind.'+PZ)
P('OK',0,1,'OKArmeRitter','Omas Arme Ritter mit Zimtzucker','Arme Ritter',['Aus altem Brötchen!','Mit Zimtzucker!','Wie bei Oma!'],
 ['4 Brötchen vom Vortag','250 ml Milch','2 Eier','1 Pck. Vanillezucker','3 EL Zucker','1 TL Zimt','2 EL Butter','1 Glas Apfelmus'],
 ['1 Prise Salz'],
 '4 Portionen','ca. 20 Minuten',
 'Altes Brötchen in Vanillemilch und Ei getaucht, in Butter goldbraun gebraten und in Zimtzucker gewälzt. Bei Oma wurde nichts weggeworfen, und daraus wurde das beste Abendessen der Woche.',
 ['Die Brötchen in 2 cm dicke Scheiben schneiden. Milch, Eier, Vanillezucker und Salz in einer flachen Schale verquirlen.',
  'Zucker und Zimt in einem tiefen Teller mischen.',
  'Die Brötchenscheiben von beiden Seiten kurz in der Eiermilch einweichen und in der Butter bei mittlerer Hitze von jeder Seite 2–3 Minuten goldbraun braten.',
  'Noch heiß im Zimtzucker wenden und mit Apfelmus servieren.'],
 'Arme Ritter: mit Apfelmus oder mit Vanillesoße?','#armeritter #omasrezepte #resteverwertung #zimtzucker',
 'A vintage plate with a stack of golden brown pan-fried German bread slices (Arme Ritter, French toast made from bread rolls) generously coated in cinnamon sugar, one slice cut showing the soft custard-soaked inside, a small glass bowl of applesauce beside the plate, the frying pan with more slices blurred behind.'+PZ)
# =============================== HEISSLUFTHELD (Fr 4.12.) ===============================
H(0,0,'HHHaehnchenschenkel','Knusprige Hähnchenschenkel aus dem Airfryer','Außen knusprig, innen saftig:',['HÄHNCHENSCHENKEL','AUS DEM AIRFRYER'],
 [Z('4 Stück','Hähnchenschenkel','haehnchenschenkel'),Z('2 EL','Öl','oel'),Z('2 TL','Paprikapulver','paprikapulver'),Z('2 Zehen','Knoblauch','knoblauch'),Z('1 EL','Honig','honig'),Z('1 TL','Salz','salz'),Z('1 Zweig','Rosmarin','rosmarin')],['Pfeffer'],
 '4 Portionen','ca. 40 Minuten',
 'Goldbraune Hähnchenschenkel mit knuspriger Paprika-Honig-Haut, ganz ohne Backofen. Der Airfryer macht die Haut kross und das Fleisch bleibt saftig.',
 ['Knoblauch fein hacken und mit Öl, Paprikapulver, Honig, Salz, Pfeffer und den gezupften Rosmarinnadeln verrühren.',
  'Die Hähnchenschenkel trocken tupfen und rundherum mit der Marinade einreiben.',
  'Mit der Hautseite nach unten in den Korb legen und im Airfryer bei 190 °C 15 Minuten garen, wenden und weitere 12–15 Minuten knusprig braun garen, bis kein rosa Fleischsaft mehr austritt.'],
 'Hähnchenschenkel: mit Pommes oder mit Kartoffelsalat?','#hähnchenschenkel #hähnchen #airfryer #heißluftfritteuse',
 'Four crispy golden brown roasted chicken legs with shiny paprika honey skin and a few rosemary needles lie on a white plate in the foreground, one leg cut open showing the juicy white meat, and two more chicken legs lie inside the pulled-out drawer basket. The food is large and close to the camera, the air fryer is smaller in the background.'+PH)
H(0,1,'HHBratapfel','Bratäpfel aus dem Airfryer','Wie bei Oma, nur schneller:',['BRATÄPFEL','AUS DEM AIRFRYER'],
 [Z('4 Stück','Äpfel','aepfel'),Z('50 g','Marzipanrohmasse','marzipanrohmasse'),Z('30 g','Rosinen','rosinen'),Z('30 g','Mandeln (gehackt)','mandeln'),Z('1 TL','Zimt','zimt'),Z('20 g','Butter','butter'),Z('½ Pck.','Vanillepudding-Pulver','vanillepudding_pulver')],['2 EL Zucker (1 EL Füllung, 1 EL Soße)','500 ml Milch für die Vanillesoße'],
 '4 Stück','ca. 30 Minuten',
 'Weiche, duftende Bratäpfel mit einer Füllung aus Marzipan, Rosinen und Mandeln, dazu warme Vanillesoße. Im Airfryer in 20 Minuten fertig, ganz ohne den Backofen anzuheizen.',
 ['Von den Äpfeln einen Deckel abschneiden und das Kerngehäuse großzügig ausstechen.',
  'Marzipan klein würfeln und mit Rosinen, Mandeln, Zimt und 1 EL Zucker mischen. In die Äpfel füllen und je ein Stück Butter obendrauf setzen, Deckel wieder auflegen.',
  'Die Äpfel in den Korb stellen und im Airfryer bei 170 °C 18–20 Minuten garen, bis sie weich sind.',
  'Das halbe Päckchen Puddingpulver mit 1 EL Zucker und etwas Milch glatt rühren, in die restliche kochende Milch rühren und 1 Minute köcheln lassen. So wird es eine cremige Vanillesoße. Die Bratäpfel damit servieren.'],
 'Bratapfel: mit Vanillesoße oder mit Vanilleeis?','#bratapfel #bratäpfel #airfryer #heißluftfritteuse',
 'Two soft baked red apples with wrinkled skin and their lids leaning on top, filled with marzipan, raisins and chopped almonds, stand in a shallow white bowl in the foreground with warm vanilla custard sauce poured around them, one apple cut open showing the soft filling, and two more baked apples stand inside the pulled-out drawer basket. The food is large and close to the camera, the air fryer is smaller in the background.'+PH)
