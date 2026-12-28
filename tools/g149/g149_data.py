import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE="G149"
NUT.setdefault('camembert_light',(215,23,0.5,13)); NUT.setdefault('lebkuchen',(390,6,68,10)); NUT.setdefault('sekt',(75,0.2,1.5,0)); NUT.setdefault('raclette',(345,24,0.5,27.5))
NUT.setdefault('rinderhuefte',(115,22,0,3))
NUT.setdefault('schinkenwuerfel',(125,21,1,4))      # magere Schinkenwürfel
PIECE.setdefault('goetterspeise_beutel',(12,(40,9,0.5,0)))
NUT.setdefault('schweineschnitzel',(106,22.5,0,1.9)); NUT.setdefault('pfirsiche_dose',(55,0.5,12.5,0.1))
NUT.setdefault('nougat',(540,6,57,31)); NUT.setdefault('erdnuesse',(590,27,8,49)); NUT.setdefault('blumenkohl',(25,2,2.3,0.3)); NUT.setdefault('kasseler',(125,21,0.5,4.5)); NUT.setdefault('schupfnudeln',(165,4.5,34,1)); NUT.setdefault('pistazien',(580,20,18,46))
NUT.setdefault('karamellsosse',(300,1,68,2.5))
NUT.setdefault('banane',(90,1.1,20,0.2))
_META={}
# Bildaufträge für Z-Image (tools/hfbild/hf_bild.py): nur beschreiben, was zu sehen ist, nie „no …“
_HE=(" The food stands in the lower right part of the picture and fills only the lower half of the picture. The whole upper half of the picture shows only a plain warm beige wall with a few very soft golden light spots. The left third of the picture shows only the empty light wooden table and the plain wall. "
 "Photographed from slightly above from about one and a half meters away, light natural wooden table, warm natural daylight, shallow depth of field, professional food photography, realistic, appetizing, homemade look.")
_ZB="One single portion dessert in a small rectangular white ceramic baking dish with two small handles, the white rim is clean and intact all around. A plain teaspoon has taken one scoop out of the front corner and rests in the dish, the opening shows the layers inside: "
def _rep(mod,key,hook=None,prompt=None,datei=None,**kw):
    f=datei or f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(f'{mod}_data_rep_{key}',f); m=importlib.util.module_from_spec(sp)
    sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=list(m.ALLE.values()) if hasattr(m,'ALLE') else (m.R if hasattr(m,'R') else list(m.NEU.values()))
    if datei and hasattr(m,'NEU'): src=list(m.NEU.values())+list(src)
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]; r['ex']=list(r['ex'])
    for z in r['zutaten']: z.pop('_wahl',None)
    if hook: r['hook']=hook
    r['rep']=mod
    if prompt: r['prompt']=prompt+P_END
    r.update(kw); r.setdefault('kurz',['–','–','–'])
    for x in ('fb','n','hinweis'): r.pop(x,None)
    _META[key]={a:(getattr(m,a,{}) or {}).get(key) for a in ('NAME','MENGE','EMO')}
    for a,b in (('name','NAME'),('menge','MENGE'),('emo','EMO')):
        if r.get(a): _META[key][b]=r[a]
    return r
FORM=" seen from above at a 45 degree angle, the whole dish fully visible, standing slightly right of the center with empty table space on the left and on the right, "
_BOWL="A single portion in a small rectangular white ceramic baking dish with two small handles, seen from above at a 45 degree angle, the whole dish with both handles fully visible, standing slightly right of the center with empty table space on the left and on the right, "
_RZ=" stands in the right two thirds of the picture"
# G149 – Mi 6.1.2027 (Tag 3 im 30-Tage-Plan): 23 Rezeptbilder im 24er-Raster (dazu Mehrwert 14:00). Fotos: GPT Image.
NUT.setdefault('passierte',(24,1.4,3.5,0.2)); NUT.setdefault('vollmilch_schoko',(535,7,57,31)); NUT.setdefault('rinderhack',(130,21,0,5))
def _tile(r,alt,neu):
    for z in r['zutaten']:
        if z['tile']==alt: z['tile']=neu
