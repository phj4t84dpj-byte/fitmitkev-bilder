# -*- coding: utf-8 -*-
# G138 – Mo 28.12.2026, Hauptseite: 19 Rezept-Boards im Raster mit 20 Bildern (14:00 = Buch-Bild B1, 16:50 = Reel).
# Herzhaft (sechs Hauptgerichte, davon vier Aufläufe): Cheeseburger-Auflauf, Hähnchen-Käse-Taschen, Gyros-Kartoffel-Auflauf, Hot-Dog-Auflauf,
#   K1 Pizza-Nudelauflauf (30-Tage-Plan, Tag 17, S. 193–195), Herzhafte Pfannkuchen (TEST: herzhaft am späten Abend, 21:15);
#   dazu TEST Gefüllte Eier, Eiweißbrot und der Buch-Platz 19:45 Laugenkonfekt mit Käse (Festtagsküche, S. 37).
# Silvester: Fanta-Kuchen, Berliner-Bowl, Gefüllte Eier, Hähnchen-Käse-Taschen, Schmalzkuchen, Kalter Hund, Hot-Dog-Auflauf, Laugenkonfekt.
# Bewährte Treffer mit neuem Foto (alle zuletzt am oder vor dem 14.12.): Pingui-Bowl, Eiweißbrot, Zitronenkuchen ohne Mehl, Fanta-Kuchen,
#   Bounty-Kuchen, Schmalzkuchen, Kalter Hund mit Skyr, Herzhafte Pfannkuchen; dazu Cheeseburger-Auflauf, Gyros-Auflauf, Stracciatella, Rotkäppchen.
# Neu: Berliner-Bowl, Gefüllte Eier, Hähnchen-Käse-Taschen, Skyr-Käsekuchen aus 4 Zutaten (USA-TEST), Hot-Dog-Auflauf.
# Nicht genommen, weil zweimal ohne Treffer gelaufen: Toffifee-Bowl, Hanuta-Bowl, Mandarinen-Schmand-Kuchen, Donauwelle vom Blech.
# Regeln: kein Plätzchen-Beitrag, lange Zeiten nie hervorheben, kein Dessert im Glas, nicht die 10 Test-Gerichte von Mo (T121–T130).
import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE='G138'
NUT.setdefault('camembert_light',(215,23,0.5,13)); NUT.setdefault('lebkuchen',(390,6,68,10)); NUT.setdefault('sekt',(75,0.2,1.5,0)); NUT.setdefault('raclette',(345,24,0.5,27.5))
NUT.setdefault('rinderhuefte',(115,22,0,3))
PIECE.setdefault('goetterspeise_beutel',(12,(40,9,0.5,0)))
_META={}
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
 PinguiBowl=_rep('g116','PinguiBowl',hook='Direkt aus dem Kühlschrank:',
  intro='Der Riegel aus dem Kühlregal als Bowl nur für dich: unten ein saftiger Schoko-Biskuit, darauf eine dicke weiße Milchcreme aus Skyr und Vanille, obendrauf eine knackige Schokoschicht. Gut gekühlt schmeckt sie am besten: {k} kcal und {p} g Eiweiß die ganze Bowl statt 560 für 4 Pingui!',
  prompt=_BOWL+"filled with three clear layers: a dark chocolate sponge layer at the bottom, a very thick smooth snow-white milk cream layer in the middle and a thin glossy dark chocolate layer on top, a plain teaspoon has taken one scoop out of the front right corner and rests inside the dish, the opening clearly showing the white cream and the dark sponge, the white ceramic dish is completely intact with a clean unbroken rim all around, no nuts, no berries, no sprinkles."),
 Eiweissbrot=_rep('g122','Eiweissbrot',hook='Nur verrühren und backen:',
  intro='Brot backen ohne Mehl und ohne Kneten: körnigen Frischkäse, Eier, Haferflocken und Kerne verrühren, ab in die Kastenform, fertig. Außen knusprig, innen saftig, und im Kühlschrank hält es sich mehrere Tage: {k} kcal und {p} g Eiweiß pro Scheibe statt 190 für eine dicke Scheibe Körnerbrot mit Butter, die nur 5 g Eiweiß hat!',
  prompt="A rectangular loaf of homemade grainy protein bread lying on a light wooden cutting board"+FORM.replace('dish','board')+"a golden brown crust topped with green pumpkin seeds, half of the loaf cut into five slices fanned out in front clearly showing the moist light crumb with visible oats and linseeds, one slice lying on a small white plate spread with white cream cheese and topped with thin cucumber slices, a bread knife lying beside the board, no butter, no jam, no cold cuts, no cheese slices."),
 Zitronenkuchen=_rep('g123','Zitronenkuchen',hook='Eine Schüssel, 6 Zutaten:',
  prompt="A round golden yellow lemon almond cake about 5 cm tall standing on a round white cake plate"+FORM.replace('dish','plate')+"the top covered with thick white lemon icing and fine yellow lemon zest, three slices cut, one slice lying on its side on a small white plate in front clearly showing the moist yellow almond crumb, a plain cake fork beside the small plate, half a lemon lying beside the cake plate, no berries, no cream, no powdered sugar, no mint."),
 FantaKuchen=_rep('g122','FantaKuchen',hook='Für die Silvester-Party:',
  intro='Der Fanta-Kuchen vom Kindergeburtstag passt genauso gut auf das Silvester-Buffet: ein lockerer Rührteig mit Orangenlimo, darauf eine dicke weiße Creme, Mandarinen und ein Hauch Zimt. Ein ganzes Blech für alle, am Vortag gebacken. Bei mir mit Zero-Limo und Skyr statt Sahne und Schmand: {k} kcal pro Stück statt 300 vom Bäcker!',
  frage='Fanta-Kuchen: Gab es den bei euch auch auf jeder Feier?', tags='#fantakuchen #blechkuchen #silvester #backen #fitmitkev',
  prompt="Six squares of German Fanta sheet cake (Fantakuchen) arranged in two rows on a white rectangular serving platter"+FORM.replace('dish','platter')+"each square with a light golden sponge base, a thick smooth white cream layer and orange mandarin segments on top dusted with a little cinnamon, one square lying on a small white plate in front with a plain cake fork, clearly showing the sponge and the thick cream from the side, no chocolate, no sprinkles, no candles."),
 BountyKuchen=_rep('g123','BountyKuchen',hook='Schmeckt wie der Riegel:',
  prompt="A rectangular chocolate coconut sheet cake cut into squares lying on a light wooden board"+FORM.replace('dish','board')+"three squares stacked like stairs at the front right clearly showing from the side a dark chocolate sponge base, a thick snow-white coconut cream layer and a thin glossy dark chocolate top sprinkled with white coconut flakes, a small white bowl of coconut flakes beside the board, a plain cake fork lying in front, no nuts, no berries, no whole coconut."),
 BerlinerBowl=dict(key='BerlinerBowl', suess=True, hook='Silvester ohne Fritteuse:', titel=['BERLINER-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=560,
  zutaten=[Z('1 Stück','Ei','ei','ei',st=1), Z('35 g','Dinkelmehl','dinkelmehl','dinkelmehl',35), Z('100 g','Skyr','skyr','skyr',100), Z('30 ml','Milch (1,5 %)','milch','milch',30),
           Z('20 g','Erythrit','erythrit','erythrit',20), Z('5 g','Butter','butter','butter',5), Z('30 g','Himbeer-Fruchtaufstrich','fruchtaufstrich','fruchtaufstrich',30)],
  ex=['½ TL Backpulver, 1 TL Vanilleextrakt, 1 Prise Salz','1 TL Puder-Erythrit zum Bestäuben'], exnut=[],
  intro='Ein Berliner gehört zu Silvester wie das Feuerwerk. Hier kommt er als warme Bowl nur für dich: fluffiger Vanilleteig aus dem Ofen, in der Mitte ein Kern aus Himbeer-Fruchtaufstrich, obendrauf Puder wie beim Bäcker. Ganz ohne Hefe und ohne Fritteuse: {k} kcal und {p} g Eiweiß die ganze Bowl statt 560 für zwei Berliner vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Die Butter schmelzen.',
            'Ei, Mehl, Skyr, Milch, Erythrit, Butter, Backpulver, Vanille und Salz direkt in einer kleinen Auflaufform (15 × 10 cm) glatt rühren.',
            'Den Fruchtaufstrich als großen Klecks in die Mitte setzen und leicht in den Teig drücken.',
            '15–18 Minuten backen, bis der Teig goldgelb ist. Kurz abkühlen lassen und mit Puder-Erythrit bestäuben.'],
  frage='Berliner: mit Marmelade, mit Pflaumenmus oder mit Eierlikör?', tags='#berliner #krapfen #bowl #silvester #fitmitkev', name='Berliner-Bowl nur für dich', menge='1 Bowl, kleine Auflaufform 15 × 10 cm', emo='🎆',
  prompt=_BOWL+"filled with a fluffy golden yellow baked vanilla sponge, the surface generously dusted with white powdered sugar, a plain teaspoon has taken one scoop out of the middle and rests inside the dish, the opening clearly showing a core of glossy dark red raspberry jam inside the light yellow sponge, the white ceramic dish is completely intact with a clean unbroken rim all around, no berries, no cream, no chocolate, no sprinkles."),
 GefuellteEier=dict(key='GefuellteEier', suess=False, hook='Vom Silvester-Buffet:', titel=['GEFÜLLTE','EIER'], portion='pro Hälfte', anzahl=12, vs=100,
  zutaten=[Z('6 Stück','Eier','eier','ei',st=6), Z('60 g','Frischkäse light','frischkaese_light','frischkaese',60), Z('40 g','Skyr','skyr','skyr',40), Z('2 TL','Senf','senf','senf',10),
           Z('2 Stück','Gewürzgurken','gewuerzgurken','gurken',40), Z('½ Bund','Schnittlauch','schnittlauch','schnittlauch',0), Z('1 TL','Paprikapulver','paprikapulver','paprikapulver',0)],
  ex=['Salz, Pfeffer'], exnut=[],
  intro='Gefüllte Eier standen früher auf jedem Buffet, meistens mit viel Mayonnaise. Meine Füllung besteht aus Eigelb, Frischkäse, Skyr und Senf: genauso cremig, schnell gemacht und gut vorzubereiten für Silvester. {k} kcal und {p} g Eiweiß pro Hälfte statt 100 für ein gefülltes Ei mit Mayonnaise!',
  schritte=['Die Eier 10 Minuten hart kochen, abschrecken, pellen und längs halbieren.',
            'Die Eigelbe herauslösen und mit Frischkäse, Skyr, Senf, Salz und Pfeffer zu einer glatten Creme zerdrücken oder pürieren.',
            'Die Gewürzgurken fein würfeln und die Hälfte unter die Creme rühren.',
            'Die Creme mit einem Spritzbeutel oder Teelöffel in die Eihälften füllen. Mit Paprikapulver, Schnittlauchröllchen und den restlichen Gurkenwürfeln bestreuen.'],
  frage='Gefüllte Eier: Standen die bei euch früher auch auf jedem Buffet?', tags='#gefüllteeier #fingerfood #silvester #partybuffet #fitmitkev', name='Gefüllte Eier in leicht', menge='12 Hälften', emo='🥚',
  prompt="Twelve stuffed egg halves arranged in a circle on a round white serving platter"+FORM.replace('dish','platter')+"each hard-boiled egg white half filled with a piped swirl of pale yellow creamy egg yolk filling, sprinkled with red paprika powder, fresh green chive rings and tiny green gherkin cubes, no caviar, no shrimp, no lettuce, no parsley, no tomatoes, no jar."),
 CheeseburgerAuflauf=_rep('g121','CheeseburgerAuflauf',hook='Burger aus der Auflaufform:',
  prompt="A rectangular white ceramic baking dish"+FORM+"filled with a baked cheeseburger pasta casserole: short pasta in a red minced beef tomato sauce under a golden brown melted cheese crust, topped with many green pickle slices and a zigzag of light pink burger sauce, one portion scooped out onto a white plate in front clearly showing the pasta, the meat sauce and long cheese strings, a plain fork beside the plate, no lettuce, no burger buns, no fries, no sesame seeds."),
 HaehnchenTaschen=dict(key='HaehnchenTaschen', suess=False, hook='Fingerfood für Silvester:', titel=['HÄHNCHEN-KÄSE-','TASCHEN'], portion='pro Tasche', anzahl=8, vs=380,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('250 g','Skyr','skyr','skyr',250), Z('250 g','Hähnchenbrust','haehnchenbrust','haehnchen',250), Z('100 g','Frischkäse light','frischkaese_light','frischkaese',100),
           Z('80 g','Reibekäse light','reibekaese_light','reibekaese',80), Z('1 Stück','Rote Paprika','rote_paprika','paprika_st',st=1), Z('1 Stück','Ei','ei','ei',st=1), Z('1 Päckchen','Backpulver','backpulver','backpulver',15)],
  ex=['1 TL Öl, Salz, Pfeffer, 1 TL Paprikapulver'], exnut=[[40,0,0,4.5]],
  intro='Außen goldbraun, innen Hähnchen, Paprika und geschmolzener Käse: Diese Taschen aus Skyr-Teig isst man aus der Hand, warm oder kalt. Der Teig braucht keine Hefe und keine Gehzeit, also genau richtig für das Silvester-Buffet oder einen Filmabend: {k} kcal und {p} g Eiweiß pro Tasche statt 380 für eine Blätterteig-Tasche vom Bäcker!',
  schritte=['Die Hähnchenbrust in kleine Würfel schneiden und im Öl 5 Minuten rundum anbraten. Mit Salz, Pfeffer und Paprikapulver würzen und kurz abkühlen lassen.',
            'Die Paprika fein würfeln. Hähnchen, Paprika, Frischkäse und Reibekäse verrühren.',
            'Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Mehl, Skyr, Backpulver und ½ TL Salz zu einem glatten Teig kneten, in 8 Stücke teilen und jedes zu einem Kreis (ca. 14 cm) ausrollen.',
            'Je 2 EL Füllung auf eine Hälfte geben, zuklappen und den Rand mit einer Gabel fest andrücken. Mit verquirltem Ei bestreichen und 18–20 Minuten goldbraun backen.'],
  frage='Fingerfood für Silvester: lieber warm aus dem Ofen oder kalt vom Buffet?', tags='#fingerfood #silvester #partysnack #hähnchen #fitmitkev', name='Hähnchen-Käse-Taschen aus Skyr-Teig', menge='8 Stück', emo='🥟',
  prompt="Six golden brown baked half-moon shaped savory hand pies with crimped fork-pressed edges and a shiny egg-washed surface lying on a white rectangular serving platter"+FORM.replace('dish','platter')+"one hand pie broken in half in front on a small white plate clearly showing the filling of small white chicken pieces, red bell pepper cubes and melted creamy cheese, no dip, no lettuce, no sesame seeds, no herbs, no sauce."),
 SkyrKaesekuchen=dict(key='SkyrKaesekuchen', suess=True, hook='Geht gerade um die Welt:', titel=['SKYR-KÄSEKUCHEN','AUS 4 ZUTATEN'], portion='pro Stück', anzahl=8, vs=320,
  zutaten=[Z('750 g','Skyr','skyr','skyr',750), Z('4 Stück','Eier','eier','ei',st=4), Z('1 Päckchen','Vanillepuddingpulver','vanillepudding_pulver','puddingpulver',37), Z('80 g','Erythrit','erythrit','erythrit',80)],
  ex=[], exnut=[],
  intro='Dieser Käsekuchen geht gerade um die Welt, weil er so einfach ist: Skyr, Eier, Puddingpulver und etwas Süße verrühren, in die Form gießen, backen. Kein Boden, keine Butter, kein Mehl, und innen cremig wie beim Bäcker: {k} kcal und {p} g Eiweiß pro Stück statt 320 für ein Stück Käsekuchen vom Bäcker!',
  schritte=['Den Ofen auf 170 °C Ober-/Unterhitze vorheizen und eine Springform (20 cm) mit Backpapier auslegen.',
            'Skyr, Eier, Puddingpulver und Erythrit mit dem Schneebesen glatt rühren, bis keine Klümpchen mehr zu sehen sind.',
            'Die Masse in die Form gießen und 45–50 Minuten backen, bis die Oberfläche goldgelb ist und die Mitte nur noch leicht wackelt.',
            'Im ausgeschalteten Ofen bei leicht geöffneter Tür abkühlen lassen, dann mindestens 3 Stunden kalt stellen.'],
  frage='Käsekuchen: mit Boden oder ohne?', tags='#käsekuchen #skyr #ohneboden #einfachbacken #fitmitkev', name='Skyr-Käsekuchen aus 4 Zutaten', menge='8 Stücke, Springform 20 cm', emo='🍰',
  prompt="A round crustless baked cheesecake about 5 cm tall with a smooth golden yellow top and slightly darker golden brown edges standing on a round white cake plate"+FORM.replace('dish','plate')+"one slice cut out and lying on its side on a small white plate in front clearly showing the creamy dense white inside without any crust or base, a plain cake fork beside the small plate, no berries, no powdered sugar, no cream, no biscuit base, no fruit."),
 Schmalzkuchen=_rep('g113','Schmalzkuchen',hook='Für die Silvester-Nacht:',
  intro='Schmalzkuchen kennst du von der Kirmes: kleine goldbraune Teigkissen, dick mit Puder bestäubt. In vielen Familien gehören sie zu Silvester genauso dazu wie Berliner. Meine kommen aus dem Ofen statt aus dem Fett, der Quark-Teig ist in 5 Minuten geknetet: {k} kcal pro Stück statt 50 für die frittierten vom Stand!',
  frage='Silvester: Berliner, Mutzen oder Schmalzkuchen?', tags='#schmalzkuchen #silvester #ohnefritteuse #kirmes #fitmitkev',
  prompt="A wide shallow white bowl piled high with many small golden brown diamond-shaped puffy pillows of baked dough (German Schmalzkuchen, bite-sized puffy pastry pieces), generously dusted with white powdered sugar"+FORM.replace('dish','bowl')+"a few pieces have fallen onto the table in front of the bowl, one of them torn open showing the soft light inside, a small fine sieve with powdered sugar lying beside the bowl, no jam, no chocolate, no cinnamon sticks, no paper bag."),
 GyrosAuflauf=_rep('g119','GyrosAuflauf',hook='Alles aus einer Form:',
  prompt="A rectangular white ceramic baking dish"+FORM+"filled with a baked casserole of golden potato cubes and spiced golden brown gyros-style chicken strips with red bell pepper pieces and onion rings under melted golden cheese, a large dollop of white tzatziki on one corner of the casserole, one portion served on a white plate in front with a plain fork, a small white bowl of white tzatziki beside the dish, no fries, no pita bread, no lettuce, no olives."),
 KalterHund=_rep('g93','KalterHund',hook='Ohne Backen, ohne Ofen:',name='Kalter Hund mit Skyr',menge='14 Scheiben, Kastenform',emo='🍫',
  intro='Kalter Hund kennt jeder vom Kindergeburtstag, und auf dem Silvester-Buffet ist er als Erstes weg: Butterkekse und eine Schokocreme aus Skyr, Kakao und Zartbitterschokolade, Schicht für Schicht in der Kastenform. Ganz ohne Kokosfett und ohne Backen, am Vortag gemacht: {k} kcal und {p} g Eiweiß pro Scheibe statt 320 für eine Scheibe vom Original!',
  frage='Kalter Hund: Gab es den bei euch früher auch auf jeder Feier?', tags='#kalterhund #kekskuchen #ohnebacken #silvester #fitmitkev',
  prompt="A loaf-shaped German Kalter Hund no-bake chocolate biscuit cake with a smooth dark chocolate coating standing on a light wooden board"+FORM.replace('dish','board')+"five slices cut off and fanned out in front like fallen dominoes, each slice clearly showing many thin horizontal layers of pale rectangular butter biscuits and dark chocolate cream, three whole rectangular butter biscuits lying beside the board, a plain knife beside it, no nuts, no sprinkles, no cream, no coconut."),
 HotDogAuflauf=dict(key='HotDogAuflauf', suess=False, hook='Hot Dog für alle:', titel=['HOT-DOG-','AUFLAUF'], portion='pro Portion', anzahl=4, vs=800,
  zutaten=[Z('4 Stück','Brötchen vom Vortag','broetchen_vom_vortag','broetchen_st',st=4), Z('300 g','Geflügel-Wiener','gefluegel_wiener','gefl_wiener',300), Z('3 Stück','Eier','eier','ei',st=3), Z('200 ml','Milch (1,5 %)','milch','milch',200),
           Z('100 g','Reibekäse light','reibekaese_light','reibekaese',100), Z('80 g','Gewürzgurken','gewuerzgurken','gurken',80), Z('2 EL','Ketchup','ketchup','ketchup',30), Z('1 EL','Senf','senf','senf',15)],
  ex=['2 EL Röstzwiebeln, Salz, Pfeffer, 1 TL Paprikapulver'], exnut=[[115,1.5,8,8.5]],
  intro='Hot Dog, aber als Auflauf für alle: Brötchenwürfel und Geflügel-Wiener in einer würzigen Eiermilch gebacken, darüber Käse, Gewürzgurken, Röstzwiebeln und die typischen Streifen aus Ketchup und Senf. Die Form kommt in die Mitte vom Tisch, und jeder nimmt sich: {k} kcal und {p} g Eiweiß pro Portion statt 800 für zwei Hot Dogs vom Imbiss!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Die Brötchen in Würfel und die Wiener in Scheiben schneiden, beides in einer Auflaufform mischen.',
            'Eier, Milch, Salz, Pfeffer und Paprikapulver verquirlen und gleichmäßig darübergießen. 5 Minuten einziehen lassen.',
            'Den Käse darüberstreuen und 25 Minuten backen, bis die Kruste goldbraun ist.',
            'Die Gurken in Scheiben schneiden und mit den Röstzwiebeln auf dem Auflauf verteilen. Ketchup und Senf in Streifen darüberziehen.'],
  frage='Hot Dog: mit Röstzwiebeln und Gurke oder nur mit Senf?', tags='#hotdog #auflauf #imbiss #einfacherezepte #fitmitkev', name='Hot-Dog-Auflauf', menge='4 Portionen, Auflaufform', emo='🌭',
  prompt="A rectangular white ceramic baking dish"+FORM+"filled with a baked hot dog casserole: golden brown toasted bread cubes and round slices of pink sausages under a melted golden cheese crust, topped with green pickle slices, crispy fried onions and thin zigzag stripes of red ketchup and yellow mustard, one portion scooped out onto a white plate in front with a plain fork, no hot dog buns, no fries, no lettuce, no bottles."),
 PizzaNudelauflauf=dict(key='PizzaNudelauflauf', suess=False, hook='Pizza trifft Auflauf:', titel=['PIZZA-','NUDELAUFLAUF'], portion='pro Portion', anzahl=2, vs=800, fix=(410,32,None,None),
  zutaten=[Z('125 g','Vollkorn-Nudeln','penne','nudeln',125), Z('100 g','Putenschinken','putenschinken','putenschinken',100), Z('100 g','Champignons','champignons','champignons',100), Z('1 kleine','Paprika','rote_paprika','paprika_st',st=1),
           Z('250 g','Passierte Tomaten','passierte_tomaten','tomaten',250), Z('75 g','Skyr','skyr','skyr',75), Z('50 g','Geriebener Käse light','reibekaese_light','reibekaese',50)],
  ex=['Salz, Pfeffer, Oregano, Knoblauchpulver'], exnut=[],
  intro='Vollkornnudeln mit Schinken, Champignons und Paprika in Tomatensoße, mit Käse überbacken.',
  schritte=['Ofen auf 200 °C Ober-/Unterhitze vorheizen. Nudeln in Salzwasser 2 Minuten kürzer als auf der Packung kochen und abgießen.',
            'Champignons in Scheiben, Paprika in Streifen und Schinken in Würfel schneiden.',
            'Passierte Tomaten mit Skyr glatt rühren und mit Salz, Pfeffer, Oregano und Knoblauchpulver würzen.',
            'Nudeln, Schinken, Champignons und Paprika mit der Soße mischen und in eine kleine Auflaufform geben. Käse darüberstreuen und 20 Minuten backen, bis er goldbraun ist.'],
  frage='Pizza oder Nudelauflauf: Was gewinnt bei euch?', tags='#nudelauflauf #pizza #auflauf #familienessen #fitmitkev', name='Pizza-Nudelauflauf', menge='2 Portionen', emo='🍕',
  prompt="A small rectangular white ceramic baking dish"+FORM+"filled with a baked pizza pasta casserole: whole wheat penne in red tomato sauce with pink ham cubes, sliced mushrooms and red bell pepper strips under a golden brown melted cheese crust, sprinkled with dried oregano, one portion served on a white plate in front with a plain fork clearly showing the pasta and long cheese strings, no salami, no olives, no basil leaves, no salad."),
 LaugenkonfektBuch=dict(key='LaugenkonfektBuch', suess=False, hook='1 von 37 aus meinem Buch:', titel=['LAUGENKONFEKT','MIT KÄSE'], portion='pro Stück', anzahl=32, vs=85, fix=(45,3,None,None),
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300), Z('300 g','Skyr','skyr','skyr',300), Z('2 TL','Backpulver','backpulver','backpulver',8), Z('3 EL','Natron (für die Lauge)','natron','natron',0),
           Z('60 g','Reibekäse light','reibekaese_light','reibekaese',60), Z('1 TL','Salz + grobes Salz','salz_grobes_salz','salz',0)],
  ex=[], exnut=[],
  intro='Kleine Laugenhappen mit Käse, aus Skyr-Teig ohne Hefe. Eine ganze Handvoll hat weniger Kalorien als eine Brezel.',
  schritte=['Mehl, Skyr, Backpulver und 1 TL Salz zu einem glatten Teig kneten (bei Bedarf 1–2 EL Wasser ergänzen).',
            'Teig zu 4 Rollen formen und jede in 8 Stücke schneiden.',
            '1 Liter Wasser aufkochen und Natron vorsichtig einrühren (schäumt kurz auf). Die Teiglinge einzeln 30 Sekunden darin baden und mit einer Schaumkelle auf ein Blech mit Backpapier heben.',
            'Mit grobem Salz und Reibekäse bestreuen und bei 200 °C Ober-/Unterhitze 14–16 Minuten goldbraun backen.'],
  frage='Laugengebäck: mit Käse überbacken oder nur mit Salz?', tags='#laugenkonfekt #fingerfood #silvester #festtagsküche #fitmitkev', name='Laugenkonfekt mit Käse', menge='32 Stück', emo='🥨',
  prompt="A round white serving bowl piled with many small bite-sized shiny dark golden brown pretzel nuggets (German Laugenkonfekt) with the typical dark brown lye crust, each topped with melted golden cheese and coarse white salt crystals"+FORM.replace('dish','bowl')+"a few nuggets lying on the table in front of the bowl, one of them torn open showing the soft white inside, no dip, no butter, no pretzels, no beer, no mustard."),
 Stracciatella=_rep('g124','Stracciatella',hook='Wie das Eis, nur als Kuchen:',
  prompt="Four squares of a German stracciatella sheet cake arranged on a white rectangular serving platter"+FORM.replace('dish','platter')+"each square with a thin light golden sponge base and a very thick smooth white vanilla cream layer full of fine dark chocolate shavings, topped with more dark chocolate shavings, one square lying on a small white plate in front with a plain cake fork clearly showing the layers from the side, a few chocolate shavings scattered on the platter, no berries, no cocoa powder, no mint, no cherries."),
 Pfannkuchen=_rep('g123','Pfannkuchen',hook='Abendbrot aus der Pfanne:',
  intro='Herzhafte Pfannkuchen, wie sie früher abends auf den Tisch kamen, nur in leicht: dünn ausgebacken, mit Kochschinken und Käse gefüllt, der in der Pfanne schmilzt, obendrauf frischer Schnittlauch. Zwei Stück pro Teller machen richtig satt: {k} kcal und {p} g Eiweiß pro Portion statt 700 für Pfannkuchen mit Speck und Butter!',
  frage='Pfannkuchen am Abend: süß oder herzhaft?', tags='#pfannkuchen #herzhaft #abendessen #rezept #fitmitkev',
  prompt="A round white dinner plate"+FORM.replace('dish','plate')+"with two golden thin German pancakes rolled up and cut in half diagonally, the four halves stacked with the cut sides facing the viewer clearly showing pink ham and melted yellow cheese inside, sprinkled with fresh chopped green chives, a plain fork lying beside the plate, no salad, no tomatoes, no sauce, no sour cream."),
 Rotkaeppchen=_rep('g114','Rotkaeppchen',hook='Mit rotem Käppchen:', tags='#rotkäppchenkuchen #kirschkuchen #omasrezepte #backen #fitmitkev',
  prompt="One slice of German Rotkäppchen cake standing upright on a small white plate in the front, clearly showing from the side a light and dark marbled sponge base with dark red cherries, a thick white quark cream layer and a glossy bright red cherry jelly glaze on top, behind it the rest of the round cake with the smooth red glazed top standing on a round white cake plate"+FORM.replace('dish','cake plate')+"a plain cake fork beside the small plate, no whipped cream rosettes, no fresh cherries, no chocolate, no mint."),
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
PLURAL={'GefuellteEier','HaehnchenTaschen','Schmalzkuchen','Pfannkuchen'}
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
_SUF=(" Homemade, standing on a light wooden table, behind it a plain warm beige wall with soft golden bokeh fairy lights out of focus, cozy warm winter evening mood, "
 "natural soft warm light, shallow depth of field, professional food photography, realistic, appetizing, slightly imperfect like homemade, already served, no hands, no people, "
 "no text, no packaging, no logos, no fir branches, no Christmas decoration, nothing else on the table, the left third of the table is completely empty, the upper third of the image is plain warm beige background with a few bokeh lights.")
for _k,_r in ALLE.items():
    _r['prompt']=_r['prompt'].replace('glass baking dish','white ceramic baking dish').replace('glass dish','white ceramic dish').replace(P_END,'')
    if 'Homemade, standing' not in _r['prompt']: _r['prompt']=_r['prompt'].rstrip()+_SUF
    assert 'glass' not in _r['prompt'].lower().replace('no glasses','').replace('no glass',''), _k
if __name__=='__main__':
    for k,r in ALLE.items():
        m=macros4(r); t=(r['intro']+' '.join(r['schritte'])).lower()
        fl=[w for w in ('ohne zucker','zuckerfrei','kein zucker','abnehm','glasform','im glas','xylit','usa','amerika','gta','konditor','esn') if w in t]
        print(f"{k:20s} {str(m):22s} vs={r['vs']} {r['portion']:14s} n={r['anzahl']:3} tiles={len(r['zutaten'])} | {NAME[k]} | {MENGE[k]} | {EMO[k]} | hook={r['hook']} | tags={len(r['tags'].split())} {fl or ''}")
        assert len(r['zutaten'])<=8 and (r.get('fix') or m[0]<r['vs']), k
        assert m[0]<=500, k
