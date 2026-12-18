# -*- coding: utf-8 -*-
# N23 – Nischenseiten Sa 19.12.2026. Kev 4.12., 10:22: „Heißluftheld und Omas Kochtopf 1 Bild am Tag“ → Kuchenherz 2 Bilder (12:00, 20:00) + Reel 18:45,
# Heißluftheld und Omas Kochtopf je 1 Bild um 12:00.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos heute alle über Higgsfield (gpt_image_2_6, je 0,75 Credits; Qwen malte zuletzt Eier und Croissants dazu), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N22 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-19']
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





# =============================== KUCHENHERZ (Sa 19.12.) ===============================
P('KH',0,0,'KHGewuerz','Omas Gewürzkuchen vom Blech','Gewürzkuchen',['Saftig & würzig!','Vom Blech!','Wie bei Oma!'],
 ['4 Eier','250 g Zucker','200 ml Öl','250 ml Milch','400 g Mehl','1 Pck. Backpulver','3 TL Lebkuchengewürz','+ 200 g Schokolade'],
 ['3 EL Backkakao','1 Pck. Vanillezucker','1 Prise Salz'],
 '1 Backblech, ca. 20 Stücke','ca. 45 Minuten',
 'Omas Gewürzkuchen vom Blech: ein saftiger Rührteig mit Lebkuchengewürz und Kakao, obendrauf eine Decke aus Schokolade. Er duftet beim Backen nach Weihnachten, gelingt immer und schmeckt am zweiten Tag sogar noch besser.',
 ['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein tiefes Backblech mit Backpapier auslegen.',
  'Eier, Zucker, Vanillezucker und Salz 5 Minuten hell und schaumig schlagen. Öl und Milch kurz unterrühren.',
  'Mehl, Backpulver, Lebkuchengewürz und Kakao mischen, darübersieben und nur kurz unterrühren, bis ein glatter Teig entsteht. Auf dem Blech verstreichen.',
  '25–30 Minuten backen (Stäbchenprobe) und abkühlen lassen. Die Schokolade (am besten Zartbitter) schmelzen, auf dem Kuchen verstreichen und fest werden lassen.'],
 'Gewürzkuchen: mit Schokoguss oder mit Zuckerguss?','#gewürzkuchen #blechkuchen #weihnachtskuchen #backen #omasrezepte',
 'A rectangular German spice sheet cake (Gewürzkuchen) cut into squares on a vintage wooden cutting board: a dark brown moist spiced cocoa sponge sheet cake about 3 cm high with a smooth glossy dark chocolate glaze on top, one square in front on a vintage plate clearly showing the dark brown fluffy crumb from the side under the chocolate glaze, no nuts, no fruit, no sprinkles, no cream, no powdered sugar, no decoration on top.'+PZ)
P('KH',0,1,'KHMarzipan','Omas Marzipankartoffeln','Marzipankartoffeln',['Nur 3 Zutaten!','Ohne Backen!','Wie bei Oma!'],
 ['200 g Rohmarzipan','80 g Puderzucker','2 EL Backkakao'],
 [],
 'ca. 30 Stück','ca. 20 Minuten',
 'Omas Marzipankartoffeln: kleine Kugeln aus Marzipan, in Kakao gewälzt. Sie werden nicht gebacken, nur geknetet und gerollt, und sind in 20 Minuten fertig. Mit nur 3 Zutaten das schnellste Stück auf dem Plätzchenteller.',
 ['Die Marzipan-Rohmasse in Stücke zupfen und mit dem gesiebten Puderzucker zu einer glatten Masse verkneten.',
  'Die Masse zu zwei Rollen formen, in etwa 30 gleich große Stücke schneiden und zwischen den Handflächen zu kleinen Kugeln rollen.',
  'Den Kakao in eine Schüssel geben, die Kugeln portionsweise darin wälzen und in einem Sieb den überschüssigen Kakao abschütteln.',
  'Mit einem Messerrücken ein bis zwei kleine Kerben eindrücken, dann sehen sie aus wie kleine Kartoffeln. In einer Dose kühl aufbewahren.'],
 'Marzipankartoffeln: selbst gemacht oder aus der Tüte?','#marzipankartoffeln #marzipan #ohnebacken #weihnachtsbäckerei #omasrezepte',
 'Many small round German marzipan potatoes (Marzipankartoffeln) piled on a vintage plate: small balls about 2.5 cm of pale marzipan completely dusted with brown cocoa powder, slightly irregular like tiny potatoes with small notches, a few more lying on the cloth in front, one ball cut in half showing the pale cream-colored marzipan inside, no chocolate coating, no nuts, no sprinkles, no paper cups, no glasses.'+PZ)