NEU=dict(
 HanutaBowl=_rep('g120','HanutaBowl', hook='Knusprig und warm:', tags='#hanuta #bowl #haselnuss #nurfürdich #fitmitkev', z="hazelnut wafer bowl"),
 HaferSkyrBroetchen=dict(key='HaferSkyrBroetchen', suess=False, hook='Ganz ohne Hefe:', titel=['HAFER-SKYR-','BRÖTCHEN'], portion='pro Frühstück', anzahl=4, vs=None, fix=(375,27,None,None),
  zutaten=[Z('250 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',250),Z('300 g','Skyr','skyr','skyr',300),Z('2 Stück','Eier','eier','ei',st=2),Z('2 TL','Backpulver','backpulver','backpulver',8),Z('200 g','Körniger Frischkäse','huettenkaese','huettenkaese',200),Z('200 g','Salatgurke','salatgurke','gurke_fr',200)],
  ex=['1 TL Salz'],
  intro='Der Teig besteht aus Haferflocken, Skyr, Eiern und Backpulver, ganz ohne Hefe und ohne Gehzeit. Dazu gibt es körnigen Frischkäse und Gurke. 2 belegte Brötchen sind ein Frühstück: {k} kcal und {p} g Eiweiß!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Die Haferflocken im Mixer kurz zu grobem Mehl mahlen.','Mit Skyr, Eiern, Backpulver und Salz zu einem Teig verrühren und 5 Minuten quellen lassen.','Mit feuchten Händen 8 Brötchen formen, auf ein Blech mit Backpapier setzen und 25 Minuten backen.','Zum Frühstück 2 Brötchen aufschneiden und mit 50 g körnigem Frischkäse und Gurkenscheiben belegen.'],
  frage='Brötchen am Morgen: süß oder herzhaft belegt?', tags='#haferbrötchen #skyr #frühstück #ohnehefe #fitmitkev', name='Hafer-Skyr-Brötchen mit körnigem Frischkäse', menge='4 Frühstücke, 8 Brötchen', emo='🥒', z="oat rolls"),
 ColaKuchen=_rep('g133','ColaKuchen', hook='Kennst du den noch?', tags='#colakuchen #blechkuchen #kindheit #backen #fitmitkev', z="cola sheet cake"),
 Donuts=_rep('g131','Donuts', hook='Ganz ohne Fritteuse:', tags='#donuts #ohnefritteuse #schokolade #backen #fitmitkev', z="oven donuts"),
 Milchbroetchen=_rep('g133','Milchbroetchen', hook='Weich und fluffig:', tags='#milchbrötchen #frühstück #ohnehefe #backen #fitmitkev', z="milk rolls"),
 Schwimmbadtorte=_rep('g132','Schwimmbadtorte', hook='Mit Baiser und Mandeln:', tags='#schwimmbadtorte #himmelstorte #baiser #backen #fitmitkev', z="meringue layer cake"),
 Eiersalat=_rep('g133','Eiersalat', hook='Cremig und würzig:', tags='#eiersalat #abendbrot #brotaufstrich #ohnemayo #fitmitkev', z="egg salad"),
 FuerstPueckler=_rep('g129','FuerstPueckler', hook='Drei Sorten, eine Schnitte:', tags='#fürstpückler #schnitten #kindheit #backen #fitmitkev', z="neapolitan slices"),
 KaeseNudeln=_rep('g98','KaeseNudeln', hook='Alles in einem Topf:', tags='#schinkennudeln #onepot #nudeln #familienessen #fitmitkev', name='Schinken-Käse-Nudeln aus einem Topf', menge='4 Portionen', emo='🧀', z="ham and cheese pasta"),
 PizzaKartoffeln=_rep('g133','PizzaKartoffeln', hook='Knusprig mit viel Käse:', tags='#pizzakartoffeln #kartoffeln #ofengericht #familienessen #fitmitkev', z="pizza potatoes"),
 ApfelZimtMuffins=_rep('g131','ApfelZimtMuffins', hook='Saftig mit Apfelstücken:', tags='#apfelmuffins #apfelzimt #muffins #backen #fitmitkev', z="apple cinnamon muffins"),
 Prasselkuchen=_rep('g115','Prasselkuchen', hook='Mit dicken Butterstreuseln:', tags='#prasselkuchen #streuselkuchen #wievombäcker #ddrrezepte #fitmitkev', z="crumble sheet cake"),
 Koettbullar=dict(key='Koettbullar', suess=False, hook='Mit Rahmsoße:', titel=['KÖTTBULLAR','MIT KARTOFFELPÜREE'], portion='pro Portion', anzahl=4, vs=780,
  zutaten=[Z('450 g','Rinderhack (mager)','rinderhack','rinderhack',450),Z('700 g','Kartoffeln','kartoffeln','kartoffeln',700),Z('250 ml','Milch (1,5 %)','milch','milch',250),Z('100 g','Frischkäse light','frischkaese_light','frischkaese',100),Z('60 g','Preiselbeeren','preiselbeeren','preiselbeeren',60),Z('40 g','Semmelbrösel','semmelbroesel','semmelbroesel',40),Z('1 Stück','Ei','ei','ei',st=1),Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1)],
  ex=['300 ml Rinderbrühe','1 EL Speisestärke','1 EL Öl zum Braten','Salz, Pfeffer, Muskat, ½ TL Piment'], exnut=[(108,0,0,12),(35,0,9,0)],
  intro='Köttbullar mit Kartoffelpüree, Rahmsoße und Preiselbeeren, wie ihr sie aus dem Möbelhaus kennt. Bei mir mit magerem Hack und einer Rahmsoße aus Frischkäse statt Sahne: {k} kcal und {p} g Eiweiß pro Portion statt 780 für den Teller mit Sahnesoße!',
  schritte=['Die Kartoffeln schälen, würfeln und in Salzwasser 20 Minuten weich kochen. Abgießen, mit 200 ml Milch zerstampfen und mit Salz und Muskat würzen.','Hack mit fein gewürfelter Zwiebel, Ei, Semmelbröseln, 50 ml Milch, Piment, Salz und Pfeffer verkneten und mit feuchten Händen zu 32 kleinen Bällchen formen.','Das Öl in einer großen Pfanne erhitzen und die Bällchen rundherum 8–10 Minuten braun und durch braten. Herausnehmen.','Die Brühe in die Pfanne geben, den Frischkäse einrühren und aufkochen. Die Stärke mit 2 EL kaltem Wasser glatt rühren, dazugeben und 2 Minuten köcheln lassen. Bällchen in die Soße legen und mit Püree und Preiselbeeren servieren.'],
  frage='Köttbullar: mit Kartoffelpüree oder mit Pommes?', tags='#köttbullar #kartoffelpüree #hackbällchen #familienessen #fitmitkev', name='Köttbullar mit Kartoffelpüree', menge='4 Portionen, 32 Bällchen', emo='😋', z="swedish meatballs"),
 PfirsichMelba=dict(key='PfirsichMelba', suess=True, hook='Fruchtig und cremig:', titel=['PFIRSICH-MELBA-','SCHNITTEN'], portion='pro Schnitte', anzahl=12, vs=330,
  zutaten=[Z('480 g','Pfirsiche (Dose)','pfirsichhaelften','pfirsiche_dose',480),Z('250 g','Himbeeren (TK)','himbeeren','himbeeren',250),Z('750 g','Skyr','skyr','skyr',750),Z('3 Stück','Eier','eier','ei',st=3),Z('130 g','Erythrit oder 100 g Zucker','erythrit','erythrit',130),Z('150 g','Dinkelmehl','dinkelmehl','dinkelmehl',150),Z('8 Blatt','Gelatine','gelatine','gelatine',14),Z('2 TL','Vanilleextrakt','vanilleextrakt','vanille',8)],
  ex=['1 TL Backpulver, 1 Prise Salz'],
  intro='Pfirsich Melba kennst du als Eisbecher, hier kommt er als Schnitte vom Kuchen: lockerer Biskuit, saftige Pfirsiche, eine dicke Vanillecreme und obendrauf Himbeersoße. Die Creme ist aus Skyr statt aus Sahne: {k} kcal und {p} g Eiweiß pro Schnitte statt rund 330 für ein Stück Pfirsich-Sahne-Kuchen!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Die Eier mit 60 g Erythrit und einer Prise Salz 5 Minuten dick schaumig schlagen, Mehl und Backpulver unterheben. In einer mit Backpapier ausgelegten Form (20 × 30 cm) 15–18 Minuten backen und auskühlen lassen.','Die Pfirsiche gut abtropfen lassen (480 g sind das Gewicht ohne Saft), in Spalten schneiden und auf dem Boden verteilen.','Die Gelatine 5 Minuten in kaltem Wasser einweichen, ausdrücken und bei kleiner Hitze auflösen. Erst 3 EL Skyr einrühren, dann zügig unter den restlichen Skyr mit 60 g Erythrit und der Vanille rühren. Auf die Pfirsiche streichen und mindestens 3 Stunden kalt stellen.','Die aufgetauten Himbeeren mit 10 g Erythrit pürieren, über die Creme geben und in 12 Schnitten schneiden.'],
  frage='Pfirsich Melba: Kennt ihr den Eisbecher noch?', tags='#pfirsichmelba #schnitten #himbeeren #backen #fitmitkev', name='Pfirsich-Melba-Schnitten', menge='12 Schnitten, Form 20 × 30 cm', emo='🍑', z="peach melba slices"),
 Herrencreme=_rep('g133','Herrencreme', hook='Mit Schokostückchen:', tags='#herrencreme #dessert #vanillecreme #nachtisch #fitmitkev', name='Herrencreme in leicht', z="vanilla cream dessert"),
 KinderRiegelTorte=dict(key='KinderRiegelTorte', suess=True, hook='Ganz ohne Ofen:', titel=['KINDER-RIEGEL-','TORTE'], portion='pro Stück', anzahl=12, vs=420,
  zutaten=[Z('120 g','Butterkekse','butterkekse','butterkekse',120),Z('40 g','Butter (weich)','butter','butter',40),Z('750 g','Skyr','skyr','skyr',750),Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200),Z('80 g','Erythrit oder 60 g Zucker','erythrit','erythrit',80),Z('8 Blatt','Gelatine','gelatine','gelatine',14),Z('100 g','Vollmilchschokolade','vollmilchschokolade','vollmilch_schoko',100),Z('2 TL','Vanilleextrakt','vanilleextrakt','vanille',8)],
  ex=['3 EL Milch (1,5 %) für die Glasur'],
  intro='Schmeckt wie der Schokoriegel aus der Kindheit, nur eben als Torte: dünner Keksboden, eine dicke weiße Milchcreme und obendrauf Vollmilchschokolade. Die Creme ist aus Skyr und Frischkäse statt aus Sahne: {k} kcal und {p} g Eiweiß pro Stück statt rund 420 für eine Schokoriegel-Torte mit Sahne!',
  schritte=['Die Butterkekse fein zerbröseln, mit der geschmolzenen Butter mischen und in eine Springform (24 cm) mit Backpapier drücken.','Skyr, Frischkäse, Erythrit und Vanille glatt rühren. Die Gelatine 5 Minuten in kaltem Wasser einweichen, ausdrücken und bei kleiner Hitze auflösen. Erst 3 EL Creme einrühren, dann zügig unter die restliche Creme rühren.','Die Creme auf den Boden streichen und mindestens 4 Stunden kalt stellen.','Die Schokolade mit der Milch bei kleiner Hitze schmelzen, kurz abkühlen lassen und dünn auf der Torte verstreichen. 15 Minuten kalt stellen und in 12 Stücke schneiden.'],
  frage='Schokoriegel: Welcher war früher euer liebster?', tags='#kinderriegel #torte #ohnebacken #schokolade #fitmitkev', name='Kinder-Riegel-Torte ohne Backen', menge='12 Stücke, Springform 24 cm', emo='🍫', z="milk chocolate bar cake"),
 CrepesZimt=_rep('g127','CrepesBuch', hook='Hauchdünn und warm:', tags='#crepes #zimt #pfannkuchen #süßes #fitmitkev', z="crepes"),
 GyrosUeberbacken=dict(key='GyrosUeberbacken', suess=False, hook='Aus dem Ofen:', titel=['GYROS','ÜBERBACKEN'], portion='pro Portion', anzahl=4, vs=None, fix=(495,54,None,None),
  zutaten=[Z('600 g','Hähnchenbrust','haehnchenbrust','haehnchen',600),Z('2 Stück','Zwiebeln','zwiebel','zwiebel',st=2),Z('2 EL','Gyrosgewürz','gyrosgewuerz','gyrosgewuerz',15),Z('150 ml','Kochcreme (15 % Fett)','kochsahne','kochsahne',150),Z('100 g','Reibekäse light','reibekaese_light','reibekaese',100),Z('250 g','Skyr','skyr','skyr',250),Z('200 g','Salatgurke','salatgurke','gurke_fr',200),Z('140 g','Reis (roh)','reis','reis',140)],
  ex=['2 Zehen Knoblauch','2 TL Öl','Salz, etwas Dill (frisch, TK oder getrocknet)'],
  intro='Hähnchen-Gyros mit Zwiebeln, unter Käse überbacken. Dazu frisches Tzatziki aus Skyr und etwas Reis: {k} kcal und {p} g Eiweiß pro Portion!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Den Reis nach Packung kochen. Das Hähnchen in dünne Streifen schneiden und mit dem Gyrosgewürz mischen, die Zwiebeln in Ringe schneiden.','Das Hähnchen in einer heißen Pfanne im Öl scharf anbraten, die Zwiebeln kurz mitbraten und alles in eine Auflaufform geben.','Die Kochcreme darübergießen, mit Käse bestreuen und 15 Minuten überbacken.','Für das Tzatziki die Gurke raspeln und gut ausdrücken. Mit Skyr, gepresstem Knoblauch, Salz und Dill verrühren. Mit Gyros und Reis servieren.'],
  frage='Gyros: mit Reis oder mit Fladenbrot?', tags='#gyros #überbacken #tzatziki #abendessen #fitmitkev', name='Gyros überbacken mit Tzatziki und Reis', menge='4 Portionen', emo='🥙', z="gyros gratin"),
 TwixBowl=_rep('g133','TwixBowl', hook='Keks, Karamell, Schoko:', tags='#twix #bowl #nurfürdich #karamell #fitmitkev', z="caramel shortbread bowl"),
 Calzone=dict(key='Calzone', suess=False, hook='Außen knusprig, innen Käse:', titel=['CALZONE','OHNE HEFE'], portion='pro Calzone', anzahl=4, vs=900,
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300),Z('300 g','Skyr','skyr','skyr',300),Z('1 Päckchen','Backpulver','backpulver','backpulver',15),Z('200 g','Passierte Tomaten','passierte_tomaten','passierte',200),Z('150 g','Kochschinken','kochschinken','kochschinken',150),Z('150 g','Champignons','champignons','champignons',150),Z('120 g','Reibekäse light','reibekaese_light','reibekaese',120),Z('2 TL','Pizza-Kräuter','pizza_kraeuter','oregano',4)],
  ex=['½ TL Salz, etwas Pfeffer'],
  intro='Zusammengeklappte Pizza mit Schinken, Pilzen und geschmolzenem Käse, wie beim Italiener um die Ecke. Der Teig aus Mehl und Skyr muss nicht gehen und ist in 5 Minuten geknetet: {k} kcal und {p} g Eiweiß für eine ganze Calzone statt 900 aus der Pizzeria!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Mehl, Skyr, Backpulver und Salz zu einem glatten Teig verkneten und in 4 Stücke teilen.','Jedes Stück auf wenig Mehl zu einem Kreis von etwa 20 cm ausrollen. Die Champignons in Scheiben, den Schinken in Streifen schneiden.','Passierte Tomaten mit Pizza-Kräutern, Salz und Pfeffer verrühren und auf eine Hälfte streichen, dabei einen Rand lassen. Schinken, Champignons und Käse daraufgeben, die andere Hälfte darüberklappen und den Rand mit einer Gabel fest andrücken.','Auf ein Blech mit Backpapier legen, oben einmal einschneiden und 20–25 Minuten goldbraun backen.'],
  frage='Calzone oder normale Pizza: Was bestellt ihr?', tags='#calzone #pizza #ohnehefe #abendessen #fitmitkev', name='Calzone ohne Hefe', menge='4 Stück', emo='🍕', z="calzone"),
 Rindergulasch=_rep('g130','GulaschBuch', hook='Zart geschmort:', tags='#gulasch #spätzle #klassiker #sonntagsessen #fitmitkev', z="beef goulash"),
 FrankfurterKranz=_rep('g132','FrankfurterKranz', hook='Der große Klassiker:', tags='#frankfurterkranz #kranzkuchen #klassiker #backen #fitmitkev', z="frankfurter kranz"),
 SchokoOrange=_rep('g127','SchokoOrange', hook='Saftig und fruchtig:', tags='#schokokuchen #orange #schokolade #backen #fitmitkev', z="chocolate orange cake"),
)
for _n,_o in (('CrepesZimt','CrepesBuch'),('Rindergulasch','GulaschBuch')): NEU[_n]['key']=_n; _META[_n]=_META[_o]
def _t(k,a,b):
    r=NEU[k]; alt=r['intro']; r['intro']=alt.replace(a,b); assert r['intro']!=alt,(k,a)
