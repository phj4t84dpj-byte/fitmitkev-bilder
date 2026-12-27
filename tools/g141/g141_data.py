import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE="G141"
NUT.setdefault('camembert_light',(215,23,0.5,13)); NUT.setdefault('lebkuchen',(390,6,68,10)); NUT.setdefault('sekt',(75,0.2,1.5,0)); NUT.setdefault('raclette',(345,24,0.5,27.5))
NUT.setdefault('rinderhuefte',(115,22,0,3))
NUT.setdefault('schinkenwuerfel',(125,21,1,4))      # magere Schinkenwürfel
PIECE.setdefault('goetterspeise_beutel',(12,(40,9,0.5,0)))
NUT.setdefault('schweineschnitzel',(106,22.5,0,1.9)); NUT.setdefault('pfirsiche_dose',(55,0.5,12.5,0.1))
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
NEU=dict(
 SchokokussBowl=dict(key='SchokokussBowl', suess=True, hook='Kindergeburtstag zum Löffeln:', titel=['SCHOKOKUSS-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=750,
  zutaten=[Z('1 Stück','Ei','ei','ei',st=1), Z('20 g','Dinkelmehl','dinkelmehl','dinkelmehl',20), Z('10 g','Backkakao','backkakao','kakao',10), Z('30 ml','Milch (1,5 %)','milch','milch',30),
           Z('20 g','Erythrit','erythrit','erythrit',20), Z('200 g','Skyr','skyr','skyr',200), Z('1 Stück','Schokokuss','schokokuesse','schokokuss',st=1), Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',0)],
  ex=['½ TL Backpulver, 1 Prise Salz'], exnut=[],
  intro='Kindergeburtstag zum Löffeln, nur für dich: unten ein warmer, saftiger Schokoboden, darauf eine dicke Schicht Vanillecreme und obendrauf ein echter Schokokuss. Beim Löffeln knackt die Schokolade, und der Schaum zieht sich durch die Creme: {k} kcal und {p} g Eiweiß die ganze Bowl statt 750 für die gleiche Menge Schokokuss-Dessert mit Sahne!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Ei, Mehl, Kakao, Milch, 10 g Erythrit, Backpulver und Salz direkt in einer kleinen Auflaufform (15 × 10 cm) glatt rühren.',
            '12 Minuten backen und 10 Minuten abkühlen lassen.',
            'Den Skyr mit dem restlichen Erythrit und der Vanille cremig rühren und dick auf dem Boden verstreichen.',
            'Den Schokokuss in die Mitte setzen und gleich löffeln. Am besten schmeckt es, wenn du ihn mit dem Löffel in die Creme drückst.'],
  frage='Schokokuss: erst die Schokolade knabbern oder direkt reinbeißen?', tags='#schokokuss #bowl #nurfürdich #schokolade #fitmitkev', name='Schokokuss-Bowl nur für dich', menge='1 Bowl, kleine Auflaufform 15 × 10 cm', emo='😍',
  z=_ZB+"a dark brown chocolate sponge at the bottom and a very thick smooth white vanilla cream on top. On the cream stands one chocolate-coated marshmallow dome (German Schokokuss): a tall smooth round dome of glossy thin dark chocolate on a round wafer. Its chocolate shell is cracked open on one side and shows the fluffy sticky white foam inside. A few thin chocolate shards lie beside it."+_HE),
 Quarktaschen=dict(key='Quarktaschen', suess=True, hook='Wie vom Bäcker:', titel=['QUARKTASCHEN','OHNE HEFE'], portion='pro Stück', anzahl=8, vs=380,
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300), Z('400 g','Magerquark','magerquark','quark',400), Z('60 ml','Milch (1,5 %)','milch','milch',60), Z('3 EL','Öl','oel','oel',30),
           Z('1 Stück','Ei','ei','ei',st=1), Z('70 g','Erythrit','erythrit','erythrit',70), Z('1 Päckchen','Backpulver','backpulver','backpulver',0), Z('½ Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',18)],
  ex=['1 Prise Salz, Abrieb von ½ Zitrone','1 EL Milch zum Bestreichen','1 TL Puder-Erythrit zum Bestäuben'], exnut=[],
  intro='Quarktaschen wie vom Bäcker, nur ohne Hefe und ohne Gehzeit: Der Teig aus Quark und Öl ist in fünf Minuten geknetet, die Füllung bleibt schön cremig und schmeckt nach Vanille und Zitrone. Lauwarm zum Kaffee sind sie am besten: {k} kcal und {p} g Eiweiß pro Stück statt 380 für eine Quarktasche vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech mit Backpapier auslegen. Mehl, Backpulver, Salz, 150 g Quark, Milch, Öl und 40 g Erythrit zu einem glatten Teig kneten.',
            'Den restlichen Quark mit Ei, Puddingpulver, dem übrigen Erythrit und Zitronenabrieb verrühren.',
            'Den Teig zu einem Rechteck (40 × 20 cm) ausrollen und in 8 Quadrate schneiden. Je 1 großen Löffel Füllung in die Mitte geben, die vier Ecken zur Mitte klappen und leicht andrücken.',
            'Mit Milch bestreichen und 18–20 Minuten goldbraun backen. Kurz abkühlen lassen und mit Puder-Erythrit bestäuben.'],
  frage='Quarktasche: pur oder mit Obst drin?', tags='#quarktaschen #ohnehefe #backen #frühstück #fitmitkev', name='Quarktaschen ohne Hefe', menge='8 Stück', emo='😍',
  z="Six square golden brown German bakery pastries (Quarktaschen) lying on a white oval plate. Each pastry is made of soft yeast-free dough, its four corners are folded to the middle like an envelope, and in the center creamy pale yellow baked curd cheese filling is visible. They are lightly dusted with white powder. One pastry in front is torn in half and shows the thick creamy filling."+_HE),
 BerlinerMuffins=dict(key='BerlinerMuffins', suess=True, hook='Ganz ohne Fritteuse:', titel=['BERLINER-','MUFFINS'], portion='pro Stück', anzahl=12, vs=280,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('200 g','Skyr','skyr','skyr',200), Z('2 Stück','Eier','eier','ei',st=2), Z('60 ml','Milch (1,5 %)','milch','milch',60),
           Z('40 g','Butter','butter','butter',40), Z('60 g','Erythrit','erythrit','erythrit',60), Z('1 Päckchen','Backpulver','backpulver','backpulver',0), Z('120 g','Himbeer-Fruchtaufstrich','erdbeer_fruchtaufstrich','fruchtaufstrich',120)],
  ex=['1 TL Vanilleextrakt, 1 Prise Salz','2 EL Puder-Erythrit zum Bestäuben'], exnut=[],
  intro='Zu Silvester gehören Berliner, aber keiner will heute noch Fett heiß machen. Diese hier kommen aus dem Muffinblech: ein weicher Teig aus Skyr und wenig Butter, in der Mitte ein dicker Klecks Himbeere, obendrauf eine weiße Puderhaube. Nach einer halben Stunde sind zwölf Stück gebacken: {k} kcal und {p} g Eiweiß pro Stück statt 280 für einen Berliner vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Muffinblech mit 12 Förmchen auslegen. Die Butter schmelzen.',
            'Skyr, Eier, Milch, Butter, Erythrit und Vanille verrühren. Mehl, Backpulver und Salz kurz unterheben.',
            'Die Hälfte des Teigs in die Förmchen geben, je 1 TL Fruchtaufstrich in die Mitte setzen und mit dem restlichen Teig zudecken.',
            '20 Minuten goldbraun backen, 10 Minuten abkühlen lassen und dick mit Puder-Erythrit bestäuben.'],
  frage='Wie heißen sie bei euch: Berliner, Krapfen oder Pfannkuchen?', tags='#berliner #krapfen #muffins #silvester #fitmitkev', name='Berliner-Muffins mit Himbeere', menge='12 Stück', emo='🥳',
  z="Seven golden brown round homemade muffins with a smooth domed top, thickly dusted with white powder like German Berliner doughnuts, standing close together on a round white plate. One muffin in front is cut in half and shows soft pale yellow crumb with a big glossy red raspberry jam core in the middle."+_HE),
 Granatsplitter=dict(key='Granatsplitter', suess=True, hook='Kennst du die noch?', titel=['GRANAT-','SPLITTER'], portion='pro Stück', anzahl=10, vs=400,
  zutaten=[Z('10 Stück','Runde Butterkekse','butterkekse','butterkeks',st=10), Z('2 Stück','Eier','eier','ei',st=2), Z('60 g','Dinkelmehl','dinkelmehl','dinkelmehl',60), Z('20 g','Backkakao','backkakao','kakao',20),
           Z('50 g','Erythrit','erythrit','erythrit',50), Z('150 g','Frischkäse light','frischkaese_light','frischkaese',150), Z('30 g','Gehackte Haselnüsse','haselnuesse','haselnuesse',30), Z('80 g','Zartbitterschokolade','zartbitterschokolade','schokolade',80)],
  ex=['1 TL Backpulver, 1 Prise Salz','50 g Skyr','½ Fläschchen Rum-Aroma'], exnut=[(32,5.5,2,0.1)],
  intro='Granatsplitter lagen früher in jeder Bäckerei gleich vorn in der Auslage: ein Schokoberg auf einem Keks, innen weich und mit einem Hauch Rum. Hier wird aus einem schnellen Kakaoboden und Frischkäse die saftige Füllung, dazu Nüsse und eine dünne, knackige Schokohülle: {k} kcal und {p} g Eiweiß pro Stück statt 400 vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Eier und Erythrit 3 Minuten schaumig schlagen, Mehl, Kakao, Backpulver und Salz unterheben. In einer kleinen Form (20 × 20 cm) 12 Minuten backen und auskühlen lassen.',
            'Den Kuchen fein zerbröseln. Mit Frischkäse, Skyr, zwei Dritteln der Nüsse und Rum-Aroma zu einer formbaren Masse kneten.',
            'In 10 Portionen teilen, jede als spitzen Berg auf einen Keks setzen und 30 Minuten kalt stellen.',
            'Die Schokolade schmelzen, die Berge damit überziehen, mit den restlichen Nüssen bestreuen und fest werden lassen.'],
  frage='Granatsplitter: Kennt ihr die noch vom Bäcker?', tags='#granatsplitter #nostalgie #backen #schokolade #fitmitkev', name='Granatsplitter in leicht', menge='10 Stück', emo='🍫',
  z="Six homemade German Granatsplitter pastries on a white plate: each one is a pointed mountain-shaped mound about seven centimeters high, made of moist chocolate cake mass, covered completely with a thin glossy dark chocolate coating with small bumps of chopped nuts under it, standing on one golden rectangular butter biscuit. One mound in front is cut in half from top to bottom and shows the moist dark brown filling with pieces of hazelnut above the biscuit."+_HE),
 SoleroKuchen=dict(key='SoleroKuchen', suess=True, hook='Schmeckt wie das Eis:', titel=['SOLERO-KUCHEN','VOM BLECH'], portion='pro Stück', anzahl=16, vs=350,
  zutaten=[Z('150 g','Dinkelmehl','dinkelmehl','dinkelmehl',150), Z('3 Stück','Eier','eier','ei',st=3), Z('600 g','Skyr','skyr','skyr',600), Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200),
           Z('120 g','Erythrit','erythrit','erythrit',120), Z('480 g','Pfirsiche (Dose)','pfirsichhaelften','pfirsiche_dose',480), Z('6 Blatt','Gelatine','gelatine','gelatine',10), Z('3 EL','Öl','oel','oel',30)],
  ex=['200 ml Maracujasaft, 1 Maracuja','1 Päckchen klarer Tortenguss','1 Päckchen Backpulver, 1 TL Vanilleextrakt'], exnut=[(100,0.6,24,0),(40,0,10,0),(25,0.6,4,0.2)],
  intro='Solero-Kuchen schmeckt wie das Eis aus der Truhe: ein lockerer heller Boden, darauf eine dicke, kühle Vanillecreme und obendrauf Pfirsich mit Maracuja. Ein Stück Sommer mitten im Winter, und du kannst ihn schon am Vortag machen: {k} kcal und {p} g Eiweiß pro Stück statt 350 mit Schmand und Sahne!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Eier mit 60 g Erythrit 3 Minuten schaumig schlagen, 100 g Skyr und das Öl unterrühren, Mehl und Backpulver unterheben. In einer Backform (30 × 20 cm) 18 Minuten backen und auskühlen lassen.',
            'Die Gelatine einweichen. 500 g Skyr, Frischkäse, Vanille und 40 g Erythrit glatt rühren. Die Gelatine auflösen, erst 3 EL Creme einrühren, dann alles vermischen. Auf dem Boden verstreichen und 1 Stunde kalt stellen.',
            'Die Pfirsiche abtropfen lassen, in Spalten schneiden und auf der Creme verteilen. Den Saft mit 50 ml Wasser, Tortenguss und dem restlichen Erythrit verrühren und unter Rühren 1 Minute kochen.',
            'Das Fruchtfleisch der Maracuja einrühren, 5 Minuten abkühlen lassen und über die Pfirsiche gießen. Mindestens 2 Stunden kühlen und in 16 Stücke schneiden.'],
  frage='Solero oder Magnum: Was war euer Eis?', tags='#solerokuchen #blechkuchen #pfirsich #maracuja #fitmitkev', name='Solero-Kuchen vom Blech', menge='1 Form 30 × 20 cm, 16 Stücke', emo='🍑',
  z="Square pieces of a layered sheet cake: a thin light yellow sponge at the bottom, a thick smooth white cream layer in the middle and a glossy bright orange peach and passion fruit jelly layer on top. One big square piece stands on a small white plate in the foreground and shows the three clean layers from the side. Directly behind it four more pieces stand close together on a flat white rectangular plate. A fork lies on the front plate."+_HE),
 OreoBowl=dict(key='OreoBowl', suess=True, hook='Cookies & Cream nur für dich:', titel=['OREO-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=600,
  zutaten=[Z('1 Stück','Ei','ei','ei',st=1), Z('20 g','Dinkelmehl','dinkelmehl','dinkelmehl',20), Z('5 g','Backkakao','backkakao','kakao',5), Z('30 ml','Milch (1,5 %)','milch','milch',30),
           Z('20 g','Erythrit','erythrit','erythrit',20), Z('200 g','Skyr','skyr','skyr',200), Z('20 g','Frischkäse light','frischkaese_light','frischkaese',20), Z('2 Stück','Doppelkekse (Kakao)','doppelkekse','doppelkekse',22)],
  ex=['½ TL Backpulver, 1 TL Vanilleextrakt, 1 Prise Salz'], exnut=[],
  intro='Cookies & Cream wie aus der Eisdiele, nur für dich: unten ein warmer Kakaoboden, darauf eine dicke helle Creme mit Keksbröseln, und obendrauf thront noch ein ganzer Keks. Es knuspert bei jedem Löffel: {k} kcal und {p} g Eiweiß die ganze Bowl statt 600 für ein Stück Oreo-Cheesecake aus dem Café!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Ei, Mehl, Kakao, Milch, 10 g Erythrit, Backpulver und Salz direkt in einer kleinen Auflaufform (15 × 10 cm) glatt rühren.',
            '12 Minuten backen und 10 Minuten abkühlen lassen.',
            'Skyr, Frischkäse, das restliche Erythrit und Vanille cremig rühren. Einen Keks grob zerbröseln, die Hälfte unterheben und die Creme auf dem Boden verstreichen.',
            'Die restlichen Brösel darauf verteilen und den zweiten Keks daraufsetzen. Gleich löffeln, solange er knusprig ist.'],
  frage='Oreo: erst aufdrehen oder in die Milch tunken?', tags='#oreo #bowl #nurfürdich #cookiesandcream #fitmitkev', name='Oreo-Bowl nur für dich', menge='1 Bowl, kleine Auflaufform 15 × 10 cm', emo='🍪',
  z=_ZB+"a dark brown chocolate sponge at the bottom and a very thick white cream speckled with fine black cookie crumbs on top. The cream is covered with coarse broken pieces and crumbs of black cocoa sandwich cookies with white filling."+_HE),
 Schinkenroellchen=dict(key='Schinkenroellchen', suess=False, hook='Von der kalten Platte:', titel=['SCHINKEN-','RÖLLCHEN'], portion='pro Stück', anzahl=16, vs=90,
  zutaten=[Z('200 g','Kochschinken (mager)','kochschinken','kochschinken',200), Z('150 g','Frischkäse light','frischkaese_light','frischkaese',150), Z('100 g','Skyr','skyr','skyr',100), Z('1 EL','Meerrettich','meerrettich','meerrettich',15),
           Z('4 Stück','Gewürzgurken','gewuerzgurken','gurken',120), Z('½ Stück','Rote Paprika','rote_paprika','paprika',75), Z('1 Bund','Schnittlauch','schnittlauch','schnittlauch',0), Z('1 TL','Senf','senf','senf',5)],
  ex=['Salz, Pfeffer'], exnut=[],
  intro='Schinkenröllchen durften früher auf keiner kalten Platte fehlen, und an Silvester standen sie immer ganz vorn. Die Füllung ist cremig und würzig mit Meerrettich, in der Mitte knackt ein Stück Gurke. In einer Viertelstunde sind alle gerollt, und kochen musst du nichts: {k} kcal und {p} g Eiweiß pro Stück statt 90 mit Mayonnaise und Sahne!',
  schritte=['Frischkäse, Skyr, Meerrettich und Senf glatt rühren. Den Schnittlauch fein schneiden, die Hälfte unterrühren und mit Salz und Pfeffer abschmecken.',
            'Die Gewürzgurken und die Paprika in feine Stifte schneiden. Die 8 Schinkenscheiben quer halbieren und trocken tupfen.',
            'Jede halbe Scheibe mit einem großen TL Creme bestreichen, Gurke und Paprika an den Rand legen und fest aufrollen.',
            'Mit der Naht nach unten auf eine Platte legen, mit dem restlichen Schnittlauch bestreuen und bis zum Servieren kalt stellen.'],
  frage='Schinkenröllchen: mit Meerrettich oder mit Spargel?', tags='#schinkenröllchen #kalteplatte #fingerfood #silvester #fitmitkev', name='Schinkenröllchen mit Meerrettich', menge='16 Stück', emo='😋',
  z="About twelve small rolls made of smooth pale pink boiled ham (German Kochschinken, evenly light pink with a silky surface) arranged in neat rows on an oval white plate: each roll is filled with thick white herb cream cheese, and a thin stick of green pickled gherkin and a strip of red bell pepper peek out of the open end. They are sprinkled with chopped green chives. One roll in front is cut open and shows the creamy white filling."+_HE),
 HackbaellchenToskana=dict(key='HackbaellchenToskana', suess=False, hook='Ein Hauch Urlaub:', titel=['HACKBÄLLCHEN','TOSKANA'], portion='pro Portion', anzahl=4, vs=680,
  zutaten=[Z('500 g','Rinderhack (5 % Fett)','rinderhack','hack',500), Z('400 g','Passierte Tomaten','passierte_tomaten','tomaten',400), Z('200 ml','Kochcreme (7 % Fett)','kochsahne','kochsahne',200), Z('125 g','Mozzarella light','mozzarella_light','mozzarella',125),
           Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('40 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',40), Z('1 Stück','Ei','ei','ei',st=1), Z('1 EL','Italienische Kräuter','italienische_kraeuter','oregano',0)],
  ex=['2 Zehen Knoblauch','½ Bund Basilikum, Salz, Pfeffer'], exnut=[],
  intro='Hackbällchen Toskana sind so ein Gericht, bei dem alle zweimal nehmen: saftige Bällchen in cremiger Tomatensoße, obendrauf zerlaufener Mozzarella und Basilikum. Du musst nichts anbraten, die rohen Bällchen garen direkt in der Soße im Ofen: {k} kcal und {p} g Eiweiß pro Portion statt 680 mit Sahne und gemischtem Hack!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Zwiebel fein würfeln und mit Hack, Ei, Haferflocken, Salz und Pfeffer verkneten. 16 kleine Bällchen formen.',
            'Passierte Tomaten, Kochcreme, gepressten Knoblauch und Kräuter verrühren, mit Salz und Pfeffer würzen und in eine runde Auflaufform (26 cm) gießen.',
            'Die Bällchen in die Soße setzen und 15 Minuten backen.',
            'Den Mozzarella zerzupfen, darauf verteilen und weitere 12–15 Minuten goldbraun überbacken. Mit Basilikum bestreuen.'],
  frage='Hackbällchen Toskana: mit Reis, Nudeln oder Brot?', tags='#hackbällchentoskana #hackbällchen #auflauf #abendessen #fitmitkev', name='Hackbällchen Toskana', menge='4 Portionen, runde Auflaufform 26 cm', emo='🤤',
  z="One single large white rectangular ceramic casserole dish with a smooth complete white rim stands in the right two thirds of the picture, filled with about fourteen small round browned juicy meatballs lying in plenty of thick creamy salmon-colored tomato cream sauce, covered with melted white and golden brown mozzarella and a few fresh green basil leaves. A large silver serving spoon rests in the sauce at the front corner of the dish and holds one meatball with creamy sauce."+_HE),
 HaehnchenDip=dict(key='HaehnchenDip', suess=False, hook='Heiß aus dem Ofen:', titel=['HÄHNCHEN-','KÄSE-DIP'], portion='pro Portion', anzahl=8, vs=280,
  zutaten=[Z('300 g','Hähnchenbrust','haehnchenbrust','haehnchen',300), Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200), Z('150 g','Skyr','skyr','skyr',150), Z('100 g','Käse light (gerieben)','reibekaese_light','reibekaese',100),
           Z('2 EL','Tomatenmark','tomatenmark','tomatenmark',40), Z('2 TL','Paprikapulver','paprikapulver','paprikapulver',0), Z('1 Zehe','Knoblauch','knoblauch','knoblauch',0), Z('1 Bund','Schnittlauch','schnittlauch','schnittlauch',0)],
  ex=['½ TL Chiliflocken, Salz, Pfeffer','Paprikastreifen und geröstetes Brot zum Dippen (nicht mitgerechnet)'], exnut=[],
  intro='Dieser Dip kommt heiß in die Mitte vom Tisch und jeder greift zu: zartes, gezupftes Hähnchen in einer würzigen Käsecreme mit Paprika und einem Hauch Schärfe, obendrauf goldbraun zerlaufener Käse. Mit Skyr und Frischkäse light bleibt er schön cremig: {k} kcal und {p} g Eiweiß pro Portion statt 280 mit Mayonnaise und viel Käse!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Hähnchenbrust in Salzwasser 15 Minuten leise köcheln lassen, herausnehmen und mit zwei Gabeln fein zerzupfen.',
            'Frischkäse, Skyr, Tomatenmark, gepressten Knoblauch, Paprikapulver und Chiliflocken glatt rühren und mit Salz und Pfeffer würzen.',
            'Das Hähnchen und die Hälfte vom Käse unterheben, in eine kleine Auflaufform (20 cm) füllen und mit dem restlichen Käse bestreuen.',
            '15 Minuten goldbraun überbacken. Mit Schnittlauch bestreuen und heiß mit Paprikastreifen und geröstetem Brot servieren.'],
  frage='Was kommt bei euch zuerst in den Dip: Brot oder Gemüse?', tags='#dip #partyfood #silvester #hähnchen #fitmitkev', name='Hähnchen-Käse-Dip aus dem Ofen', menge='8 Portionen, kleine Auflaufform 20 cm', emo='🤤',
  z="A round white ceramic baking dish filled with a hot creamy orange shredded chicken cheese dip, the top is golden brown bubbling melted cheese sprinkled with chopped green chives. One toasted slice of baguette is stuck upright into the dip and leans against the rim of the dish, its lower half is covered with creamy melted cheese. Around the dish lie toasted golden baguette slices and red bell pepper strips on the table."+_HE),
 Himmelstorte=dict(key='Himmelstorte', suess=True, hook='Zum Kaffee an Silvester:', titel=['HIMMELS-','TORTE'], portion='pro Stück', anzahl=12, vs=420,
  zutaten=[Z('120 g','Dinkelmehl','dinkelmehl','dinkelmehl',120), Z('4 Stück','Eier','eier','ei',st=4), Z('60 g','Butter','butter','butter',60), Z('120 g','Erythrit','erythrit','erythrit',120),
           Z('60 g','Mandelblättchen','mandelblaettchen','mandelblaettchen',60), Z('400 g','Skyr','skyr','skyr',400), Z('150 g','Sahne (30 %)','sahne','sahne',150), Z('300 g','Himbeeren','himbeeren','himbeeren',300)],
  ex=['60 ml Milch (1,5 %), 2 TL Backpulver','4 Blatt Gelatine','1 TL Vanilleextrakt, 1 Prise Salz'], exnut=[(28,2,3,0.9),(23,5.6,0,0)],
  intro='Himmelstorte: Der Name passt, denn leichter kann eine Torte kaum schmecken. Zwei dünne Böden mit knusprigem Baiser und goldenen Mandeln, dazwischen eine dicke Vanillecreme mit Himbeeren. Die Böden sind in 20 Minuten gebacken, und beim Anschneiden wird es am Tisch kurz still: {k} kcal und {p} g Eiweiß pro Stück statt 420 mit viel Butter und Sahne!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und zwei Springformen (26 cm) mit Backpapier auslegen. Die Eier trennen. Weiche Butter, 60 g Erythrit und Eigelb cremig rühren, dann Mehl, Backpulver und Milch unterrühren.',
            'Den Teig dünn auf beide Formen verteilen. Das Eiweiß mit Salz und 40 g Erythrit steif schlagen, darauf verstreichen und mit zwei Dritteln der Mandelblättchen bestreuen. 20 Minuten goldbraun backen und auskühlen lassen.',
            'Die Gelatine einweichen. Skyr, Vanille und das restliche Erythrit verrühren. Die Gelatine auflösen, erst 3 EL Creme einrühren, dann alles vermischen. Die Sahne steif schlagen und unterheben.',
            'Einen Boden mit der Creme bestreichen (etwas für den Rand aufheben), die Himbeeren darauf verteilen und den zweiten Boden auflegen. Den Rand mit der übrigen Creme bestreichen, die restlichen Mandeln andrücken und 3 Stunden kalt stellen.'],
  frage='Himmelstorte: lieber mit Himbeeren oder mit Kirschen?', tags='#himmelstorte #torte #backen #himbeeren #fitmitkev', name='Himmelstorte mit Himbeeren', menge='1 Torte 26 cm, 12 Stücke', emo='😍',
  z="A homemade round German Himmelstorte on a flat white cake plate: two thin light yellow sponge layers, each one covered with crisp golden brown baked meringue and toasted almond flakes, and between them a very thick white cream layer full of red raspberries. One wedge-shaped slice stands on a small white plate in front and shows the layers from the side: sponge, thick white cream with red raspberries, sponge and on top golden meringue with almond flakes. A fork lies on the plate."+_HE),
 Kaesestangen=dict(key='Kaesestangen', suess=False, hook='Knusprig zum Dippen:', titel=['KÄSESTANGEN','AUS SKYR-TEIG'], portion='pro Stück', anzahl=16, vs=130,
  zutaten=[Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200), Z('150 g','Skyr','skyr','skyr',150), Z('100 g','Käse light (gerieben)','reibekaese_light','reibekaese',100), Z('1 Stück','Eigelb','eigelb','eigelb',st=1),
           Z('1 EL','Sesam','sesam','sesam',10), Z('1 TL','Backpulver','backpulver','backpulver',0), Z('1 TL','Paprikapulver','paprikapulver','paprikapulver',0), Z('1 TL','Salz','salz','salz',0)],
  ex=['1 EL Milch zum Verquirlen'], exnut=[],
  intro='Käsestangen sind meistens als Erstes weg. Diese brauchen keinen Blätterteig: Mehl und Skyr kneten, Käse draufstreuen, in Streifen schneiden und drehen, fertig. Außen knusprig, innen zart und richtig würzig, warm genauso gut wie kalt: {k} kcal und {p} g Eiweiß pro Stück statt 130 für eine kleine Käsestange aus Blätterteig!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein Backblech mit Backpapier auslegen. Mehl, Backpulver und Salz mischen und mit dem Skyr zu einem glatten Teig kneten.',
            'Auf etwas Mehl zu einem Rechteck (40 × 25 cm) ausrollen. Das Eigelb mit der Milch verquirlen und den Teig damit bestreichen.',
            'Mit Käse, Paprikapulver und Sesam bestreuen, alles leicht andrücken und in 16 Streifen schneiden.',
            'Jeden Streifen zur Spirale drehen, auf das Blech legen und 12–14 Minuten goldbraun backen.'],
  frage='Käsestangen: warm vom Blech oder kalt zum Film?', tags='#käsestangen #snack #silvester #partyfood #fitmitkev', name='Käsestangen aus Skyr-Teig', menge='16 Stück', emo='🧀',
  z="About ten golden brown twisted homemade cheese straws, spiral-shaped sticks about twenty centimeters long made of soft baked dough with melted crispy cheese, paprika and white sesame seeds on the surface, lying stacked on a white oval plate. One cheese straw in front is broken in half and shows the light soft inside."+_HE),
 Sektcreme=dict(key='Sektcreme', suess=True, hook='Kurz vor Mitternacht:', titel=['SEKT-','CREME'], portion='pro Portion', anzahl=4, vs=340,
  zutaten=[Z('200 ml','Sekt (trocken)','sekt','sekt',200), Z('250 g','Skyr','skyr','skyr',250), Z('100 g','Sahne (30 %)','sahne','sahne',100), Z('2 Stück','Eigelb','eigelb','eigelb',st=2),
           Z('60 g','Erythrit','erythrit','erythrit',60), Z('5 Blatt','Gelatine','gelatine','gelatine',9), Z('1 Stück','Zitrone (Abrieb und Saft)','zitrone','zitrone',0), Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',0)],
  ex=['1 Prise Salz'], exnut=[],
  intro='Sektcreme ist das Dessert für den letzten Abend im Jahr: luftig, frisch nach Zitrone und mit einem feinen Prickeln. Skyr übernimmt den größten Teil der Sahne, deshalb liegt sie auch nach Raclette oder Fondue nicht schwer im Magen. Am Nachmittag rühren, abends löffeln: {k} kcal und {p} g Eiweiß pro Portion statt 340 mit Sahne und Zucker!',
  schritte=['Die Gelatine 5 Minuten in kaltem Wasser einweichen.',
            'Eigelb, Erythrit, 100 ml Sekt und 1 EL Zitronensaft in einem Topf unter Rühren erwärmen, bis die Masse leicht dick wird (nicht kochen). Vom Herd nehmen, die Gelatine ausdrücken und darin auflösen.',
            'Den restlichen Sekt, Skyr, Vanille und Zitronenabrieb unterrühren und 20 Minuten kalt stellen, bis die Creme am Rand fest wird.',
            'Die Sahne steif schlagen und unterheben. In vier Schälchen füllen und mindestens 3 Stunden kühlen. Mit etwas Zitronenabrieb bestreuen. Für Kinder und alle, die keinen Alkohol möchten, nimmst du hellen Traubensaft statt Sekt.'],
  frage='Was gibt es bei euch an Silvester als Nachtisch?', tags='#sektcreme #dessert #silvester #nachtisch #fitmitkev', name='Sektcreme in leicht', menge='4 Portionen', emo='🥂',
  z="Four small round white porcelain dessert bowls filled with very light fluffy pale yellow mousse cream with soft peaks, sprinkled with fine yellow lemon zest. In the front bowl a silver teaspoon has taken one scoop and rests in the bowl, the opening shows the airy cream. Half a lemon lies beside the bowls."+_HE),
 RoestiAuflauf=dict(key='RoestiAuflauf', suess=False, hook='Geschnetzeltes mit Haube:', titel=['RÖSTI-','AUFLAUF'], portion='pro Portion', anzahl=4, vs=720,
  zutaten=[Z('600 g','Kartoffeln','kartoffeln','kartoffeln',600), Z('500 g','Hähnchenbrust','haehnchenbrust','haehnchen',500), Z('250 g','Champignons','champignons','champignons',250), Z('200 ml','Kochcreme (7 % Fett)','kochsahne','kochsahne',200),
           Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('60 g','Käse light (gerieben)','reibekaese_light','reibekaese',60), Z('1 EL','Öl','oel_zum_braten','oel',10), Z('2 TL','Senf','senf','senf',10)],
  ex=['100 ml Gemüsebrühe','½ Bund Petersilie, Muskat, Salz, Pfeffer'], exnut=[],
  intro='Zwei Lieblinge in einer Form: unten zartes Geschnetzeltes mit Champignons in cremiger Soße, oben eine dicke, knusprige Haube aus geriebenen Kartoffeln. Du brauchst keine Beilage und stehst nicht mit drei Pfannen am Herd, den Rest macht der Ofen: {k} kcal und {p} g Eiweiß pro Portion statt 720 mit Sahne und Butterrösti!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Das Hähnchen in Streifen, die Zwiebel in Würfel und die Champignons in Scheiben schneiden.',
            'Das Hähnchen im Öl 4 Minuten scharf anbraten, Zwiebel und Champignons 4 Minuten mitbraten. Brühe, Kochcreme und Senf einrühren, 3 Minuten köcheln lassen, würzen und in eine Auflaufform (20 × 30 cm) geben.',
            'Die Kartoffeln schälen, grob reiben und in einem Tuch gut ausdrücken. Mit der Hälfte vom Käse, Salz und Muskat mischen und locker auf dem Fleisch verteilen.',
            'Mit dem restlichen Käse bestreuen und 35 Minuten backen, bis die Haube goldbraun und knusprig ist. Mit Petersilie bestreuen.'],
  frage='Rösti: Mögt ihr sie lieber dünn und knusprig oder dick und weich?', tags='#auflauf #rösti #geschnetzeltes #abendessen #fitmitkev', name='Rösti-Auflauf mit Geschnetzeltem', menge='4 Portionen, Auflaufform 20 × 30 cm', emo='😍',
  z="A white rectangular ceramic casserole dish with a smooth complete white rim all around, filled up to the rim with a casserole whose top is a thick golden brown crispy hash brown crust made of thin shredded potato strips with a little melted cheese and chopped parsley. In front of it a white plate with one generous portion: tender chicken strips and sliced mushrooms in creamy light sauce, topped with a thick piece of the crispy shredded potato crust, a fork lies on the plate."+_HE),
 CrispyBurgerBuch=dict(key='CrispyBurgerBuch', suess=False, hook='Knusprig ohne Fritteuse:', titel=['CRISPY CHICKEN','BURGER'], portion='pro Burger', anzahl=2, vs=None, fix=(405,42,None,None),
  zutaten=[Z('2 Stück','Vollkorn-Burgerbrötchen','broetchen','broetchen_st',st=2), Z('250 g','Hähnchenbrust','haehnchenbrust','haehnchen',250), Z('30 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',30), Z('1 Stück','Ei','ei','ei',st=1),
           Z('50 g','Skyr','skyr','skyr',50), Z('½ TL','Senf','senf','senf',3), Z('1 Stück','Tomate','frische_tomaten','tomate',100), Z('½ Stück','Salatgurke','salatgurke','gurke',150)],
  ex=['2 Blätter Salat','½ TL Paprikapulver, 1 Prise Knoblauchpulver, Salz, Pfeffer'], exnut=[],
  intro='Hähnchen in Haferflocken-Panade im Vollkornbrötchen mit Skyr-Senf-Soße, dazu Tomate und Gurke.',
  schritte=['Hähnchenbrust waagerecht halbieren, sodass 2 dünne Schnitzel entstehen. Salzen und pfeffern.',
            'Haferflocken im Mixer fein mahlen und mit dem Paprikapulver mischen. Hähnchen durch das verquirlte Ei ziehen und in der Panade wenden.',
            'Im Airfryer bei 200 °C etwa 12 Minuten knusprig backen, nach der Hälfte wenden. Im Ofen: bei 200 °C Ober-/Unterhitze etwa 20 Minuten.',
            'Skyr mit Senf, Knoblauchpulver und Salz verrühren. Brötchen anrösten und mit Soße, Salat und Hähnchen belegen. Tomate und Gurke in Scheiben dazu essen.'],
  tipp='Drück die Panade mit der flachen Hand fest an. Ohne Mixer: Haferflocken in einen Gefrierbeutel geben und mit dem Nudelholz fein rollen.',
  frage='Burger: lieber mit Hähnchen oder mit Rindfleisch?', tags='#burger #hähnchen #ohnefritteuse #abendessen #fitmitkev', name='Crispy Chicken Burger', menge='2 Portionen', emo='🍔',
  z="One homemade crispy chicken burger on a round white plate: the round bun is a dark brown wholemeal bun with coarse brown crumb and a few oat flakes on top, inside one green lettuce leaf, a thick crunchy golden brown breaded chicken cutlet with a rough oat crust that is a little larger than the bun, and a white creamy sauce running down a little. Beside the burger on the plate lie three slices of red tomato and four slices of cucumber."+_HE),
 GyrosLasagne=_rep('g126','GyrosLasagne', hook='Griechenland trifft Italien:', tags='#lasagne #gyros #auflauf #abendessen #fitmitkev',
  schritte=['Das Hähnchen in dünne Streifen schneiden, mit Gyrosgewürz würzen und mit den Zwiebelringen im Öl scharf anbraten. Passierte Tomaten dazugeben und 5 Minuten köcheln.',
            'Skyr mit gepresstem Knoblauch, Salz und Pfeffer verrühren und 4 EL davon beiseitestellen. In einer Auflaufform (20 × 30 cm) dreimal schichten: Gyros-Soße, Lasagneplatten, Skyr-Creme.',
            'Den Mozzarella darauf verteilen und bei 190 °C Ober-/Unterhitze 35 Minuten backen. 10 Minuten ruhen lassen und mit einem Klecks Skyr-Creme servieren.'],
  z="A white rectangular ceramic casserole dish filled with lasagna baked with golden brown melted mozzarella, one big square piece is already taken out. In front of it a white plate with one tall square piece of lasagna showing clear layers from the side: pasta sheets, spicy browned chicken gyros strips in red tomato sauce and thick white tzatziki-like cream, a fork lies on the plate."+_HE),
 Carbonara=_rep('g105','Carbonara', hook='Cremig ohne Sahne:', tags='#carbonara #pasta #spaghetti #abendessen #fitmitkev',
  z="A round deep white plate filled with creamy spaghetti carbonara, the spaghetti twirled into a high nest and coated with a glossy pale yellow egg and parmesan sauce, with crispy browned small ham cubes, coarse black pepper, a little grated parmesan and chopped parsley on top. A fork with twirled spaghetti rests on the edge of the plate."+_HE),
 Dampfnudeln=dict(key='Dampfnudeln', suess=True, hook='Oben fluffig, unten knusprig:', titel=['DAMPFNUDELN','MIT VANILLESOSSE'], portion='pro Stück mit Soße', anzahl=8, vs=450,
  zutaten=[Z('400 g','Dinkelmehl','dinkelmehl','dinkelmehl',400), Z('½ Würfel','Frische Hefe','frische_hefe','hefe',21), Z('450 ml','Milch (1,5 %)','milch','milch',450), Z('100 g','Skyr','skyr','skyr',100),
           Z('1 Stück','Ei','ei','ei',st=1), Z('60 g','Erythrit','erythrit','erythrit',60), Z('15 g','Butter','butter','butter',15), Z('1 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',37)],
  ex=['150 ml Wasser','2 Prisen Salz'], exnut=[],
  intro='Dampfnudeln in leicht: oben weich wie eine Wolke, unten eine goldbraune, leicht salzige Kruste und dazu warme Vanillesoße. Mit Skyr im Teig werden sie besonders locker, und die Soße kommt ganz ohne Sahne aus. So schmeckt ein ruhiger Winterabend: {k} kcal und {p} g Eiweiß pro Stück mit Soße statt 450 nach dem alten Rezept!',
  schritte=['Die Hefe in 150 ml lauwarmer Milch mit 1 TL Erythrit auflösen. Mit Mehl, Skyr, Ei, 40 g Erythrit und einer Prise Salz 5 Minuten kneten und abgedeckt 1 Stunde gehen lassen.',
            'Den Teig in 8 Kugeln teilen und noch einmal 20 Minuten gehen lassen.',
            'Die Butter in einer großen Pfanne mit Deckel schmelzen, 150 ml Wasser mit einer Prise Salz dazugeben und die Dampfnudeln hineinsetzen. Deckel drauf und bei mittlerer Hitze 20 Minuten garen. Den Deckel nicht öffnen, bis es knistert.',
            'Für die Soße 300 ml Milch mit Puddingpulver und dem restlichen Erythrit aufkochen und 1 Minute rühren. Mit etwas Milch flüssiger machen und über die Dampfnudeln geben.'],
  frage='Dampfnudeln: mit Vanillesoße oder herzhaft?', tags='#dampfnudeln #vanillesoße #mehlspeise #süßspeise #fitmitkev', name='Dampfnudeln mit Vanillesoße', menge='8 Dampfnudeln', emo='🥰',
  z="Two big round fluffy white steamed yeast dumplings (German Dampfnudeln) on a deep white plate, standing in a pool of warm glossy pale yellow vanilla sauce, more vanilla sauce runs down over them. The underside of each dumpling has a thin light golden brown crispy crust. The front dumpling is torn open and shows the soft airy white crumb, a spoon rests on the plate."+_HE),
 BircherMuesli=dict(key='BircherMuesli', suess=True, hook='Heute Abend ansetzen:', titel=['BIRCHER','MÜSLI'], portion='pro Portion', anzahl=2, vs=600,
  zutaten=[Z('100 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',100), Z('250 g','Skyr','skyr','skyr',250), Z('200 ml','Milch (1,5 %)','milch','milch',200), Z('1 Stück','Apfel','apfel','apfel',st=1),
           Z('20 g','Haselnüsse','haselnuesse','haselnuesse',20), Z('20 g','Rosinen','rosinen','rosinen',20), Z('2 TL','Honig','honig','honig',10), Z('½ Stück','Zitrone (Saft)','zitrone','zitrone',0)],
  ex=['½ TL Zimt'], exnut=[],
  intro='Bircher Müsli wie vom Hotel-Frühstück: Du rührst abends alles zusammen und morgens steht es fertig im Kühlschrank. Die Haferflocken sind dann weich und cremig, der Apfel ist frisch, die Nüsse knacken. Perfekt für einen Morgen, an dem keiner lange in der Küche stehen will: {k} kcal und {p} g Eiweiß pro Portion statt 600 mit Sahne und Zucker!',
  schritte=['Haferflocken, Milch, Zimt und Rosinen in einer Schüssel verrühren.',
            'Den Skyr mit dem Honig unterrühren, abdecken und über Nacht in den Kühlschrank stellen.',
            'Am Morgen eine Hälfte vom Apfel grob raspeln, mit dem Zitronensaft mischen und unterheben. Die andere Hälfte in Stücke schneiden.',
            'Auf zwei Schalen verteilen und mit den Apfelstücken und gehackten Haselnüssen bestreuen.'],
  frage='Frühstück nach einer langen Nacht: süß oder herzhaft?', tags='#birchermüsli #frühstück #overnightoats #haferflocken #fitmitkev', name='Bircher Müsli über Nacht', menge='2 Portionen', emo='🍎',
  z="Two round white bowls filled with creamy Bircher muesli made of soaked oats, topped with freshly grated apple with a little red peel, chopped roasted hazelnuts, a few raisins and a little cinnamon. A spoon rests in the front bowl. Half a red apple lies beside the bowls."+_HE),
 BamiGoreng=_rep('g93','BamiGoreng', hook='Besser als die Box:', tags='#bamigoreng #asiatisch #nudeln #abendessen #fitmitkev',
  schritte=['Die Mie-Nudeln nach Packung garen und abgießen. Hähnchen in dünne Streifen, Karotten in feine Stifte, Lauch und Paprika in Streifen schneiden.',
            'Das Hähnchen im heißen Öl 4–5 Minuten scharf anbraten, Gemüse und gepressten Knoblauch dazugeben und 4 Minuten mitbraten. Alles an den Rand schieben, die Eier in der Mitte verquirlen und stocken lassen.',
            'Nudeln, Sojasauce und Currypulver dazugeben, alles 2 Minuten kräftig durchschwenken und sofort servieren.'],
  z="A round deep white plate filled with Indonesian fried noodles (bami goreng): thin glossy light brown fried egg noodles mixed evenly with many browned chicken strips, thin matchstick carrots, finely sliced green leek strips, red bell pepper strips and small pieces of scrambled egg. Two light wooden chopsticks lie side by side on the edge of the plate."+_HE),
)
for _r in NEU.values():
    _r['schritte']=[s.replace('Glasform','Auflaufform').replace('glasform','Auflaufform') for s in _r['schritte']]
    _r['intro']=_r['intro'].replace('Glasform','Auflaufform')
    _r.setdefault('kurz',['–','–','–'])
ALLE=dict(NEU)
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
PLURAL={'Schinkenroellchen','Quarktaschen','BerlinerMuffins','Granatsplitter','Kaesestangen','Dampfnudeln'}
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
