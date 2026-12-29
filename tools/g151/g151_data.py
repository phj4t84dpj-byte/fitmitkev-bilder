import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE="G151"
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
# G151 – Fr 8.1.2027 (Tag 5 im 30-Tage-Plan): 23 Rezeptbilder im 24er-Raster (dazu MW42 14:00). Fotos: GPT Image.
# K10 ist das Frühstück von Tag 5 (Zimtschnecken-Overnight-Oats, Buch S. 37); Currywurst mit Pommes lief erst am Mi 30.12. als Bild und kommt frühestens Mi 13.1.
NUT.setdefault('passierte',(24,1.4,3.5,0.2)); NUT.setdefault('rinderhack',(130,21,0,5)); NUT.setdefault('gefl_fleischwurst',(210,13,1,17))
NEU=dict(
 MarmorBowl=_rep('g134','MarmorBowl', hook='Hell oder dunkel?', tags='#marmorkuchen #bowl #nurfürdich #backen #fitmitkev', z="marble cake bowl"),
 ZimtschneckenOats=_rep('g135','ZimtschneckenOats', hook='Abends rühren, morgens essen:', tags='#overnightoats #zimtschnecke #frühstück #mealprep #fitmitkev', fix=(375,29,None,None), z="cinnamon overnight oats"),
 Koernerbrot=dict(key='Koernerbrot', suess=False, hook='Ohne Hefe, ohne Kneten:', titel=['KÖRNERBROT','AUS SKYR-TEIG'], portion='pro Scheibe', anzahl=16, vs=180,
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300),Z('100 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',100),Z('500 g','Skyr','skyr','skyr',500),Z('2 Stück','Eier','eier','ei',st=2),Z('50 g','Kürbiskerne','kuerbiskerne','kuerbiskerne',50),Z('30 g','Leinsamen','leinsamen','leinsamen',30),Z('1 Päckchen','Backpulver','backpulver','backpulver',16),Z('2 TL','Salz','salz','salz',10)],
  ex=['1 Schuss Milch, falls der Teig zu fest ist'],
  intro='Ein Körnerbrot, das keine Hefe braucht und nicht gehen muss: alles in eine Schüssel, verrühren, ab in die Kastenform. Außen knusprig, innen saftig, mit Kürbiskernen und Leinsamen: {k} kcal und {p} g Eiweiß pro Scheibe statt 180 für eine dicke Scheibe Körnerbrot vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Kastenform (25 cm) mit Backpapier auslegen.','Mehl, Haferflocken, Backpulver, Salz, Leinsamen und zwei Drittel der Kürbiskerne mischen. Skyr und Eier zugeben und mit einem Löffel zu einem festen, klebrigen Teig verrühren.','In die Form füllen, glatt streichen, die restlichen Kürbiskerne darüberstreuen und leicht andrücken.','50–55 Minuten backen (Stäbchenprobe), aus der Form heben und ganz auskühlen lassen. In 16 Scheiben schneiden.'],
  frage='Frisches Brot: lieber den Anschnitt oder die Mitte?', tags='#körnerbrot #brotbacken #ohnehefe #frühstück #fitmitkev', name='Körnerbrot aus Skyr-Teig ohne Hefe', menge='16 Scheiben, Kastenform 25 cm', emo='🍞', z="seeded bread loaf"),
 PizzaSchnecken=_rep('g135','PizzaSchnecken', hook='Warm oder kalt ein Hit:', tags='#pizzaschnecken #pizza #ohnehefe #snack #fitmitkev', z="pizza rolls"),
 Apfelpfannkuchen=_rep('g128','Apfelpfannkuchen', hook='Ohne Wenden:', tags='#apfelpfannkuchen #ofenpfannkuchen #äpfel #zimt #fitmitkev', z="oven apple pancake"),
 TiramisuSkyrKuchen=_rep('g109','TiramisuSkyrKuchen', hook='Mit Kaffee und Kakao:', tags='#tiramisu #skyrkuchen #kaffee #backen #fitmitkev', name='Tiramisu-Skyr-Kuchen', menge='8 Stücke, Springform 20 cm', emo='☕', z="tiramisu cheesecake"),
 Churros=_rep('g128','Churros', hook='Wie von der Kirmes:', tags='#churros #kirmes #ohnefritteuse #backen #fitmitkev', z="churros"),
 YoguretteBowl=_rep('g135','YoguretteBowl', hook='Erdbeer trifft Schoko:', tags='#yogurette #bowl #erdbeeren #nurfürdich #fitmitkev', z="strawberry chocolate bowl"),
 Maultaschen=_rep('g131','Maultaschen', hook='Nur 5 Minuten Arbeit:', tags='#maultaschen #auflauf #überbacken #familienessen #fitmitkev', z="swabian dumpling casserole"),
 SchaschlikAuflauf=dict(key='SchaschlikAuflauf', suess=False, hook='Wie von der Bude:', titel=['SCHASCHLIK-','AUFLAUF'], portion='pro Portion', anzahl=4, vs=900,
  zutaten=[Z('500 g','Schweinefilet','schweinefilet','schweinefilet',500),Z('800 g','Kartoffeln','kartoffeln','kartoffeln',800),Z('2 Stück','Rote Paprika','rote_paprika','paprika_st',st=2),Z('2 Stück','Zwiebeln','zwiebeln','zwiebel',st=2),Z('500 g','Passierte Tomaten','passierte_tomaten','passierte',500),Z('2 EL','Tomatenmark','tomatenmark','tomatenmark',30),Z('1 EL','Currypulver','currypulver','curry',8),Z('80 g','Reibekäse light','reibekaese_light','reibekaese',80)],
  ex=['1 EL Öl, 1 EL Honig, 2 EL Essig','Salz, Pfeffer, 1 EL Paprikapulver'], exnut=[(90,0,0,10),(45,0,11,0)],
  intro='Schaschlik von der Bude, nur ohne Spieße und gleich mit Beilage: Fleisch, Paprika, Zwiebeln und Kartoffeln garen zusammen in der würzigen Soße, obendrauf eine Schicht Käse. {k} kcal und {p} g Eiweiß pro Portion statt 900 für Schaschlik mit Pommes!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Kartoffeln in 2 cm große Würfel schneiden und 8 Minuten in Salzwasser vorkochen.','Filet, Paprika und Zwiebeln in Stücke schneiden. Das Fleisch im Öl 3 Minuten scharf anbraten, mit Salz und Pfeffer würzen und herausnehmen.','Zwiebeln und Paprika in der Pfanne 4 Minuten braten. Tomatenmark, Curry- und Paprikapulver kurz mitrösten, dann passierte Tomaten, Essig, Honig und 100 ml Wasser einrühren.','Alles mit den Kartoffeln in eine Auflaufform (20 × 30 cm) geben, mit Käse bestreuen und 20–25 Minuten überbacken.'],
  frage='Schaschlik: am Spieß oder aus der Form?', tags='#schaschlik #auflauf #imbiss #abendessen #fitmitkev', name='Schaschlik-Auflauf', menge='4 Portionen, Auflaufform 20 × 30 cm', emo='🍢', z="shashlik casserole"),
 Kaiserschmarrn=_rep('g125','Kaiserschmarrn', hook='Wie auf der Hütte:', tags='#kaiserschmarrn #apfelmus #mehlspeise #süßeshauptgericht #fitmitkev', z="kaiserschmarrn"),
 StracciatellaCreme=dict(key='StracciatellaCreme', suess=True, hook='In 5 Minuten gerührt:', titel=['STRACCIATELLA-','CREME'], portion='pro Schälchen', anzahl=4, vs=350,
  zutaten=[Z('500 g','Skyr','skyr','skyr',500),Z('150 g','Schmand light','schmand_light','schmand_light',150),Z('40 g','Zartbitterschokolade','zartbitterschokolade','schokolade',40),Z('40 g','Erythrit oder 30 g Zucker','erythrit','erythrit',40),Z('2 TL','Vanilleextrakt','vanilleextrakt','vanille',8)],
  ex=['1 Prise Salz'],
  intro='Schmeckt wie die Kugel Stracciatella aus der Eisdiele, nur als cremiger Nachtisch zum Löffeln: Skyr und Schmand light glatt gerührt, dazu Vanille und viele feine Schokoraspeln. Fünf Zutaten, fünf Minuten: {k} kcal und {p} g Eiweiß pro Schälchen statt 350 für die Creme mit Sahne und Mascarpone!',
  schritte=['Skyr, Schmand, Erythrit, Vanille und eine Prise Salz mit dem Schneebesen 1 Minute glatt und cremig rühren.','Die Schokolade fein hacken oder grob raspeln. Einen Esslöffel davon zur Seite legen.','Den Rest unter die Creme heben, auf 4 Schälchen verteilen und die übrigen Schokoraspeln darüberstreuen.','Sofort löffeln oder 30 Minuten kalt stellen, dann wird die Creme noch fester.'],
  frage='In der Eisdiele: Stracciatella, Schoko oder Vanille?', tags='#stracciatella #nachtisch #ohnebacken #dessert #fitmitkev', name='Stracciatella-Creme aus 5 Zutaten', menge='4 Schälchen', emo='🍨', z="stracciatella cream"),
 OmasNudelsalat=dict(key='OmasNudelsalat', suess=False, hook='Von jedem Geburtstag:', titel=['OMAS NUDELSALAT','IN LEICHT'], portion='pro Portion', anzahl=6, vs=650,
  zutaten=[Z('300 g','Nudeln','spirelli','nudeln',300),Z('250 g','Geflügel-Fleischwurst','gefluegel_fleischwurst','gefl_fleischwurst',250),Z('3 Stück','Eier','eier','ei',st=3),Z('150 g','Erbsen (TK)','erbsen','erbsen',150),Z('4 Stück','Gewürzgurken','gewuerzgurken','gurken',120),Z('250 g','Skyr','skyr','skyr',250),Z('1 EL','Senf','senf','senf',15),Z('½ Bund','Schnittlauch','schnittlauch','schnittlauch',10)],
  ex=['100 ml Gurkenwasser aus dem Glas','Salz, Pfeffer, 1 Prise Curry'],
  intro='Omas Nudelsalat in leicht: mit Fleischwurst, Ei, Erbsen und Gurken, so wie er auf jedem Geburtstag stand. Die Soße kommt aus Skyr, Senf und einem Schuss Gurkenwasser statt aus einem ganzen Becher Mayonnaise. Am nächsten Tag schmeckt er noch besser: {k} kcal und {p} g Eiweiß pro Portion statt 650!',
  schritte=['Die Nudeln in Salzwasser bissfest kochen, in der letzten Minute die Erbsen mitkochen. Abgießen, kalt abspülen und gut abtropfen lassen. Die Eier 9 Minuten hart kochen.','Skyr, Senf, Gurkenwasser, Salz, Pfeffer und eine Prise Curry glatt rühren.','Fleischwurst und Gurken würfeln, die Eier in Achtel schneiden, den Schnittlauch in Röllchen.','Alles mit der Soße mischen und mindestens 1 Stunde ziehen lassen. Vor dem Essen abschmecken und bei Bedarf noch einen Schuss Gurkenwasser zugeben.'],
  frage='Nudelsalat: mit Fleischwurst oder mit Würstchen?', tags='#nudelsalat #omasrezepte #partysalat #einfacherezepte #fitmitkev', name='Omas Nudelsalat in leicht', menge='6 Portionen', emo='🥗', z="german pasta salad"),
 SchokoCrossies=dict(key='SchokoCrossies', suess=True, hook='Ohne Backen:', titel=['SCHOKO-CROSSIES','AUS 4 ZUTATEN'], portion='pro Stück', anzahl=20, vs=75,
  zutaten=[Z('80 g','Cornflakes','cornflakes','cornflakes',80),Z('100 g','Zartbitterschokolade','zartbitterschokolade','schokolade',100),Z('20 g','Mandelblättchen','mandelblaettchen','mandelblaettchen',20),Z('15 g','Kokosraspel','kokosraspel','kokosraspel',15)],
  ex=['1 Prise Salz'],
  intro='Schoko-Crossies selbst gemacht: nur 4 Zutaten, der Ofen bleibt aus, und nach einer halben Stunde im Kühlschrank sind sie fest. Knusprig, schokoladig und genau die richtige Größe für den Kaffee: {k} kcal pro Stück statt 75 für einen aus der Packung!',
  schritte=['Mandelblättchen und Kokosraspel in einer Pfanne ohne Fett goldbraun rösten und abkühlen lassen.','Die Schokolade über dem Wasserbad schmelzen und eine Prise Salz einrühren. Cornflakes, Mandeln und Kokos in eine Schüssel geben, die Schokolade darübergießen und vorsichtig mischen, bis alles überzogen ist.','Mit zwei Teelöffeln 20 kleine Häufchen auf Backpapier setzen und im Kühlschrank 30 Minuten fest werden lassen.'],
  frage='Crossies: mit Vollmilch oder mit Zartbitter?', tags='#schokocrossies #ohnebacken #schokolade #naschen #fitmitkev', name='Schoko-Crossies aus 4 Zutaten', menge='20 Stück', emo='🍫', z="chocolate cornflake clusters"),
 ApfelkuchenBlech=_rep('g125','ApfelkuchenBlech', hook='Ein Blech für alle:', tags='#apfelkuchen #blechkuchen #äpfel #backen #fitmitkev', z="sunken apple sheet cake"),
 KirschStreusel=dict(key='KirschStreusel', suess=True, hook='Außen knusprig, innen saftig:', titel=['KIRSCH-','STREUSELKUCHEN'], portion='pro Stück', anzahl=20, vs=320,
  zutaten=[Z('370 g','Dinkelmehl (Boden und Streusel)','dinkelmehl','dinkelmehl',370),Z('150 g','Skyr','skyr','skyr',150),Z('1 Stück','Ei','ei','ei',st=1),Z('120 g','Erythrit oder 90 g Zucker','erythrit','erythrit',120),Z('700 g','Sauerkirschen (abgetropft)','sauerkirschen','sauerkirschen',700),Z('40 g','Speisestärke','speisestaerke','speisestaerke',40),Z('60 g','Butter (kalt)','butter','butter',60),Z('1 TL','Zimt','zimt','zimt',3)],
  ex=['300 ml Kirschsaft aus dem Glas','40 ml neutrales Öl, 1 Päckchen Backpulver, 1 Prise Salz'], exnut=[(135,0,33,0),(330,0,0,37),(15,0,4,0)],
  intro='Kirsch-Streuselkuchen vom Blech: ein dünner Boden, darauf eine dicke Schicht saftiger Kirschen und obendrauf knusprige Zimtstreusel. Mit Skyr im Teig und nur 60 g Butter für das ganze Blech: {k} kcal pro Stück statt 320 vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech (30 × 40 cm) mit Backpapier auslegen. Die Kirschen abtropfen lassen und 300 ml Saft auffangen.','Die Stärke mit 5 EL Saft und 20 g Erythrit glatt rühren. Den übrigen Saft aufkochen, die Stärke einrühren, 1 Minute köcheln und die Kirschen unterheben.','250 g Mehl, Backpulver, 50 g Erythrit und Salz mischen. Skyr, Ei und Öl zugeben, zu einem glatten Teig kneten und auf dem Blech ausrollen. Die Kirschen darauf verteilen.','120 g Mehl, 50 g Erythrit, Zimt und die kalte Butter zu Streuseln reiben und darüberstreuen. 35–40 Minuten goldbraun backen, auskühlen lassen und in 20 Stücke schneiden.'],
  frage='Streuselkuchen: mit Kirschen oder mit Äpfeln?', tags='#streuselkuchen #kirschkuchen #blechkuchen #backen #fitmitkev', name='Kirsch-Streuselkuchen vom Blech', menge='20 Stücke, Backblech 30 × 40 cm', emo='🍒', z="cherry streusel sheet cake"),
 GriessBowl=_rep('g135','GriessBowl', hook='Warm vom Herd:', tags='#grießbrei #kirschen #bowl #nurfürdich #fitmitkev', menge='1 Bowl', z="semolina bowl"),
 HotDogs=dict(key='HotDogs', suess=False, hook='Wie vom Imbiss:', titel=['HOT DOGS','OHNE HEFE'], portion='pro Hot Dog', anzahl=6, vs=420,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250),Z('250 g','Skyr','skyr','skyr',250),Z('6 Stück','Geflügel-Wiener','gefluegel_wiener','gefl_wiener',300),Z('3 Stück','Gewürzgurken','gewuerzgurken','gurken',90),Z('2 Stück','Zwiebeln','zwiebeln','zwiebel',st=2),Z('2 EL','Senf','senf','senf',30),Z('2 EL','Ketchup','ketchup','ketchup',40),Z('1 Päckchen','Backpulver','backpulver','backpulver',16)],
  ex=['1 EL Öl, 1 EL Milch zum Bestreichen','1 TL Salz'], exnut=[(90,0,0,10)],
  intro='Hot Dogs mit selbst gebackenen Brötchen, und die sind in 30 Minuten fertig: Der Skyr-Teig braucht keine Hefe und muss nicht gehen. Dazu Geflügel-Wiener, Gurken, knusprig gebratene Zwiebeln, Senf und Ketchup: {k} kcal und {p} g Eiweiß pro Hot Dog statt 420 vom Imbiss!',
  schritte=['Den Ofen auf 190 °C Ober-/Unterhitze vorheizen. Mehl, Backpulver und Salz mischen, den Skyr zugeben und zu einem glatten Teig kneten.','6 längliche Brötchen formen, auf ein Blech mit Backpapier setzen, mit Milch bestreichen und 18–20 Minuten goldbraun backen.','Die Zwiebeln in feine Ringe schneiden und im Öl 8–10 Minuten knusprig braun braten. Die Würstchen in heißem Wasser 8 Minuten ziehen lassen, die Gurken in Scheiben schneiden.','Die Brötchen längs einschneiden, mit Würstchen, Gurken und Zwiebeln füllen und Senf und Ketchup darübergeben.'],
  frage='Hot Dog: mit Senf, mit Ketchup oder mit beidem?', tags='#hotdog #imbiss #ohnehefe #wochenende #fitmitkev', name='Hot Dogs mit Brötchen ohne Hefe', menge='6 Stück', emo='🌭', z="hot dogs"),
 HackPfannkuchen=_rep('g132','HackPfannkuchen', hook='Gerollt und überbacken:', tags='#pfannkuchen #hackfleisch #überbacken #abendessen #fitmitkev', z="stuffed pancakes"),
 HackNudeln=_rep('g129','HackNudeln', hook='Eine Pfanne, 20 Minuten:', tags='#gebratenenudeln #asiaimbiss #hackfleisch #pfannengericht #fitmitkev', z="fried noodles with mince"),
 ZuericherGeschnetzeltes=dict(key='ZuericherGeschnetzeltes', suess=False, hook='Cremig ohne Sahne:', titel=['ZÜRICHER','GESCHNETZELTES'], portion='pro Portion', anzahl=4, vs=750, fix=(440,47,None,None),
  zutaten=[Z('600 g','Hähnchenbrust','haehnchenbrust','haehnchen',600),Z('300 g','Champignons','champignons','champignons',300),Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1),Z('200 g','Skyr','skyr','skyr',200),Z('150 ml','Gemüsebrühe','gemuesebruehe','bruehe',150),Z('1 EL','Speisestärke','speisestaerke','speisestaerke',10),Z('½ Bund','Petersilie','petersilie','petersilie',10),Z('240 g','Reis (roh)','reis','reis',240)],
  ex=['1 TL Öl','Salz, Pfeffer'],
  intro='Züricher Geschnetzeltes mit Hähnchen statt Kalb und Skyr statt Sahne: Die Soße mit den Champignons wird trotzdem richtig cremig, dazu gibt es Reis. In 25 Minuten auf dem Tisch: {k} kcal und {p} g Eiweiß pro Portion statt 750 mit Sahne und Rösti!',
  schritte=['Den Reis nach Packung kochen.','Das Hähnchen in Streifen schneiden, in einer heißen Pfanne mit dem Öl anbraten und herausnehmen. Champignons und Zwiebel in der Pfanne anbraten.','Die Brühe angießen, die Stärke in 2 EL kaltem Wasser anrühren und einrühren. Das Hähnchen zurück in die Pfanne geben und kurz köcheln.','Die Pfanne vom Herd nehmen, den Skyr unterrühren, mit Salz und Pfeffer abschmecken und mit Petersilie servieren.'],
  frage='Geschnetzeltes: mit Reis, Nudeln oder Rösti?', tags='#geschnetzeltes #hähnchen #champignons #abendessen #fitmitkev', name='Züricher Geschnetzeltes in leicht', menge='4 Portionen', emo='🍄', z="chicken mushroom ragout"),
 MandarinStreusel=_rep('g112','MandarinStreusel', hook='Mit cremigem Pudding:', tags='#puddingkuchen #mandarinen #blechkuchen #backen #fitmitkev', name='Mandarinen-Pudding-Streuselkuchen vom Blech', menge='20 Stücke, Backblech 30 × 40 cm', emo='🍊', z="mandarin pudding streusel cake"),
 SchokoKnusper=_rep('g118','SchokoKnusper', hook='Bei jedem Bissen knackt es:', tags='#schokokuchen #cornflakes #nougat #backen #fitmitkev', z="chocolate crunch cake"),
)
def _t(k,a,b):
    r=NEU[k]; alt=r['intro']; r['intro']=alt.replace(a,b); assert r['intro']!=alt,(k,a)
