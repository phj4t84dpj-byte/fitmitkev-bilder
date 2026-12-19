# -*- coding: utf-8 -*-
# N24 – Nischenseiten So 20.12.2026 (4. Advent). Kev 4.12., 10:22: „Heißluftheld und Omas Kochtopf 1 Bild am Tag“ → Kuchenherz 2 Bilder (12:00, 20:00) + Reel 18:45,
# Heißluftheld und Omas Kochtopf je 1 Bild um 12:00.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos heute alle über Higgsfield (gpt_image_2_6, je 0,75 Credits; Qwen malte zuletzt Eier und Croissants dazu), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N23 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-20']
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






# =============================== KUCHENHERZ (So 20.12.) ===============================
P('KH',0,0,'KHSacher','Omas Sachertorte','Sachertorte',['Zum 4. Advent!','Schokoladig & saftig!','Wie bei Oma!'],
 ['150 g Zartbitter','150 g Butter','120 g Zucker','6 Eier','130 g Mehl','1 TL Backpulver','200 g Konfitüre','+ 200 g Schokolade'],
 ['1 Pck. Vanillezucker','1 Prise Salz','1 EL Öl für den Guss'],
 '1 Springform 26 cm, 12 Stücke','ca. 1 Stunde 30 Minuten',
 'Omas Sachertorte zum 4. Advent: ein saftiger Schokoladenboden, dazwischen und rundherum Aprikosenkonfitüre und obendrauf ein glänzender Schokoladenguss. Dazu ein Klecks Sahne, so wie im Kaffeehaus. Sie lässt sich gut am Vortag backen.',
 ['Den Ofen auf 170 °C Ober-/Unterhitze vorheizen und den Boden einer Springform (26 cm) mit Backpapier auslegen. 150 g Schokolade schmelzen und etwas abkühlen lassen.',
  'Die Eier trennen. Die weiche Butter mit 60 g Zucker und dem Vanillezucker cremig rühren, die Eigelbe nacheinander unterrühren, dann die Schokolade. Das Eiweiß mit dem Salz und dem restlichen Zucker steif schlagen.',
  'Mehl und Backpulver auf die Schokomasse sieben und unterrühren, den Eischnee vorsichtig unterheben. In die Form füllen und 50–55 Minuten backen (Stäbchenprobe). Auskühlen lassen.',
  'Den Boden einmal waagerecht durchschneiden. Die Konfitüre erwärmen, glatt rühren, den unteren Boden damit bestreichen, den oberen daraufsetzen und die Torte rundherum bestreichen. 200 g Schokolade mit dem Öl schmelzen, die Torte damit überziehen und fest werden lassen.'],
 'Sachertorte: mit Sahne oder ganz pur?','#sachertorte #schokoladentorte #sonntagskuchen #backen #omasrezepte',
 'A round classic Sachertorte chocolate cake about 6 cm tall on a vintage white cake stand: a perfectly smooth very glossy dark chocolate glaze covering the top and sides, one slice cut out and lying on a vintage plate in front clearly showing from the side two layers of dark moist chocolate sponge with a thin bright orange apricot jam layer in between and under the glaze, a dollop of white whipped cream beside the slice, a small fork, no writing, no letters, no decoration on top, no nuts, no fruit, no sprinkles.'+PZ)
P('KH',0,1,'KHMandelhoernchen','Omas Mandelhörnchen','Mandelhörnchen',['Wie vom Bäcker!','Nur 6 Zutaten!','Wie bei Oma!'],
 ['200 g Marzipan','100 g Puderzucker','1 Eiweiß','50 g Mandeln (gem.)','150 g Mandelblätter','100 g Zartbitter'],
 ['1 Prise Salz','Etwas Wasser zum Formen'],
 'ca. 16 Stück, 1 Backblech','ca. 40 Minuten',
 'Omas Mandelhörnchen: innen weich wie Marzipan, außen rundherum knusprige Mandelblättchen und die Enden in Schokolade getaucht. Genau wie beim Bäcker, nur selbst gemacht, und mit 6 Zutaten in 40 Minuten fertig.',
 ['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und ein Blech mit Backpapier auslegen. Die Marzipan-Rohmasse in Stücke zupfen und mit dem gesiebten Puderzucker, dem Eiweiß, den gemahlenen Mandeln und dem Salz zu einem glatten Teig verkneten.',
  'Den Teig in 16 Stücke teilen und mit nassen Händen zu kleinen Rollen formen, die Enden etwas dünner.',
  'Die Rollen in den Mandelblättchen wälzen, leicht andrücken, zu Hörnchen biegen und auf das Blech legen. 12–15 Minuten hellgolden backen und auskühlen lassen.',
  'Die Schokolade schmelzen, die Enden der Hörnchen hineintauchen und auf Backpapier fest werden lassen.'],
 'Mandelhörnchen: mit Schokoladenenden oder ganz ohne?','#mandelhörnchen #marzipan #plätzchen #weihnachtsbäckerei #omasrezepte',
 'Several German almond crescents (Mandelhörnchen) on a vintage plate: crescent shaped soft marzipan cookies about 10 cm long, completely covered with golden toasted flaked almonds, both tips dipped in glossy dark chocolate, a few more lying on the cloth in front, one broken in half showing the soft pale marzipan inside, no powdered sugar, no glaze, no sprinkles, no glasses.'+PZ)