# =============================== OMAS KOCHTOPF (Sa 19.12.) ===============================
P('OK',0,0,'OKGriesskloesschen','Omas Grießklößchensuppe','Grießklößchensuppe',['Klare Brühe!','Wie am Sonntag!','Wie bei Oma!'],
 ['1,5 l Rinderbrühe','250 ml Milch','40 g Butter','120 g Grieß','2 Eier','2 Möhren','1 Stange Lauch'],
 ['Muskat und Salz','Etwas Petersilie'],
 '4 Portionen, großer Topf','ca. 40 Minuten',
 'Omas Grießklößchensuppe: klare Rinderbrühe mit lockeren Grießklößchen, Möhren und Lauch. Früher gab es sie als Vorsuppe am Sonntag und an den Feiertagen. Die Klößchen werden mit zwei Teelöffeln abgestochen und ziehen nur ein paar Minuten in der heißen Brühe.',
 ['Milch mit Butter, einer Prise Salz und etwas Muskat aufkochen. Den Grieß unter Rühren einrieseln lassen und so lange rühren, bis sich die Masse als Kloß vom Topfboden löst. 10 Minuten abkühlen lassen.',
  'Die Eier nacheinander unter die Grießmasse rühren, bis ein glatter Teig entsteht.',
  'Die Brühe aufkochen. Die Möhren in Scheiben und den Lauch in Ringe schneiden und 5 Minuten in der Brühe garen. Dann die Hitze herunterschalten, die Brühe soll nur noch leise sieden.',
  'Mit zwei nassen Teelöffeln kleine Klößchen abstechen und in die Brühe gleiten lassen. 10 Minuten ziehen lassen, bis sie oben schwimmen. Mit gehackter Petersilie bestreuen.'],
 'Grießklößchensuppe: Gab es die bei euch auch als Vorsuppe am Sonntag?','#grießklößchensuppe #suppe #vorsuppe #hausmannskost #omasrezepte',
 'A vintage soup tureen and a deep vintage plate with German semolina dumpling soup (Grießklößchensuppe): clear golden beef broth with many small pale yellow oval semolina dumplings, thin orange carrot slices and pale green leek rings, sprinkled with a little chopped parsley, a ladle in the tureen and a spoon beside the plate, no noodles, no meat, no eggs, no bread, no sausages.'+PZ)

# =============================== HEISSLUFTHELD (Sa 19.12.) ===============================
H(0,0,'HHKnoblauchbroetchen','Knoblauchbrötchen mit Käse aus dem Airfryer','Nur 5 Zutaten:',['KNOBLAUCHBRÖTCHEN','MIT KÄSE'],
 [Z('4 Stück','Brötchen','broetchen'),Z('60 g','Butter (weich)','butter'),Z('3 Zehen','Knoblauch','knoblauch'),Z('½ Bund','Petersilie','petersilie'),Z('100 g','Geriebener Käse','reibekaese')],['1 Prise Salz'],
 '8 Hälften','ca. 10 Minuten',
 'Knoblauchbrötchen mit Käse aus dem Airfryer: Brötchenhälften mit Knoblauch-Kräuterbutter bestrichen und mit Käse goldbraun überbacken. Außen knusprig, innen weich, mit nur 5 Zutaten und in 5 Minuten fertig. Passt zum Raclette, zur Suppe oder aufs Silvester-Buffet. Auch Brötchen vom Vortag werden so wieder richtig gut.',
 ['Die weiche Butter mit dem gepressten Knoblauch, der fein gehackten Petersilie und einer Prise Salz verrühren.',
  'Die Brötchen halbieren und die Schnittflächen mit der Knoblauchbutter bestreichen.',
  'Den Käse darauf verteilen und leicht andrücken.',
  'Die Hälften nebeneinander in den Korb legen und im Airfryer bei 180 °C 4–5 Minuten backen, bis der Käse goldbraun ist.'],
 'Knoblauchbrötchen: mit Käse überbacken oder nur mit Kräuterbutter?','#knoblauchbrot #käse #airfryer #heißluftfritteuse',
 'A wooden board with six halved bread rolls baked with garlic herb butter and a golden bubbly melted cheese crust, small green parsley flecks in the butter, crispy golden edges, one half torn open in front showing the soft white crumb and a little cheese pull, two more halves in the air fryer basket behind, not croissants, no tomatoes, no salad, no fried eggs, no dip bowls.'+PH)

# Zutatenzeilen für den 1. Kommentar, wo der Zettel eine kürzere Fassung braucht (Zeile sonst zu lang für den Block)
ZT={'KHMarzipan':['200 g Marzipan-Rohmasse','80 g Puderzucker','2 EL Backkakao'],
    'OKGriesskloesschen':['1,5 l Rinderbrühe','250 ml Milch','40 g Butter','120 g Hartweizengrieß','2 Eier','2 Möhren','1 Stange Lauch']}
for _r in R:
    if _r['key'] in ZT: assert len(ZT[_r['key']])==len(_r['zl']); _r['zt']=ZT[_r['key']]

# Vollständige Zutatenliste für den 1. Kommentar, wo die Reihenfolge des Zettels im Text unschön wäre (Guss am Ende)
ZTV={'KHGewuerz':['4 Eier','250 g Zucker','1 Pck. Vanillezucker','1 Prise Salz','200 ml Öl','250 ml Milch','400 g Mehl','1 Pck. Backpulver',
                  '3 TL Lebkuchengewürz','3 EL Backkakao','Für den Guss: 200 g Schokolade (am besten Zartbitter)']}
for _r in R:
    if _r['key'] in ZTV:
        assert len(ZTV[_r['key']])==len(_r['zl'])+len(_r['ex']); _r['ztv']=ZTV[_r['key']]