for _z in NEU['ZimtschneckenOats']['zutaten']:
    if _z['tile']=='erythrit': _z['name']='Erythrit oder 16 g Zucker'
NEU['ZimtschneckenOats'].update(menge='2 Portionen, 2 kleine Schüsseln', name='Zimtschnecken-Overnight-Oats', emo='🥰', frage='Frühstück: morgens frisch oder abends vorbereitet?',
  intro='Schmeckt wie eine Zimtschnecke, ist aber ein Frühstück, das lange satt macht: Haferflocken, Skyr und Zimt ziehen über Nacht im Kühlschrank durch, morgens kommt nur noch ein Klecks Frischkäse-Creme obendrauf. {k} kcal und {p} g Eiweiß pro Portion statt 450 für eine Zimtschnecke mit Guss vom Bäcker!')
_t('MarmorBowl','Marmorkuchen wie bei Oma, nur als warme Bowl für dich allein:','Marmorkuchen in leicht, als warme Bowl für dich allein:')
_t('PizzaSchnecken','Nach dem großen Festessen will abends niemand mehr lange kochen: Teig','Freitagabend, und keiner will mehr lange kochen: Teig')
_t('TiramisuSkyrKuchen','die Tiramisu-Torte vom Konditor','ein Stück Tiramisu-Torte aus dem Café')
_t('ApfelkuchenBlech','Versunkener Apfelkuchen wie bei Oma, gleich für das ganze Blech:','Versunkener Apfelkuchen, gleich für das ganze Blech:')
_t('HackPfannkuchen','Gefüllte Pfannkuchen wie bei Oma: dünne','Gefüllte Pfannkuchen in leicht: dünne')
_t('MandarinStreusel','Pudding-Streuselkuchen wie bei Oma, mit saftigen Mandarinen:','Pudding-Streuselkuchen mit saftigen Mandarinen:')
_t('YoguretteBowl','Die Yogurette kommt aus Omas Naschschublade, die Bowl aus deinem Ofen:','Die Yogurette zum Löffeln, frisch aus deinem Ofen:')
_t('GriessBowl','Draußen kalt, drinnen Grießbrei:','Draußen kalt, drinnen warmer Grießbrei:')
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
