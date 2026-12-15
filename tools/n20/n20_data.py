# -*- coding: utf-8 -*-
# N20 – Nischenseiten Mi 16.12.2026. Kev 4.12., 10:22: „Heißluftheld und Omas Kochtopf 1 Bild am Tag“ → Kuchenherz 2 Bilder (12:00, 20:00) + Reel 18:45,
# Heißluftheld und Omas Kochtopf je 1 Bild um 12:00.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos: Hugging Face Inference (Qwen-Image) über Kevs HF-Guthaben
# (Kev 30.11.: „Mit Huggingface guthaben“), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N16 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-16']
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





# =============================== KUCHENHERZ (Mi 16.12.) ===============================
P('KH',0,0,'KHSchneewittchen','Omas Schneewittchenkuchen','Schneewittchen',['Mit Kirschen!','Schoko-Wellen!','Wie bei Oma!'],
 ['250 g weiche Butter','250 g Zucker','5 Eier','375 g Mehl','1 Glas Sauerkirschen','500 ml Milch','1 Pck. Pudding','400 g Sahne','200 g Zartbitter'],
 ['1 Pck. Backpulver','2 EL Kakao','1 Pck. Vanillezucker','2 Pck. Sahnesteif','2 EL Zucker für den Pudding'],
 '1 Backblech, ca. 20 Stücke','ca. 1 Stunde 15 Minuten + Kühlzeit',
 'Omas Schneewittchenkuchen vom Blech: saftiger Marmorboden mit Sauerkirschen, darauf eine dicke Vanille-Sahne-Creme und obendrauf Schokolade mit den typischen Wellen. Der Klassiker von jeder Kaffeetafel, der am besten am nächsten Tag schmeckt.',
 ['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech mit Backpapier auslegen. Butter, Zucker und Vanillezucker cremig schlagen, die Eier einzeln unterrühren. Mehl und Backpulver unterheben.',
  'Die Hälfte des Teigs aufs Blech streichen, unter den Rest den Kakao rühren und darauf verteilen, mit einer Gabel marmorieren. Die abgetropften Kirschen darauf verteilen und 25–30 Minuten backen. Auskühlen lassen.',
  'Aus Milch, Vanillepuddingpulver und 2 EL Zucker einen Pudding kochen und unter Rühren abkühlen lassen. Die Sahne mit Sahnesteif steif schlagen und unter den Pudding heben. Die Creme auf den Kuchen streichen und 1 Stunde kalt stellen.',
  'Die Schokolade schmelzen, über die Creme streichen und mit einer Gabel Wellen ziehen. Fest werden lassen und in Stücke schneiden.'],
 'Schneewittchenkuchen: kennst du ihn noch von Omas Kaffeetafel?','#schneewittchenkuchen #blechkuchen #kirschkuchen #backen #omasrezepte',
 'A rectangular German Schneewittchen sheet cake cut into squares on a vintage wooden cutting board: a glossy dark chocolate top with a wavy fork pattern, one square in front on a vintage plate clearly showing from the side a marbled light and dark sponge base with dark red sour cherries, a thick layer of pale yellow vanilla cream and the thin dark chocolate top, no whipped cream rosettes, no sprinkles, no fresh cherries.'+PZ)
P('KH',0,1,'KHMandelsplitter','Omas Mandelsplitter','Mandelsplitter',['Super schnell!','Ohne Backen!','Wie bei Oma!'],
 ['200 g Mandelstifte','200 g Zartbitter','100 g Vollmilch','1 EL Puderzucker','1 Pck. Vanillezucker'],
 ['1 Prise Zimt'],
 'ca. 30 Stück','ca. 30 Minuten + Kühlzeit',
 'Omas Mandelsplitter: geröstete Mandelstifte in Zartbitter- und Vollmilchschokolade, mit dem Löffel zu kleinen Häufchen gesetzt. Knackig, schokoladig und in einer halben Stunde fertig, ganz ohne Backofen. Gehören auf jeden bunten Teller.',
 ['Die Mandelstifte mit Puderzucker und Vanillezucker in einer Pfanne ohne Fett goldbraun rösten, bis der Zucker leicht karamellisiert. Auf einem Teller abkühlen lassen.',
  'Beide Schokoladen grob hacken und über dem warmen Wasserbad langsam schmelzen, den Zimt einrühren.',
  'Die Mandeln unter die Schokolade heben, bis alles gut überzogen ist.',
  'Mit zwei Teelöffeln kleine Häufchen auf Backpapier setzen und an einem kühlen Ort fest werden lassen.'],
 'Mandelsplitter: lieber Zartbitter oder Vollmilch?','#mandelsplitter #plätzchen #weihnachtsnaschen #ohnebacken #omasrezepte',
 'Many small irregular German Mandelsplitter clusters of slivered roasted almonds coated in glossy dark chocolate, piled on a vintage plate and a few lying on baking paper on the cloth in front, rough craggy surface with almond slivers sticking out, no icing, no sprinkles, no whole almonds, no paper cups.'+PZ)

