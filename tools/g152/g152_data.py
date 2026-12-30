import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE="G152"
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
# G152 – Sa 9.1.2027 (Tag 6 im 30-Tage-Plan): 23 Rezeptbilder im 24er-Raster (dazu M3 14:00). Fotos: GPT Image.
# K11 ist das Abendessen von Tag 6 (Kürbis-Hähnchen-Blech, Buch S. 79–81).
NUT.setdefault('passierte',(24,1.4,3.5,0.2)); NUT.setdefault('rinderhack',(130,21,0,5)); NUT.setdefault('vollkornbrot',(215,7,40,1.5)); NUT.setdefault('kuerbis',(26,1,4.6,0.1))
NEU=dict(
 BienenstichBowl=_rep('g126','BienenstichBowl', hook='Mandelkruste zum Löffeln:', tags='#bienenstich #bowl #nurfürdich #backen #fitmitkev', z="bee sting cake bowl"),
 Zimtschnecken=_rep('g125','Zimtschnecken', hook='Ohne Hefe, ohne Warten:', tags='#zimtschnecken #ohnehefe #zimt #backen #fitmitkev', z="cinnamon rolls"),
 KaeseSchinkenWaffeln=_rep('g136','KaeseSchinkenWaffeln', hook='Herzhaft zum Frühstück:', tags='#waffeln #herzhaft #frühstück #brunch #fitmitkev', z="savory waffles"),
 Schneekuchen=_rep('g135','Schneekuchen', hook='Weiß wie frischer Schnee:', tags='#schneekuchen #kokoskuchen #blechkuchen #backen #fitmitkev', emo='❄️', frage='Kokos im Kuchen: Liebe oder lieber ohne?', z="coconut snow sheet cake"),
 BlaubeerMuffins=dict(key='BlaubeerMuffins', suess=True, hook='Wie aus dem Café:', titel=['BLAUBEER-','MUFFINS'], portion='pro Stück', anzahl=12, vs=380,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250),Z('200 g','Skyr','skyr','skyr',200),Z('200 g','Blaubeeren (TK)','blaubeeren','blaubeeren',200),Z('2 Stück','Eier','eier','ei',st=2),Z('100 ml','Milch (1,5 %)','milch','milch',100),Z('80 g','Erythrit oder 60 g Zucker','erythrit','erythrit',80),Z('50 ml','Neutrales Öl','oel','oel',45),Z('1 Päckchen','Backpulver','backpulver','backpulver',16)],
  ex=['1 TL Vanilleextrakt, 1 Prise Salz'],
  intro='Blaubeer-Muffins wie aus dem Café: oben goldbraun und leicht knusprig, innen locker, und in jedem Bissen steckt eine saftige Beere. Der Teig ist in zehn Minuten gerührt, Skyr macht ihn saftig: {k} kcal und {p} g Eiweiß pro Muffin statt 380 für den großen aus dem Café!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Muffinblech mit 12 Papierförmchen auslegen.','Eier, Erythrit, Öl und Vanille 2 Minuten schaumig rühren, dann Skyr und Milch unterrühren.','Mehl, Backpulver und Salz mischen und nur kurz unterheben. Die gefrorenen Blaubeeren mit 1 TL Mehl bestäuben und vorsichtig unterziehen, dann sinken sie nicht ab.','Auf die Förmchen verteilen, 22–25 Minuten goldbraun backen und auf einem Gitter abkühlen lassen.'],
  frage='Muffins: mit Blaubeeren oder mit Schokostückchen?', tags='#blaubeermuffins #muffins #backen #kaffeeklatsch #fitmitkev', name='Blaubeer-Muffins', menge='12 Stück, Muffinblech', emo='🫐', z="blueberry muffins"),
 Zupfkuchen=_rep('g114','Zupfkuchen', hook='Zwei Kuchen in einem:', tags='#zupfkuchen #käsekuchen #schokolade #backen #fitmitkev', z="russian zupfkuchen"),
 Quarktaschen=dict(key='Quarktaschen', suess=True, hook='Wie vom Bäcker:', titel=['QUARKTASCHEN','OHNE HEFE'], portion='pro Stück', anzahl=8, vs=380,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250),Z('400 g','Magerquark','magerquark','quark',400),Z('1 Stück','Ei','ei','ei',st=1),Z('4 EL','Milch (1,5 %)','milch','milch',60),Z('80 g','Erythrit oder 60 g Zucker','erythrit','erythrit',80),Z('40 ml','Neutrales Öl','oel','oel',36),Z('½ Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',19),Z('2 TL','Backpulver','backpulver','backpulver',8)],
  ex=['1 TL Vanilleextrakt, 1 Prise Salz'],
  intro='Quarktaschen wie aus der Bäckerei, nur ohne Hefe und ohne Gehzeit: ein weicher Teig aus Quark und wenig Öl, in der Mitte eine cremige Vanille-Quark-Füllung. Lauwarm schmecken sie am besten: {k} kcal und {p} g Eiweiß pro Stück statt 380 für eine Quarktasche aus Plunderteig!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Mehl, Backpulver, 40 g Erythrit und Salz mischen. 150 g Quark, Öl und 3 EL Milch zugeben und zu einem glatten Teig kneten.','Das Ei trennen. 250 g Quark, Puddingpulver, 40 g Erythrit, Vanille und das Eiweiß glatt rühren.','Den Teig zu einem Rechteck (24 × 48 cm) ausrollen und in 8 Quadrate schneiden. In die Mitte je einen gehäuften Esslöffel Füllung geben und die vier Ecken zur Mitte klappen.','Auf ein Blech mit Backpapier setzen. Das Eigelb mit 1 EL Milch verrühren, den Teig damit bestreichen und 18–20 Minuten goldbraun backen.'],
  frage='Beim Bäcker: Quarktasche oder Puddingteilchen?', tags='#quarktaschen #ohnehefe #bäckerei #backen #fitmitkev', name='Quarktaschen ohne Hefe', menge='8 Stück, Backblech', emo='🥐', z="quark pastries"),
 KalterHundBowl=_rep('g125','KalterHundBowl', hook='Der Ofen bleibt aus:', tags='#kalterhund #bowl #ohnebacken #nurfürdich #fitmitkev', frage='Kalter Hund, Kalte Schnauze oder Kekskuchen: Wie heißt er bei euch?', z="biscuit chocolate bowl"),
 KartoffelHackAuflauf=_rep('g131','KartoffelHackAuflauf', hook='Eine Form für alle:', tags='#auflauf #kartoffelauflauf #hackfleisch #familienessen #fitmitkev', z="potato mince casserole"),
 PizzaSchnitzel=dict(key='PizzaSchnitzel', suess=False, hook='Knusprig ohne Fritteuse:', titel=['PIZZA-SCHNITZEL','AUS DEM OFEN'], portion='pro Stück', anzahl=4, vs=750,
  zutaten=[Z('4 Stück','Schweineschnitzel (500 g)','schweineschnitzel','schweineschnitzel',500),Z('60 g','Cornflakes (ungesüßt)','cornflakes','cornflakes',60),Z('1 Stück','Ei','ei','ei',st=1),Z('40 g','Dinkelmehl','dinkelmehl','dinkelmehl',40),Z('200 g','Passierte Tomaten','passierte_tomaten','passierte',200),Z('125 g','Mozzarella light','mozzarella_light','mozzarella',125),Z('60 g','Salami (fettarm)','salami','salami',60),Z('2 TL','Oregano','oregano','oregano',4)],
  ex=['1 EL Öl','Salz, Pfeffer, 1 TL Paprikapulver'], exnut=[(90,0,0,10)],
  intro='Schnitzel oder Pizza? Hier gibt es beides auf einem Teller: dünne Schnitzel mit Knusperhülle aus Cornflakes, im Ofen gebacken, obendrauf Tomatensoße, Salami und zerlaufener Mozzarella. {k} kcal und {p} g Eiweiß pro Schnitzel statt 750 aus der Fritteuse mit viel Käse!',
  schritte=['Den Ofen auf 200 °C Umluft vorheizen und ein Blech mit Backpapier auslegen. Die Schnitzel flach klopfen und mit Salz, Pfeffer und Paprikapulver würzen.','Die Cornflakes grob zerdrücken. Die Schnitzel erst in Mehl, dann in verquirltem Ei und zuletzt in den Cornflakes wenden. Auf das Blech legen, mit dem Öl beträufeln und 12 Minuten backen, nach der Hälfte wenden.','Die passierten Tomaten mit Oregano, Salz und Pfeffer verrühren und in die Mitte der Schnitzel streichen, der Rand bleibt frei und knusprig.','Mit Salami und zerzupftem Mozzarella belegen und noch 6–8 Minuten backen, bis der Käse zerlaufen ist.'],
  frage='Schnitzel: am liebsten pur, mit Soße oder als Pizza?', tags='#schnitzel #pizza #ofengericht #abendessen #fitmitkev', name='Pizza-Schnitzel aus dem Ofen', menge='4 Stück, Backblech', emo='🍕', z="pizza schnitzel"),
 Reisauflauf=dict(key='Reisauflauf', suess=True, hook='Süßes Mittagessen:', titel=['REISAUFLAUF','MIT APRIKOSEN'], portion='pro Portion', anzahl=4, vs=620,
  zutaten=[Z('160 g','Milchreis (roh)','milchreis','reis',160),Z('700 ml','Milch (1,5 %)','milch','milch',700),Z('250 g','Magerquark','magerquark','quark',250),Z('3 Stück','Eier','eier','ei',st=3),Z('250 g','Aprikosen (Dose)','aprikosenhaelften','aprikosen_dose',250),Z('60 g','Erythrit oder 45 g Zucker','erythrit','erythrit',60),Z('20 g','Mandelblättchen','mandelblaettchen','mandelblaettchen',20),Z('2 TL','Vanilleextrakt','vanilleextrakt','vanille',8)],
  ex=['1 Prise Salz, etwas Zimt'],
  intro='Reisauflauf war das süße Mittagessen, bei dem am Tisch plötzlich alle Zeit hatten: cremiger Milchreis, mit Eischnee locker gemacht und goldbraun überbacken, dazwischen saftige Aprikosen. {k} kcal und {p} g Eiweiß pro Portion statt 620 mit Sahne und Butter!',
  schritte=['Milch, Reis und eine Prise Salz aufkochen und bei kleiner Hitze 25 Minuten quellen lassen, dabei öfter umrühren. 10 Minuten abkühlen lassen.','Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Die Eier trennen. Quark, Eigelb, Vanille und 40 g Erythrit unter den Reis rühren.','Das Eiweiß mit 20 g Erythrit steif schlagen und vorsichtig unterheben. In eine gefettete Auflaufform (20 × 30 cm) füllen.','Die abgetropften Aprikosen mit der Wölbung nach oben hineindrücken, mit Mandelblättchen bestreuen und 35 Minuten goldbraun backen. Mit etwas Zimt servieren.'],
  frage='Süßes als Hauptgericht: ja bitte oder geht gar nicht?', tags='#reisauflauf #milchreis #süßeshauptgericht #aprikosen #fitmitkev', name='Reisauflauf mit Aprikosen', menge='4 Portionen, Auflaufform 20 × 30 cm', emo='🍑', z="sweet rice casserole"),
 Himbeertraum=_rep('g134','Himbeertraum', hook='In 10 Minuten geschichtet:', tags='#himbeertraum #dessert #ohnebacken #himbeeren #fitmitkev', frage='Nachtisch: lieber fruchtig oder schokoladig?', z="raspberry cream dessert"),
 Kartoffelsalat=_rep('g132','Kartoffelsalat', hook='Cremig ohne Mayo:', tags='#kartoffelsalat #würstchen #ohnemayo #familienessen #fitmitkev', emo='🥔', z="potato salad with sausages"),
 BountyRiegel=dict(key='BountyRiegel', suess=True, hook='Der Ofen bleibt aus:', titel=['BOUNTY-RIEGEL','OHNE BACKEN'], portion='pro Riegel', anzahl=14, vs=140,
  zutaten=[Z('120 g','Kokosraspel','kokosraspel','kokosraspel',120),Z('100 g','Frischkäse light','frischkaese_light','frischkaese',100),Z('60 ml','Kokosmilch light','kokosmilch_light','kokosmilch',60),Z('40 g','Puder-Erythrit oder Puderzucker','erythrit','erythrit',40),Z('100 g','Zartbitterschokolade','zartbitterschokolade','schokolade',100)],
  ex=['1 Prise Salz'],
  intro='Außen knackige Schokolade, innen saftiges Kokos: Bounty-Riegel kannst du mit nur 5 Zutaten selbst machen, ganz ohne Backen. Im Kühlschrank halten sie eine Woche, und einer reicht zum Kaffee: {k} kcal pro Riegel statt 140 für einen gekauften!',
  schritte=['Kokosraspel, Frischkäse, Kokosmilch, Puder-Erythrit und eine Prise Salz verrühren und 10 Minuten quellen lassen.','Mit feuchten Händen 14 kleine Riegel formen, auf Backpapier setzen und 30 Minuten ins Gefrierfach stellen.','Die Schokolade über dem Wasserbad schmelzen. Die kalten Riegel mit zwei Gabeln eintauchen, abtropfen lassen und zurück auf das Backpapier legen.','Im Kühlschrank fest werden lassen, das dauert nur etwa 15 Minuten.'],
  frage='Bounty: Liebe oder bleibt das bei euch immer übrig?', tags='#bounty #kokos #ohnebacken #naschen #fitmitkev', name='Bounty-Riegel ohne Backen aus 5 Zutaten', menge='14 kleine Riegel', emo='🥥', z="coconut chocolate bars"),
 Mandelkuchen=_rep('g135','Mandelkuchen', hook='Saftig bis zum letzten Stück:', tags='#mandelkuchen #ohnemehl #saftigerkuchen #backen #fitmitkev', z="almond cake"),
 PuddingStreusel=_rep('g134','PuddingStreusel', hook='Mit dicker Puddingschicht:', tags='#streuselkuchen #puddingkuchen #blechkuchen #backen #fitmitkev', z="custard streusel cake"),
 SnickersBowl=_rep('g123','SnickersBowl', hook='Süß und salzig:', tags='#snickers #bowl #erdnuss #nurfürdich #fitmitkev', z="peanut chocolate bowl"),
 ToastHawaiiAuflauf=_rep('g133','ToastHawaiiAuflauf', hook='Kindheit aus dem Ofen:', tags='#toasthawaii #auflauf #kindheit #familienessen #fitmitkev', z="toast hawaii casserole"),
 KaeseLauchNudeln=dict(key='KaeseLauchNudeln', suess=False, hook='Eine Pfanne, 25 Minuten:', titel=['KÄSE-LAUCH-','NUDELN MIT HACK'], portion='pro Portion', anzahl=4, vs=850,
  zutaten=[Z('240 g','Nudeln','nudeln','nudeln',240),Z('400 g','Rinderhack (mager)','rinderhack','rinderhack',400),Z('2 Stangen','Lauch','lauch','lauch',400),Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1),Z('150 g','Frischkäse light','frischkaese_light','frischkaese',150),Z('300 ml','Gemüsebrühe','gemuesebruehe','bruehe',300),Z('40 g','Reibekäse light','reibekaese_light','reibekaese',40)],
  ex=['Salz, Pfeffer, 1 Prise Muskat'],
  intro='Alle kennen die Käse-Lauch-Suppe von der Party. Mit Nudeln wird daraus ein schnelles Abendessen: würziges Hack, weicher Lauch und eine cremige Käsesoße, die an jeder Nudel hängen bleibt. {k} kcal und {p} g Eiweiß pro Portion statt 850 mit Schmelzkäse und Sahne!',
  schritte=['Die Nudeln in Salzwasser bissfest kochen und abgießen, dabei eine Tasse Nudelwasser auffangen.','Das Hack in einer großen beschichteten Pfanne ohne Fett krümelig anbraten. Die gewürfelte Zwiebel und den Lauch in Ringen zugeben und 5 Minuten mitbraten.','Mit der Brühe ablöschen und 5 Minuten köcheln. Den Frischkäse einrühren und mit Salz, Pfeffer und Muskat würzen.','Nudeln und Reibekäse unterheben und 1 Minute ziehen lassen. Ist die Soße zu dick, einen Schuss Nudelwasser zugeben.'],
  frage='Käse und Lauch: als Suppe oder mit Nudeln?', tags='#nudeln #käselauch #hackfleisch #schnelleküche #fitmitkev', name='Käse-Lauch-Nudeln mit Hack', menge='4 Portionen', emo='🍝', z="leek mince pasta"),
 KuerbisBlech=dict(key='KuerbisBlech', suess=False, hook='Alles auf ein Blech:', titel=['KÜRBIS-HÄHNCHEN-','BLECH MIT FETA'], portion='pro Portion', anzahl=4, vs=None, fix=(430,40,None,None),
  zutaten=[Z('800 g','Hokkaido-Kürbis','hokkaido_kuerbis','kuerbis',800),Z('500 g','Hähnchenbrust','haehnchenbrust','haehnchen',500),Z('2 Stück','Paprika','rote_paprika','paprika_st',st=2),Z('2 Stück','Rote Zwiebeln','rote_zwiebel','zwiebel',st=2),Z('100 g','Feta','feta_light','feta',100),Z('4 Scheiben','Vollkornbrot (je ca. 50 g)','vollkornbrot','vollkornbrot',200)],
  ex=['1 EL Olivenöl, 2 TL Paprikapulver','1 TL Rosmarin und Thymian (getrocknet), Salz, Pfeffer'],
  intro='Hokkaido, Hähnchen, Paprika und rote Zwiebel mit Kräutern im Ofen geröstet, am Ende kommt Feta darüber. Dazu gibt es Vollkornbrot. Alles liegt auf einem Blech, jeder nimmt sich: {k} kcal und {p} g Eiweiß pro Portion.',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Den Kürbis entkernen und mit Schale in Spalten schneiden. Paprika und Zwiebeln grob schneiden, die Hähnchenbrust in 8 große Stücke schneiden.','Alles mit Olivenöl, Paprikapulver, Kräutern, Salz und Pfeffer mischen und auf einem Blech mit Backpapier verteilen.','25–30 Minuten backen.','Den Feta darüberbröseln und weitere 5 Minuten backen. Mit je 1 Scheibe Brot servieren.'],
  frage='Kürbis: mit Schale oder ohne?', tags='#kürbis #hähnchen #vomblech #ofengericht #fitmitkev', name='Kürbis-Hähnchen-Blech mit Feta', menge='4 Portionen', emo='🧡', z="pumpkin chicken tray"),
 Lasagne=_rep('g133','Lasagne', hook='Cremig ohne Béchamel:', tags='#lasagne #auflauf #hackfleisch #familienessen #fitmitkev', fix=(340,35,None,None), z="lasagne"),
 StachelbeerBaiser=dict(key='StachelbeerBaiser', suess=True, hook='Säuerlich mit süßer Haube:', titel=['STACHELBEER-','BAISER-KUCHEN'], portion='pro Stück', anzahl=12, vs=380,
  zutaten=[Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200),Z('150 g','Skyr','skyr','skyr',150),Z('3 Stück','Eier','eier','ei',st=3),Z('390 g','Stachelbeeren (abgetropft)','stachelbeeren','stachelbeeren_glas',390),Z('140 g','Erythrit oder 105 g Zucker','erythrit','erythrit',140),Z('40 ml','Neutrales Öl','oel','oel',36),Z('1 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',37),Z('20 g','Mandelblättchen','mandelblaettchen','mandelblaettchen',20)],
  ex=['2 TL Backpulver, 1 Prise Salz','250 ml Stachelbeersaft (aus dem Glas)'], exnut=[(100,0,24,0)],
  intro='Stachelbeerkuchen mit Baiser stand auf fast jeder Kaffeetafel, und das aus gutem Grund: ein weicher Boden, säuerliche Beeren in Vanillepudding und obendrauf eine helle, luftige Haube mit Mandeln. {k} kcal und {p} g Eiweiß pro Stück statt 380 mit Butterteig!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Springform (26 cm) mit Backpapier auslegen. Die Eier trennen. Eigelb, 50 g Erythrit, Öl und Skyr cremig rühren, Mehl, Backpulver und Salz unterheben. In die Form streichen und 15 Minuten vorbacken.','250 ml Stachelbeersaft mit Puddingpulver und 20 g Erythrit unter Rühren aufkochen, bis er dick wird. Die Stachelbeeren unterheben und auf dem Boden verteilen.','Das Eiweiß steif schlagen, dabei 70 g Erythrit einrieseln lassen. Die Masse wellig auf die Beeren streichen und mit Mandelblättchen bestreuen.','Bei 160 °C noch 20–25 Minuten backen, bis die Haube goldene Spitzen hat. In der Form ganz auskühlen lassen.'],
  frage='Stachelbeeren: Liebe oder viel zu sauer?', tags='#stachelbeerkuchen #baiser #kaffeetafel #backen #fitmitkev', name='Stachelbeer-Baiser-Kuchen', menge='12 Stücke, Springform 26 cm', emo='😍', z="gooseberry meringue cake"),
 MarmorBlech=_rep('g115','MarmorBlech', hook='Ein Blech für die ganze Familie:', tags='#marmorkuchen #blechkuchen #schokolade #backen #fitmitkev', z="marble sheet cake"),
)
def _t(k,a,b,f='intro'):
    r=NEU[k]
    if f=='schritte': alt=list(r['schritte']); r['schritte']=[x.replace(a,b) for x in alt]; assert r['schritte']!=alt,(k,a)
    else: alt=r[f]; r[f]=alt.replace(a,b); assert r[f]!=alt,(k,a)