# =============================== OMAS KOCHTOPF (So 20.12.) ===============================
P('OK',0,0,'OKEnte','Omas Entenkeulen mit Apfelrotkohl und Kroketten','Entenkeulen mit Rotkohl',['Für den Festtag!','Knusprige Haut!','Wie bei Oma!'],
 ['4 Entenkeulen','2 Zwiebeln','2 Äpfel','1 Glas Rotkohl','400 ml Geflügelfond','500 g Kroketten','2 EL Preiselbeeren'],
 ['Salz, Pfeffer, Majoran','1 Lorbeerblatt, 3 Nelken','1 EL Speisestärke'],
 '4 Portionen, Bräter','ca. 2 Stunden',
 'Omas Entenkeulen zum 4. Advent: im Ofen langsam gebraten, bis die Haut knusprig und das Fleisch zart ist. Dazu Apfelrotkohl mit Preiselbeeren, goldene Kroketten und eine kräftige Soße aus dem Bratensaft. Ein Festessen, das fast von allein im Ofen gelingt.',
 ['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Die Entenkeulen trocken tupfen, die Haut kreuzweise einritzen und mit Salz, Pfeffer und Majoran einreiben.',
  'Mit der Hautseite nach oben in einen Bräter legen, eine geviertelte Zwiebel und einen geviertelten Apfel dazugeben und 200 ml Fond angießen. 1,5 Stunden braten und zwischendurch mit dem Bratensaft begießen. Für die letzten 15 Minuten den Ofen auf 220 °C stellen, damit die Haut knusprig wird.',
  'Die zweite Zwiebel und den zweiten Apfel würfeln, mit dem Rotkohl, Lorbeer, Nelken und Preiselbeeren 20 Minuten köcheln lassen. Die Kroketten nach Packungsangabe im Ofen backen.',
  'Den Bratensaft durch ein Sieb in einen Topf gießen, das Fett abschöpfen und den restlichen Fond dazugeben. Mit der in wenig Wasser angerührten Stärke binden und abschmecken. Die Keulen mit Rotkohl, Kroketten und Soße servieren.'],
 'Ente zum Fest: mit Klößen oder mit Kroketten?','#ente #entenkeule #rotkohl #weihnachtsessen #omasrezepte',
 'A vintage plate with a German festive duck dinner: one roasted duck leg with very crispy golden brown glossy skin, a portion of dark red braised red cabbage with small apple pieces, five golden crispy potato croquettes and dark brown gravy poured beside the duck, a small vintage bowl of red cabbage and a gravy boat behind, a knife and fork beside the plate, no dumplings, no salad, no bread, no wine glass.'+PZ)

# =============================== HEISSLUFTHELD (So 20.12.) ===============================
H(0,0,'HHKasseler','Kasseler im Blätterteig aus dem Airfryer','Nur 5 Zutaten:',['KASSELER','IM BLÄTTERTEIG'],
 [Z('1 Rolle','Blätterteig','blaetterteig'),Z('600 g','Kasseler (am Stück)','kasseler'),Z('2 EL','Senf','senf'),Z('4 Scheiben','Käse','kaesescheiben'),Z('1 Stück','Ei','ei')],['Etwas Pfeffer'],
 '4 Portionen','ca. 35 Minuten',
 'Kasseler im Blätterteig aus dem Airfryer: zartes Kasseler mit Senf und Käse, eingewickelt in knusprigen Blätterteig. Mit nur 5 Zutaten ein Festtagsessen, das kaum Arbeit macht. Dazu passen Sauerkraut, Kartoffelsalat oder einfach ein grüner Salat.',
 ['Den Blätterteig 5 Minuten vor dem Verarbeiten aus dem Kühlschrank nehmen und ausrollen. Das Kasseler trocken tupfen, rundherum mit Senf bestreichen und pfeffern.',
  'Die Käsescheiben in die Mitte des Teigs legen, das Kasseler daraufsetzen, den Teig darüberschlagen und die Enden gut andrücken. Mit der Naht nach unten drehen und die Oberseite ein paarmal schräg einschneiden.',
  'Das Ei verquirlen und den Teig damit bestreichen. Auf ein Stück Backpapier in den Korb legen.',
  'Im Airfryer bei 180 °C 22–25 Minuten goldbraun backen. 5 Minuten ruhen lassen und in dicke Scheiben schneiden.'],
 'Kasseler im Blätterteig: mit Sauerkraut oder Kartoffelsalat dazu?','#kasseler #blätterteig #airfryer #heißluftfritteuse',
 'A golden baked puff pastry loaf (smoked pork loin in puff pastry) on a wooden board: a long loaf with a crisp flaky golden brown pastry crust with diagonal scored cuts on top, the front end cut into three thick slices that lie in front showing a juicy pink smoked pork loin core wrapped in a thin layer of melted cheese and golden flaky pastry, a small bowl of mustard beside, one more slice in the air fryer basket behind, not bread, no vegetables, no salad, no sauce. '+PH)

ZT={'KHSacher':['150 g Zartbitterschokolade','150 g Butter','120 g Zucker','6 Eier','130 g Mehl','1 TL Backpulver','200 g Aprikosenkonfitüre','200 g Zartbitterschokolade für den Guss'],
    'KHMandelhoernchen':['200 g Marzipan-Rohmasse','100 g Puderzucker','1 Eiweiß','50 g gemahlene Mandeln','150 g Mandelblättchen','100 g Zartbitterschokolade'],
    'OKEnte':['4 Entenkeulen','2 Zwiebeln','2 Äpfel','1 Glas Rotkohl (ca. 700 g)','400 ml Geflügelfond','500 g Kroketten (TK)','2 EL Preiselbeeren']}
for _r in R:
    if _r['key'] in ZT: assert len(ZT[_r['key']])==len(_r['zl']); _r['zt']=ZT[_r['key']]