# =============================== OMAS KOCHTOPF (Mi 16.12.) ===============================
P('OK',0,0,'OKRouladen','Omas Rinderrouladen mit Rotkohl','Rinderrouladen',['Für den Sonntag!','Schön zart!','Wie bei Oma!'],
 ['4 Rinderrouladen','4 TL Senf','4 Scheiben Bacon','2 Gewürzgurken','2 Zwiebeln','500 ml Rinderbrühe','200 ml Rotwein','1 Glas Rotkohl','800 g Kartoffeln'],
 ['2 EL Butterschmalz','1 EL Tomatenmark','Salz und Pfeffer','Etwas Speisestärke','Etwas Petersilie','Küchengarn'],
 '4 Portionen, Bräter','ca. 2 Stunden 15 Minuten',
 'Omas Rinderrouladen: dünne Rinderscheiben mit Senf, Bacon, Zwiebeln und Gewürzgurke gefüllt, aufgerollt und in einer kräftigen Rotweinsoße stundenlang geschmort. Dazu Rotkohl und Salzkartoffeln, so wie es sonntags bei Oma auf den Tisch kam.',
 ['Die Rouladen ausbreiten, salzen, pfeffern und dünn mit Senf bestreichen. Mit je einer Scheibe Bacon, ein paar Zwiebelstreifen und einem Gurkenviertel belegen, aufrollen und mit Küchengarn zubinden.',
  'Das Butterschmalz in einem Bräter erhitzen und die Rouladen rundherum kräftig anbraten. Die restliche Zwiebel und das Tomatenmark kurz mitrösten.',
  'Mit Rotwein ablöschen, die Brühe angießen und zugedeckt bei kleiner Hitze 1 ½–2 Stunden schmoren lassen.',
  'Den Rotkohl erwärmen und die Kartoffeln in Salzwasser garen. Die Soße mit etwas angerührter Speisestärke binden, abschmecken und alles zusammen servieren.'],
 'Rouladen: mit Rotkohl oder mit Bohnen?','#rinderrouladen #sonntagsessen #hausmannskost #rotkohl #omasrezepte',
 'A vintage white plate with two German beef roulades (Rinderrouladen) tied with kitchen twine, glossy dark brown gravy poured over them, one roulade cut open showing the bacon, onion and pickle filling, next to boiled potatoes and a heap of red cabbage (Rotkohl), a vintage gravy boat and a cast iron pan with more roulades in gravy behind, no dumplings, no vegetables other than red cabbage, no salad.'+PZ)

# =============================== HEISSLUFTHELD (Mi 16.12.) ===============================
H(0,0,'HHFiletSpeck','Schweinefilet im Speckmantel aus dem Airfryer','Zart & knusprig:',['SCHWEINEFILET IM','SPECKMANTEL'],
 [Z('1 Stück','Schweinefilet (ca. 500 g)','schweinefilet'),Z('8 Scheiben','Bacon','speck'),Z('1 EL','Senf','senf'),Z('1 EL','Honig','honig'),Z('1 Zehe','Knoblauch','knoblauch'),Z('2 Zweige','Rosmarin','rosmarin'),Z('1 EL','Öl','oel')],['Salz und Pfeffer'],
 '3 Portionen','ca. 35 Minuten',
 'Schweinefilet im Speckmantel aus dem Airfryer: das zarte Filet mit Honig-Senf bestrichen, in knusprigen Bacon gewickelt und mit Rosmarin gegart. Außen kross, innen saftig und rosa. Perfekt für die Feiertage, ohne den Ofen anzuheizen.',
 ['Das Filet trocken tupfen, Silberhaut entfernen, salzen und pfeffern. Senf, Honig, gepressten Knoblauch und Öl verrühren und das Filet damit bestreichen.',
  'Die Baconscheiben leicht überlappend nebeneinanderlegen, die Rosmarinzweige darauflegen und das Filet darin einwickeln.',
  'Das Filet mit der Naht nach unten in den Korb legen und im Airfryer bei 190 °C 20–22 Minuten garen, nach der Hälfte wenden.',
  '5 Minuten ruhen lassen, dann in dicke Scheiben schneiden.'],
 'Schweinefilet: mit Kartoffeln oder mit Spätzle?','#schweinefilet #airfryer #heißluftfritteuse #festessen',
 'A wooden board with a whole pork tenderloin wrapped in crispy golden-brown bacon strips with two rosemary sprigs, the front part cut into thick slices showing juicy light pink meat inside the crispy bacon ring, a few more slices in the air fryer basket behind, no sauce bowls, no potatoes, no vegetables.'+PH)