_t('ColaKuchen','Wer den Fanta-Kuchen kennt, kennt auch seinen dunklen Bruder: den Cola-Kuchen vom Kindergeburtstag. Ein','Cola-Kuchen vom Blech, der dunkle Bruder vom Fanta-Kuchen: ein')
_t('Donuts','Donuts wie vom Bäcker, nur aus dem Ofen statt aus der Fritteuse: Skyr-Teig','Donuts aus dem Ofen statt aus der Fritteuse: Skyr-Teig')
_t('Eiersalat','Eiersalat fürs Frühstück an den Feiertagen, ganz ohne','Eiersalat fürs Abendbrot, ganz ohne'); _t('Eiersalat','schmeckt er morgens noch besser','schmeckt er am nächsten Tag noch besser')
_t('FuerstPueckler','Fürst Pückler wie das Eis von früher, nur als Schnitte:','Fürst Pückler, das Eis mit den drei Farben, hier als Schnitte:')
NEU['Eiersalat']['ex'].append('Dazu passt 1 Scheibe Brot (nicht mitgerechnet, rund 110 kcal)')
NEU['ApfelZimtMuffins']['frage']='Apfel und Zimt: mit Rosinen oder ohne?'
NEU['CrepesZimt'].update(titel=['ZIMT-','CRÊPES'],intro='Hauchdünne Crêpes, warm aus der Pfanne und mit Zimt bestreut. Skyr im Teig bringt Eiweiß, und zum Bestreuen reicht wenig: {k} kcal und {p} g Eiweiß pro Crêpe statt 250 für eine mit Butter und Zucker!',frage='Crêpes: mit Zimt oder mit Apfelmus?')
NEU['Rindergulasch'].update(intro='Zartes Rindergulasch mit viel Paprika und Spätzle. Mit magerem Rind und einem Klecks Skyr statt Sahne: {k} kcal und {p} g Eiweiß pro Portion statt 950 für einen Teller mit Sahnesoße!')
_t('FrankfurterKranz','Der Frankfurter Kranz wie bei Oma am Sonntag: ein lockerer','Frankfurter Kranz in leicht: ein lockerer')
_t('SchokoOrange','Schokolade und Orange: der Duft von Weihnachten in einem Kuchen. Ein saftiger','Schokolade und Orange passen einfach zusammen: ein saftiger')
_t('Herrencreme','Herrencreme durfte bei Oma an keinem Feiertag fehlen: feine','Herrencreme, der Dessert-Klassiker aus dem Münsterland, in leicht: feine'); NEU['Herrencreme']['titel']=['HERRENCREME','IN LEICHT']
_t('Prasselkuchen','Prasselkuchen vom Bäcker kennt im Osten jeder: ein','Prasselkuchen kennt im Osten jeder: ein')
for _z in NEU['CrepesZimt']['zutaten']:
    if _z['tile']=='erythrit': _z['name']='Erythrit oder 35 g Zucker'