_t('Zimtschnecken','In 40 Minuten stehen 12 Schnecken auf dem Tisch:','Lauwarm schmecken sie am besten:')
_t('KaeseSchinkenWaffeln','Nach drei Tagen Süßem endlich etwas Herzhaftes: fluffige','Waffeln müssen nicht süß sein: fluffige')
_t('KaeseSchinkenWaffeln','warm zum Frühstück und kalt auf dem Silvester-Buffet:','warm zum Frühstück und kalt in der Brotdose:')
_t('Schneekuchen','Falls es draußen wieder nur regnet, gibt es weiße Weihnachten eben auf dem Blech: ein','Falls es draußen nur regnet, gibt es den Schnee eben auf dem Blech: ein')
_t('KalterHundBowl','Kalter Hund wie bei Oma, nur als Bowl für dich allein:','Kalter Hund in leicht, als Bowl für dich allein:')
_t('Himbeertraum','Noch kein Dessert für heute Abend? Himbeertraum','Noch kein Dessert fürs Wochenende? Himbeertraum')
_t('Kartoffelsalat','Kartoffelsalat wie bei Oma, cremig, aber ganz ohne Mayonnaise:','Kartoffelsalat in leicht, cremig, aber ganz ohne Mayonnaise:')
_t('ToastHawaiiAuflauf','Toast Hawaii gab es früher bei jedem Kindergeburtstag. Hier','Toast Hawaii kennt jeder vom Kindergeburtstag. Hier')
_t('MarmorBlech','Mein Marmorkuchen wie bei Oma war als Video der Renner, jetzt gibt es ihn vom Blech für die ganze Familie:','Marmorkuchen vom Blech für die ganze Familie:')
_t('PuddingStreusel','Pudding-Streuselkuchen wie vom Bäcker: dünner','Pudding-Streuselkuchen vom Blech: dünner')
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
