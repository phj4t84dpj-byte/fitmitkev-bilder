import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE="G143"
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
NEU=dict(
 MandarinBowl=_rep('g129','MandarinBowl', hook='Ganz für dich allein:', tags='#mandarinenkuchen #käsekuchen #bowl #nurfürdich #fitmitkev',
  z=_ZB+"a thin golden biscuit crumb base, above it a thick creamy pale yellow baked cheesecake layer, the top is covered with neat rows of shiny bright orange mandarin segments."+_HE),
 SkyrBagels=dict(key='SkyrBagels', suess=False, hook='Ohne Hefe und Gehzeit:', titel=['SKYR-','BAGELS'], portion='pro Stück', anzahl=6, vs=280,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('250 g','Skyr','skyr','skyr',250), Z('1 Stück','Ei','ei','ei',st=1), Z('1 EL','Sesam','sesam','sesam',10), Z('2 TL','Backpulver','backpulver','backpulver',0)],
  ex=['½ TL Salz'], exnut=[],
  intro='Bagels klingen nach viel Arbeit, dabei sind sie nur Brötchen mit Loch. Skyr und Mehl verkneten, Ringe formen, Sesam darüber, fertig. Außen werden sie goldbraun, innen bleiben sie weich, und getoastet schmecken sie auch morgen noch: {k} kcal und {p} g Eiweiß pro Stück statt 280 für einen Bagel vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech mit Backpapier auslegen. Mehl, Skyr, Backpulver und Salz zu einem glatten Teig verkneten.',
            'In 6 Stücke teilen, jedes zu einer 18 cm langen Rolle formen und die Enden zu einem Ring zusammendrücken. Das Loch darf groß sein, der Teig geht noch auf.',
            'Mit verquirltem Ei bestreichen, mit Sesam bestreuen und 22–25 Minuten goldbraun backen.',
            'Kurz abkühlen lassen, aufschneiden und belegen, süß oder herzhaft.'],
  frage='Was kommt bei euch auf den Bagel?', tags='#bagel #skyrteig #ohnehefe #frühstück #fitmitkev', name='Skyr-Bagels mit Sesam', menge='6 Stück', emo='🥯',
  z="Five homemade golden brown bagels, round bread rings with a hole in the middle, thickly sprinkled with white sesame seeds, lie stacked on a light wooden board in the right two thirds of the picture. One bagel in front is cut in half and shows the soft fluffy white crumb."+_HE),
 MohnkuchenBlech=_rep('g129','MohnkuchenBlech', hook='Saftig vom Blech:', tags='#mohnkuchen #blechkuchen #skyr #backen #fitmitkev',
  z="Square pieces of a layered poppy seed sheet cake: a thin golden shortcrust base, a thick moist black poppy seed layer in the middle and a thick smooth creamy pale yellow baked cheesecake layer with a few light brown spots on top. One big square piece stands on a small white plate in the foreground and shows the three clean layers from the side. Directly behind it three more pieces stand close together on a flat white rectangular plate. A fork lies on the front plate."+_HE),
 Haferkekse=dict(key='Haferkekse', suess=True, hook='Aus nur 4 Zutaten:', titel=['FRÜHSTÜCKS-','KEKSE'], portion='pro Keks', anzahl=12, vs=210,
  zutaten=[Z('3 Stück','Bananen (reif)','banane','banane',st=3), Z('200 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',200), Z('50 g','Erdnussmus','erdnussmus','erdnussmus',50), Z('40 g','Zartbitter-Schokodrops','zartbitter_schokodrops','schokodrops',40)],
  ex=['1 Prise Salz'], exnut=[],
  intro='Kekse zum Frühstück? Ja, wenn sie so gemacht sind: Bananen zerdrücken, Haferflocken, Erdnussmus und Schokodrops dazu, 15 Minuten in den Ofen. Sie sind weich und saftig, und die Süße kommt vor allem von den Bananen: {k} kcal und {p} g Eiweiß pro Keks statt 210 für einen Haferkeks vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech mit Backpapier auslegen.',
            'Die Bananen mit einer Gabel fein zerdrücken und mit dem Erdnussmus glatt rühren. Haferflocken, Schokodrops und Salz unterheben und 5 Minuten quellen lassen.',
            '12 Häufchen auf das Blech setzen und flach drücken.',
            '15 Minuten goldbraun backen und ganz auskühlen lassen. Im Kühlschrank bleiben sie 4 Tage frisch.'],
  frage='Frühstück: süß oder herzhaft?', tags='#haferkekse #frühstück #bananen #mealprep #fitmitkev', name='Frühstückskekse aus 4 Zutaten', menge='12 Stück', emo='🍪',
  z="About ten thick soft homemade oat cookies, round and golden brown, made of oats and mashed banana with small dark chocolate chips, lie stacked on a light wooden board in the right two thirds of the picture. One cookie in front is broken in half and shows the moist oat inside with chocolate chips."+_HE),
 KinderCountryBowl=dict(key='KinderCountryBowl', suess=True, hook='Knuspert bei jedem Löffel:', titel=['KINDER-COUNTRY-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=660,
  zutaten=[Z('1 Stück','Ei','ei','ei',st=1), Z('15 g','Dinkelmehl','dinkelmehl','dinkelmehl',15), Z('20 ml','Milch (1,5 %)','milch','milch',20), Z('18 g','Erythrit','erythrit','erythrit',18),
           Z('180 g','Skyr','skyr','skyr',180), Z('40 g','Frischkäse light','frischkaese_light','frischkaese',40), Z('15 g','Cornflakes','cornflakes','cornflakes',15), Z('15 g','Vollmilchschokolade','vollmilchschokolade','schokolade',15)],
  ex=['1 TL Vanilleextrakt, ½ TL Backpulver, 1 Prise Salz'], exnut=[],
  intro='Kinder Country zum Löffeln: unten ein heller, weicher Kuchenboden, darauf eine dicke Milchcreme mit Knusperflocken und obendrauf eine dünne Schicht Vollmilchschokolade. Du rührst den Teig direkt in der Form an und löffelst am Ende auch gleich daraus: {k} kcal und {p} g Eiweiß hat die ganze Bowl statt 660 für fünf Riegel!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Ei, Mehl, Milch, 8 g Erythrit, Backpulver und Salz direkt in einer kleinen Auflaufform (15 × 10 cm) glatt rühren.',
            '12 Minuten backen und ganz auskühlen lassen.',
            'Skyr, Frischkäse, das restliche Erythrit und Vanille cremig rühren. Zwei Drittel der Cornflakes unterheben und die Creme dick auf den Boden streichen.',
            'Die Schokolade schmelzen, dünn darüberziehen und die restlichen Cornflakes daraufstreuen. 20 Minuten kalt stellen und gleich löffeln, dann knuspert es noch.'],
  frage='Welcher Schokoriegel darf bei euch nie fehlen?', tags='#kindercountry #bowl #nurfürdich #dessert #fitmitkev', name='Kinder-Country-Bowl nur für dich', menge='1 Bowl, kleine Auflaufform 15 × 10 cm', emo='🥛',
  z=_ZB+"a light yellow sponge at the bottom, above it a very thick snow white milk cream full of golden crunchy cornflakes, the top is covered with a smooth layer of light brown milk chocolate and a generous handful of golden cornflakes."+_HE),
 BigMacSalat=dict(key='BigMacSalat', suess=False, hook='Burger aus der Schüssel:', titel=['BIG-MAC-','SALAT'], portion='pro Portion', anzahl=2, vs=840,
  zutaten=[Z('300 g','Rinderhack (5 % Fett)','rinderhack','hack',300), Z('1 Stück','Eisbergsalat','eisbergsalat','eisbergsalat',400), Z('150 g','Tomaten','frische_tomaten','tomate',150), Z('4 Stück','Gewürzgurken','gewuerzgurken','gurken',120),
           Z('1 Stück','Rote Zwiebel','rote_zwiebel','zwiebel',st=1), Z('60 g','Cheddar light (gerieben)','cheddar_light','reibekaese',60), Z('120 g','Skyr','skyr','skyr',120), Z('2 EL','Ketchup','ketchup','ketchup',30)],
  ex=['1 EL Senf, 1 TL Sesam','1 EL Gurkenwasser, Paprikapulver, Salz, Pfeffer'], exnut=[(13,1,1,0.6),(28,0.9,0.5,2.5)],
  intro='Alles, was in den Burger gehört, nur in einer großen Schüssel: gebratenes Rinderhack, knackiger Eisbergsalat, Gewürzgurken, Zwiebeln und Käse. Der Star ist die Soße, sie besteht aus Skyr, Ketchup, Senf und einem Schuss Gurkenwasser: {k} kcal und {p} g Eiweiß pro Portion statt 840 für einen Big Mac mit Pommes!',
  schritte=['Das Hack in einer beschichteten Pfanne krümelig und braun braten, mit Paprikapulver, Salz und Pfeffer würzen und kurz abkühlen lassen.',
            'Den Salat in Streifen schneiden, die Tomaten würfeln, die Gurken in Scheiben und die Zwiebel in feine Ringe schneiden.',
            'Skyr, Ketchup, Senf und Gurkenwasser glatt rühren, mit Salz und Pfeffer abschmecken.',
            'Salat, Gemüse, Hack und Käse in einer großen Schüssel anrichten, die Soße darüber verteilen und mit Sesam bestreuen.'],
  frage='Was gehört für euch auf jeden Burger?', tags='#bigmacsalat #burger #salat #highprotein #fitmitkev', name='Big-Mac-Salat aus der Schüssel', menge='2 Portionen', emo='🍔',
  z="One big round white bowl"+_RZ+", filled with shredded green iceberg lettuce, browned crumbly minced beef, diced red tomatoes, round slices of green pickled gherkin, thin red onion rings and grated orange cheddar cheese. A creamy light orange burger sauce is drizzled over it and white sesame seeds are sprinkled on top. A fork rests in the bowl."+_HE),
 JaegerAuflauf=_rep('g129','JaegerAuflauf', hook='Alles aus einer Form:', tags='#jägerschnitzel #auflauf #champignons #abendessen #fitmitkev',
  z="One single large white rectangular ceramic casserole dish with a smooth complete white rim"+_RZ+", filled with thin slices of potatoes, browned tender chicken cutlets and many sliced brown mushrooms in a creamy light brown sauce, covered with bubbling golden brown melted cheese and chopped green parsley. A large silver serving spoon lifts one portion out of the front corner of the dish: a piece of chicken cutlet with mushrooms and creamy sauce, long strings of melted cheese hang from the spoon."+_HE),
 Moussaka=_rep('g95','Moussaka', hook='Wie beim Griechen:', tags='#moussaka #auberginen #auflauf #griechisch #fitmitkev', name='Moussaka in leicht', menge='4 Portionen, Auflaufform 20 × 30 cm', emo='🍆',
  z="One single large white rectangular ceramic casserole dish with a smooth complete white rim"+_RZ+", filled with Greek moussaka: layers of sliced eggplant, sliced potatoes and browned minced beef in red tomato sauce, on top a thick creamy pale yellow baked layer with golden brown spots. One big square piece is lifted out of the front corner with a silver spatula and shows the clear layers from the side."+_HE),
 Parmigiana=dict(key='Parmigiana', suess=False, hook='Schnitzel trifft Pizza:', titel=['HÄHNCHEN-','PARMIGIANA'], portion='pro Portion', anzahl=4, vs=950,
  zutaten=[Z('500 g','Hähnchenbrust','haehnchenbrust','haehnchen',500), Z('160 g','Spaghetti','spaghetti','nudeln',160), Z('400 g','Passierte Tomaten','passierte_tomaten','tomaten',400), Z('125 g','Mozzarella light','mozzarella_light','mozzarella',125),
           Z('60 g','Semmelbrösel','semmelbroesel','semmelbroesel',60), Z('30 g','Parmesan','parmesan','parmesan',30), Z('1 Stück','Ei','ei','ei',st=1), Z('1 EL','Öl','oel_zum_braten','oel',10)],
  ex=['2 Zehen Knoblauch, 1 EL Italienische Kräuter','Salz, Pfeffer, etwas Basilikum'], exnut=[],
  intro='Ein knuspriges Schnitzel, darauf Tomatensoße und zerlaufener Mozzarella, daneben Spaghetti: In New York steht dieses Gericht in fast jedem italienischen Restaurant auf der Karte. Bei uns wird das Schnitzel im Ofen knusprig statt in der Pfanne voller Öl: {k} kcal und {p} g Eiweiß pro Portion statt 950 im Restaurant!',
  schritte=['Den Ofen auf 220 °C Ober-/Unterhitze vorheizen. Die Hähnchenbrust in 4 flache Schnitzel schneiden, salzen und pfeffern.',
            'Semmelbrösel, Parmesan und Öl mischen. Die Schnitzel in verquirltem Ei und dann in den Bröseln wenden, gut andrücken und auf einem Blech mit Backpapier 15 Minuten backen.',
            'Die Tomaten mit gepresstem Knoblauch, Kräutern, Salz und Pfeffer 10 Minuten köcheln lassen. Die Spaghetti nach Packung kochen.',
            'Auf jedes Schnitzel 2 EL Soße und den Mozzarella geben und 8 Minuten überbacken. Die Spaghetti mit der restlichen Soße mischen und mit Basilikum servieren.'],
  frage='Schnitzel: pur mit Zitrone oder überbacken?', tags='#schnitzel #hähnchen #spaghetti #überbacken #fitmitkev', name='Hähnchen-Parmigiana mit Spaghetti', menge='4 Portionen', emo='🍝',
  z="One round flat white plate"+_RZ+": a large crispy golden brown breaded chicken cutlet, its middle is covered with red tomato sauce and thick melted white mozzarella with golden brown spots and three fresh green basil leaves, beside it a nest of spaghetti in red tomato sauce sprinkled with grated parmesan. A fork rests on the edge of the plate."+_HE),
 BirnenSchmand=dict(key='BirnenSchmand', suess=True, hook='Mit cremigem Guss:', titel=['BIRNEN-','SCHMANDKUCHEN'], portion='pro Stück', anzahl=12, vs=340,
  zutaten=[Z('4 Stück','Birnen','birne','birne',500), Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200), Z('4 Stück','Eier','eier','ei',st=4), Z('50 g','Butter (weich)','butter','butter',50),
           Z('150 g','Skyr','skyr','skyr',150), Z('200 g','Schmand light','schmand_light','schmand_light',200), Z('110 g','Erythrit','erythrit','erythrit',110), Z('2 TL','Backpulver','backpulver','backpulver',0)],
  ex=['1 TL Vanilleextrakt, ½ TL Zimt, 1 Prise Salz'], exnut=[],
  intro='Birnen stehen immer ein bisschen im Schatten vom Apfel, dabei machen sie Kuchen viel saftiger. Hier liegen sie auf einem weichen Rührteig unter einem cremigen Schmandguss, der im Ofen goldgelb stockt: {k} kcal und {p} g Eiweiß pro Stück statt 340 für ein Stück Birnen-Schmand-Kuchen vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Springform (26 cm) mit Backpapier auslegen. Die Birnen schälen, entkernen und in Spalten schneiden.',
            'Butter und 90 g Erythrit cremig rühren, 3 Eier und den Skyr unterrühren. Mehl, Backpulver, Zimt und Salz kurz unterheben und den Teig in die Form geben.',
            'Die Birnenspalten im Kreis darauflegen und 25 Minuten backen.',
            'Schmand, 1 Ei, 20 g Erythrit und Vanille verrühren, darübergießen und weitere 20 Minuten backen, bis der Guss fest ist. Auskühlen lassen und in 12 Stücke schneiden.'],
  frage='Obstkuchen: Team Apfel oder Team Birne?', tags='#birnenkuchen #schmandkuchen #backen #obstkuchen #fitmitkev', name='Birnen-Schmandkuchen', menge='12 Stücke, Springform 26 cm', emo='🍐',
  z="A round homemade pear custard cake on a flat white cake plate"+_RZ+": soft golden baked pear wedges lie like a star inside a smooth creamy pale yellow baked sour cream custard with light golden brown spots, a golden brown cake rim runs around it, one wedge is cut out of the front. This wedge stands on a small white plate in front and shows a thick soft golden yellow sponge at the bottom and above it juicy pear pieces in the creamy pale custard. A fork lies on the plate."+_HE),
 PizzaBroetchen=_rep('g117','PizzaBroetchen', hook='Für den Samstagabend:', tags='#pizzabrötchen #pizza #skyrteig #highprotein #fitmitkev',
  intro='Samstagabend und keiner will groß kochen? Diese Brötchen bestehen aus Mehl und Skyr, werden aufgeschnitten und mit Tomatensoße, Salami und Mozzarella überbacken. Der Teig ist in 5 Minuten geknetet, den Rest macht der Ofen: {k} kcal und {p} g Eiweiß für 2 Pizzabrötchen statt 620 für zwei Pizzabrötchen vom Bäcker!',
  z="Eight halved round homemade bread rolls, baked open-faced like small pizzas, lie on a light wooden board in the right two thirds of the picture: each half is topped with red tomato sauce, two thin round slices of salami and bubbling melted white mozzarella with golden brown spots, sprinkled with dried oregano. One half in front is broken in two and shows the fluffy white crumb with a string of melted cheese."+_HE),
 DanySahne=dict(key='DanySahne', suess=True, hook='Mit dicker Sahnehaube:', titel=['DANY-SAHNE-','PUDDING'], portion='pro Schälchen', anzahl=4, vs=260,
  zutaten=[Z('500 ml','Milch (1,5 %)','milch','milch',500), Z('1 Päckchen','Schokopudding-Pulver','backkakao','puddingpulver',37), Z('10 g','Backkakao','backkakao','kakao',10), Z('40 g','Erythrit','erythrit','erythrit',40),
           Z('150 g','Skyr','skyr','skyr',150), Z('50 ml','Schlagsahne','sahne','sahne',50)],
  ex=['1 TL Vanilleextrakt'], exnut=[],
  intro='Den Becher mit der weißen Haube kennt jeder aus dem Kühlregal. Zu Hause kochst du den Schokopudding in fünf Minuten selbst, und obendrauf kommt eine Haube aus etwas Sahne und viel Skyr, die trotzdem luftig bleibt: {k} kcal und {p} g Eiweiß pro Schälchen statt 260 für die gleiche Menge aus dem Becher!',
  schritte=['Puddingpulver, Kakao und 30 g Erythrit mit 6 EL Milch glatt rühren. Die restliche Milch aufkochen, vom Herd nehmen, das Pulver einrühren und 1 Minute köcheln lassen.',
            'Den Pudding in 4 Schälchen füllen und mindestens 2 Stunden kalt stellen.',
            'Die Sahne steif schlagen. Skyr, 10 g Erythrit und Vanille glatt rühren und die Sahne vorsichtig unterheben.',
            'Die Haube dick auf den kalten Pudding setzen und mit etwas Kakao bestäuben.'],
  frage='Erst die Sahne löffeln oder alles auf einmal?', tags='#schokopudding #dessert #pudding #nostalgie #fitmitkev', name='Schokopudding mit Sahnehaube wie Dany Sahne', menge='4 Schälchen', emo='🍫',
  z="Two round white porcelain dessert bowls stand close together in the right half of the picture, each one is filled level with smooth shiny dark brown chocolate pudding and topped with a thick fluffy layer of softly whipped white cream, lightly dusted with cocoa powder. A silver teaspoon stands in the front bowl, it has dug an opening into the front, the opening shows the dark smooth pudding below the white cream."+_HE),
 PuereeAuflauf=dict(key='PuereeAuflauf', suess=False, hook='Unten Hack, oben Püree:', titel=['HACK-PÜREE-','AUFLAUF'], portion='pro Portion', anzahl=4, vs=750,
  zutaten=[Z('800 g','Kartoffeln','kartoffeln','kartoffeln',800), Z('500 g','Rinderhack (5 % Fett)','rinderhack','hack',500), Z('200 g','Karotten','karotten','karotten',200), Z('150 g','Erbsen (TK)','erbsen','erbsen',150),
           Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('2 EL','Tomatenmark','tomatenmark','tomatenmark',30), Z('100 ml','Milch (1,5 %)','milch','milch',100), Z('60 g','Käse light (gerieben)','reibekaese_light','reibekaese',60)],
  ex=['200 ml Gemüsebrühe','Muskat, Paprikapulver, Salz, Pfeffer'], exnut=[],
  intro='Hackfleisch, Erbsen und Möhren unter einer dicken Haube aus Kartoffelpüree: Mehr Hausmannskost geht kaum. Im Ofen wird die Haube oben knusprig, darunter bleibt alles saftig, und jeder am Tisch will Nachschlag: {k} kcal und {p} g Eiweiß pro Portion statt 750 mit gemischtem Hack, Butter und Sahne!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Kartoffeln schälen, in Stücke schneiden und 20 Minuten in Salzwasser weich kochen.',
            'Zwiebel und Karotten klein würfeln. Das Hack in einer beschichteten Pfanne krümelig braten, das Gemüse dazugeben und 5 Minuten mitbraten.',
            'Tomatenmark kurz mitrösten, Brühe und Erbsen dazugeben, würzen, 5 Minuten einkochen lassen und in eine Auflaufform (20 × 30 cm) geben.',
            'Die Kartoffeln mit Milch, Muskat und Salz stampfen, auf dem Hack verteilen und mit einer Gabel Rillen ziehen. Mit Käse bestreuen und 25 Minuten goldbraun überbacken.'],
  frage='Kartoffelpüree: fein gestampft oder mit Stückchen?', tags='#hackauflauf #kartoffelpüree #hausmannskost #auflauf #fitmitkev', name='Hack-Auflauf mit Püreehaube', menge='4 Portionen, Auflaufform 20 × 30 cm', emo='🥔',
  z="One single large white rectangular ceramic casserole dish with a smooth complete white rim"+_RZ+", filled with browned minced beef with small orange carrot cubes and green peas in brown gravy, covered with a very thick fluffy layer of creamy mashed potatoes with golden brown baked ridges and a little melted cheese. A large silver serving spoon lifts one portion out of the front corner and shows both layers: minced beef with carrots and peas below, thick creamy mashed potato on top."+_HE),
 Bifteki=dict(key='Bifteki', suess=False, hook='Mit Käse in der Mitte:', titel=['BIFTEKI','MIT FETA'], portion='pro Portion', anzahl=4, vs=900,
  zutaten=[Z('500 g','Rinderhack (5 % Fett)','rinderhack','hack',500), Z('150 g','Feta light','feta_light','feta',150), Z('160 g','Reis','reis','reis',160), Z('250 g','Skyr','skyr','skyr',250),
           Z('½ Stück','Salatgurke','salatgurke','gurke',200), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('1 Stück','Ei','ei','ei',st=1), Z('40 g','Semmelbrösel','semmelbroesel','semmelbroesel',40)],
  ex=['2 Zehen Knoblauch, 1 TL Oregano, 1 TL Öl','½ Bund Petersilie, Paprikapulver, Salz, Pfeffer'], exnut=[(36,0,0,4)],
  intro='Das Schönste an Bifteki ist der Moment beim Anschneiden, wenn der Feta zum Vorschein kommt. Zu Hause klappt das mit magerem Rinderhack genauso gut, das Zaziki wird mit Skyr angerührt, und der Teller ist trotzdem voll: {k} kcal und {p} g Eiweiß pro Portion statt 900 im Restaurant!',
  schritte=['Den Reis nach Packung kochen. Die Gurke raspeln, salzen, gut ausdrücken und mit Skyr, 1 gepressten Knoblauchzehe, Salz und Pfeffer zu Zaziki verrühren.',
            'Hack, fein gewürfelte Zwiebel, Ei, Semmelbrösel, Oregano, Paprikapulver, Salz, Pfeffer und den restlichen Knoblauch verkneten. Den Feta in 8 Stifte schneiden.',
            'Aus dem Hack 8 flache Fladen formen, je einen Feta-Stift darin einschließen und die Ränder gut zudrücken.',
            'Im Öl in einer beschichteten Pfanne bei mittlerer Hitze 10–12 Minuten rundherum durchbraten. Mit Reis und Zaziki servieren und mit Petersilie bestreuen.'],
  frage='Was bestellt ihr beim Griechen immer?', tags='#bifteki #griechisch #feta #hackfleisch #fitmitkev', name='Bifteki mit Feta, Reis und Zaziki', menge='4 Portionen, 8 Stück', emo='🇬🇷',
  z="One large oval flat white plate"+_RZ+": two thick oval Greek minced beef patties (bifteki), evenly golden brown fried, the front one is cut in half and shows juicy brown meat with a thick white creamy feta cheese core. Beside them fluffy white rice and a small white porcelain bowl with creamy white tzatziki with cucumber, sprinkled with chopped green parsley. A fork rests on the edge of the plate."+_HE),
 Biskuitrolle=dict(key='Biskuitrolle', suess=True, hook='Für die Sonntagstafel:', titel=['ERDBEER-','BISKUITROLLE'], portion='pro Scheibe', anzahl=10, vs=290,
  zutaten=[Z('4 Stück','Eier','eier','ei',st=4), Z('100 g','Dinkelmehl','dinkelmehl','dinkelmehl',100), Z('100 g','Erythrit','erythrit','erythrit',100), Z('250 g','Skyr','skyr','skyr',250),
           Z('150 g','Frischkäse light','frischkaese_light','frischkaese',150), Z('100 g','Erdbeer-Fruchtaufstrich','erdbeer_fruchtaufstrich','fruchtaufstrich',100), Z('1 Päckchen','Sofort-Gelatine','gelatine','gelatine',15), Z('1 TL','Backpulver','backpulver','backpulver',0)],
  ex=['1 TL Vanilleextrakt, 1 Prise Salz','1 TL Puder-Erythrit zum Bestäuben'], exnut=[],
  intro='Biskuitrolle kam früher auf den Tisch, wenn sich Besuch angemeldet hatte. Der Teig braucht nur 10 Minuten im Ofen, wird warm aufgerollt und bekommt dann eine dicke Creme aus Skyr und Frischkäse mit einem roten Streifen Erdbeere: {k} kcal und {p} g Eiweiß pro Scheibe statt 290 mit Schlagsahne!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein Backblech mit Backpapier auslegen. Die Eier mit 80 g Erythrit und Salz 6 Minuten schaumig schlagen, Mehl und Backpulver vorsichtig unterheben.',
            'Den Teig auf dem Blech (30 × 35 cm) glatt streichen und 9–10 Minuten hell backen. Auf ein feuchtes Tuch stürzen, das Papier abziehen, warm mit dem Tuch aufrollen und auskühlen lassen.',
            'Skyr, Frischkäse, 20 g Erythrit und Vanille verrühren und die Sofort-Gelatine einrühren, bis die Creme fest wird.',
            'Die Rolle öffnen, erst den Fruchtaufstrich, dann die Creme daraufstreichen und wieder aufrollen. 2 Stunden kalt stellen, mit Puder-Erythrit bestäuben und in 10 Scheiben schneiden.'],
  frage='Biskuitrolle: mit Erdbeere, Zitrone oder Schoko?', tags='#biskuitrolle #erdbeer #backen #sonntagskuchen #fitmitkev', name='Erdbeer-Biskuitrolle in leicht', menge='10 Scheiben', emo='🍓',
  z="A homemade Swiss roll cake on a long flat white plate"+_RZ+": a thin light golden yellow sponge is rolled up in a wide spiral with a very thick fluffy white cream and a thin layer of red strawberry jam, the spiral has two full turns, the outside is lightly dusted with white powder. Two thick round slices are cut off and lie in front of the roll, they show the spiral of yellow sponge, thick white cream and red strawberry jam."+_HE),
 PfirsichMelba=dict(key='PfirsichMelba', suess=True, hook='Der Eisbecher als Kuchen:', titel=['PFIRSICH-MELBA-','SCHNITTEN'], portion='pro Stück', anzahl=16, vs=320,
  zutaten=[Z('1 Dose','Pfirsiche (480 g)','pfirsichhaelften','pfirsiche_dose',480), Z('250 g','Himbeeren (TK)','himbeeren','himbeeren',250), Z('600 g','Skyr','skyr','skyr',600), Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200),
           Z('120 g','Dinkelmehl','dinkelmehl','dinkelmehl',120), Z('3 Stück','Eier','eier','ei',st=3), Z('120 g','Erythrit','erythrit','erythrit',120), Z('6 Blatt','Gelatine','gelatine','gelatine',10)],
  ex=['2 EL Öl, 50 ml Milch (1,5 %)','1 EL Speisestärke, 2 TL Backpulver, 1 TL Vanilleextrakt'], exnut=[(180,0,0,20),(24,1.7,2.4,0.8),(35,0,8.5,0)],
  intro='Pfirsich Melba war früher der Eisbecher für besondere Tage: Pfirsich, Vanille und Himbeersoße. Genau diese drei gibt es jetzt als Schnitte vom Blech, mit einem weichen Boden und einer dicken Vanillecreme dazwischen: {k} kcal und {p} g Eiweiß pro Stück statt 320 mit Schlagsahne!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Eier mit 60 g Erythrit schaumig schlagen, Öl und Milch unterrühren, Mehl und Backpulver unterheben. In einer mit Backpapier ausgelegten Form (30 × 20 cm) 15 Minuten backen und auskühlen lassen.',
            'Die Gelatine einweichen. Skyr, Frischkäse, 50 g Erythrit und Vanille glatt rühren. Die Gelatine auflösen, erst 3 EL Creme einrühren, dann alles vermischen und auf den Boden streichen.',
            'Die abgetropften Pfirsiche in Spalten schneiden, auf die Creme legen und 2 Stunden kalt stellen.',
            'Himbeeren mit 10 g Erythrit aufkochen, die in 2 EL kaltem Wasser angerührte Stärke einrühren, abkühlen lassen und über die Pfirsiche ziehen. Noch 1 Stunde kalt stellen und in 16 Stücke schneiden.'],
  frage='Welchen Eisbecher habt ihr als Kind immer bestellt?', tags='#pfirsichmelba #blechkuchen #himbeeren #nostalgie #fitmitkev', name='Pfirsich-Melba-Schnitten vom Blech', menge='1 Form 30 × 20 cm, 16 Stücke', emo='🍑',
  z="Square pieces of a chilled peach cheesecake tray bake: one single thin light yellow sponge base, above it one single high solid layer of smooth snow white vanilla cream, on top a layer of shiny orange yellow peach slices covered with glossy bright red raspberry sauce that runs down the sides. One big square piece stands on a small white plate in the foreground and shows the two layers from the side. Directly behind it three more pieces stand close together on a flat white rectangular plate. A fork lies on the front plate."+_HE),
 KaesekuchenOats=dict(key='KaesekuchenOats', suess=True, hook='Für den Sonntagmorgen:', titel=['KÄSEKUCHEN-','OATS'], portion='pro Portion', anzahl=1, vs=620,
  zutaten=[Z('50 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',50), Z('150 g','Skyr','skyr','skyr',150), Z('100 ml','Milch (1,5 %)','milch','milch',100), Z('50 g','Frischkäse light','frischkaese_light','frischkaese',50),
           Z('100 g','Himbeeren (TK)','himbeeren','himbeeren',100), Z('15 g','Erythrit','erythrit','erythrit',15), Z('1 Stück','Butterkeks','butterkekse','butterkeks',st=1)],
  ex=['1 TL Vanilleextrakt, 1 Prise Salz'], exnut=[],
  intro='Heute Abend fünf Minuten rühren, morgen früh Käsekuchen frühstücken: Haferflocken, Skyr und Frischkäse ziehen über Nacht zu einer dicken Creme, dazu kommen Himbeeren und obendrauf ein zerbröselter Butterkeks. {k} kcal und {p} g Eiweiß hat die Portion statt 620 für zwei Stücke Käsekuchen!',
  schritte=['Haferflocken, Skyr, Milch, Frischkäse, Erythrit, Vanille und Salz in einer Schüssel cremig verrühren.',
            'Die Hälfte der gefrorenen Himbeeren unterheben, die andere Hälfte darauf verteilen.',
            'Zugedeckt über Nacht in den Kühlschrank stellen.',
            'Am Morgen umrühren und den Butterkeks darüberbröseln.'],
  frage='Frühstück: am Abend vorbereiten oder morgens frisch?', tags='#overnightoats #käsekuchen #frühstück #himbeeren #fitmitkev', name='Himbeer-Käsekuchen-Overnight-Oats', menge='1 Portion', emo='😋',
  z="One round white porcelain bowl stands in the right half of the picture, filled with thick creamy overnight oats, on top bright red raspberries with a little red raspberry juice, a thick dollop of white cream cheese cream and coarse golden biscuit crumbs. A spoon with one scoop of the creamy oats rests in the bowl."+_HE),
 Reispfanne=_rep('g98','Reispfanne', hook='Nur eine Pfanne:', tags='#reispfanne #hackfleisch #paprika #abendessen #fitmitkev', name='Paprika-Hack-Reis-Pfanne', menge='4 Portionen', emo='🌶️',
  z="A black frying pan"+_RZ+", filled with orange red tomato rice mixed with browned crumbly minced beef and many red bell pepper cubes, a little melted golden cheese and chopped green parsley on top. A wooden spoon rests in the pan."+_HE),
)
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
PLURAL={'SkyrBagels','Haferkekse','PizzaBroetchen','PfirsichMelba','KaesekuchenOats','Bifteki'}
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