ALLE=dict(NEU)
for _v in ALLE.values(): _v.setdefault('kurz',['–','–','–'])      # Kurzschritte zeigt nur die alte Board-Fassung mit Box
import suesse; suesse.wahl({k:v for k,v in ALLE.items() if not v.get('fix')})
import json as _j, re as _re
def _alt(mod,key):
    import glob as _g
    for f in [f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_posts.json']+sorted(_g.glob(f'/home/claude/fitmitkev-bilder/tools/{mod}/*posts*.json')):
        if not os.path.exists(f): continue
        for p in _j.load(open(f)):
            if isinstance(p,dict) and p.get('key')==key:
                m=_re.search(r'Zutaten \((.*?)\):',p.get('fc','')); z=p.get('text','').split('\n')[0]
                e=[t for t in z.split() if not _re.search(r'[0-9A-Za-zÄÖÜäöüß]',t) and t not in ('⤵️','–','-')]
                return dict(NAME=p.get('alt'),MENGE=(m.group(1).replace('Glasform','Auflaufform') if m else None),EMO=(e[0] if e else None))
    return {}
for _k,_r in ALLE.items():
    if _r.get('rep') and not all(_META.get(_k,{}).get(a) for a in ('NAME','MENGE','EMO')):
        _a=_alt(_r['rep'],_k)
        for a in ('NAME','MENGE','EMO'):
            if not _META.setdefault(_k,{}).get(a) and _a.get(a): _META[_k][a]=_a[a]
R=list(ALLE.values())
PLURAL={'Kaesebroetchen','KFKaesenudeln','OfenTacos'}
NAME={k:(_META.get(k,{}).get('NAME') or v.get('name') or k) for k,v in ALLE.items()}
EMO={k:(_META.get(k,{}).get('EMO') or v.get('emo') or '😍') for k,v in ALLE.items()}
MENGE={k:(_META.get(k,{}).get('MENGE') or v.get('menge') or '').replace('Glasform','Auflaufform') for k,v in ALLE.items()}
ORDER={}
_ob=os.path.join(_D,'order_best.json')
if os.path.exists(_ob): ORDER.update({k:v for k,v in _j.load(open(_ob)).items() if v})
for _k in NAME: ALLE[_k]['name']=NAME[_k]
for _r in ALLE.values():
    _w=[t for t in _r["tags"].split() if t!="#fitmitkev"][:4]
    if "#abnehmen" in _w: _w.remove("#abnehmen")
    _r["tags"]=" ".join(_w+["#fitmitkev"])
    assert 4<=len(_r["tags"].split())<=5, (_r["key"],_r["tags"])
for _r in ALLE.values():
    _t=(_r['intro']+' '.join(_r['schritte'])+_r['tags']+_r['hook']).lower()
    assert 'ohne zucker' not in _t, _r['key']
    assert 'zuckerfrei' not in _t and 'abnehm' not in _t and 'usa' not in _t.split() and 'gta' not in _t and 'konditor' not in _t, _r['key']
    assert 'weihnachtsmarkt' not in _t and 'advent' not in _t, _r['key']        # nach den Feiertagen nicht mehr
for _k,_r in ALLE.items():
    assert _r.get('z'),_k; _r['prompt']=_r['z']
    _w=_r['prompt'].lower(); assert 'glass' not in _w and ' no ' not in _w and 'without' not in _w,(_k,'Prompt nur positiv beschreiben')
if __name__=='__main__':
    for k,r in ALLE.items():
        m=macros4(r); t=(r['intro']+' '.join(r['schritte'])).lower()
        fl=[w for w in ('ohne zucker','zuckerfrei','kein zucker','abnehm','glasform','im glas','xylit','usa','amerika','gta','konditor','esn') if w in t]
        print(f"{k:20s} {str(m):22s} vs={r['vs']} {r['portion']:14s} n={r['anzahl']:3} tiles={len(r['zutaten'])} | {NAME[k]} | {MENGE[k]} | {EMO[k]} | hook={r['hook']} | tags={len(r['tags'].split())} {fl or ''}")
        assert len(r['zutaten'])<=8 and (r['vs'] is None or m[0]<r['vs']), k
        assert m[0]<=500, k
