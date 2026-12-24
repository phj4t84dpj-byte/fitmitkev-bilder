# -*- coding: utf-8 -*-
# G137 – So 27.12.2026, Hauptseite: 18 Rezept-Boards im Raster mit 19 Bildern (14:00 = MW34, 11:55 bleibt frei für Kevs Buch-Beitrag um 12:00).
# Herzhaft (Go B vom 22.12., sechs am Tag, mindestens 4 Auflauf/Blech): Pizza Hawaii, Gefüllte-Paprika-Auflauf (USA-TEST), Döner-Kuchen,
#   Champignons mit Knoblauchsoße, Käse-Lauch-Auflauf mit Hack, Buch Brühe-Fondue; dazu der TEST Back-Camembert aus dem Raclette-Pfännchen.
# Silvester: Sektkuchen, Back-Camembert-Pfännchen, Mutzen, Zitronencreme, Champignons, Käse-Lauch-Auflauf, Fondue, Philadelphia-Torte.
# Bewährt mit neuem Foto (alle zuletzt am oder vor dem 13.12.): Franzbrötchen, Gewürzkuchen, Raffaello-Bowl, Pizza Hawaii, Mutzen, Döner-Kuchen,
#   Champignons, Schneewittchenkuchen, Philadelphia-Torte, Apfelkuchen ohne Mehl.
# Neu: Monte-Bowl, Bunter-Teller-Kuchen, Sektkuchen, Back-Camembert-Pfännchen, Gefüllte-Paprika-Auflauf, Zitronencreme, Käse-Lauch-Auflauf.
# Regeln: kein Plätzchen-Beitrag, Bowls/Imbiss/Herzhaftes nur bis 18:15 (außer Buch), lange Zeiten nie hervorheben, kein Dessert im Glas,
#   nicht die 10 Test-Gerichte von So (T111–T120), keine Käsespätzle, kein Kartoffelsalat.
import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE='G137'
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
 MonteBowl=dict(key='MonteBowl', suess=True, hook='Wie aus dem Kühlregal:', titel=['MONTE-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=570,
  zutaten=[Z('1 Stück','Ei','ei','ei',st=1), Z('20 g','Dinkelmehl','dinkelmehl','dinkelmehl',20), Z('10 g','Backkakao','backkakao','kakao',10), Z('15 g','Haselnussmus','haselnussmus','haselnussmus',15),
           Z('20 g','Erythrit','erythrit','erythrit',20), Z('50 ml','Milch (1,5 %)','milch','milch',50), Z('150 g','Skyr','skyr','skyr',150), Z('30 g','Frischkäse light','frischkaese_light','frischkaese',30)],
  ex=['½ TL Backpulver, 1 TL Vanilleextrakt'], exnut=[],
  intro='Unten Schoko-Haselnuss, oben Milchcreme: Den Becher aus dem Kühlregal kennt jeder, und einer war nie genug. Hier kommt er als ganze Bowl nur für dich, mit einem warmen Schoko-Haselnuss-Boden aus dem Ofen und einer dicken Milchcreme mit Schoko-Wirbel obendrauf: {k} kcal und {p} g Eiweiß die ganze Bowl statt 570 für zwei große Becher!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Ei, Mehl, 8 g Kakao, Haselnussmus, 15 g Erythrit, Milch und Backpulver direkt in einer kleinen Auflaufform (15 × 10 cm) glatt rühren.',
            '12 Minuten backen und 5 Minuten abkühlen lassen.',
            'Skyr, Frischkäse, das restliche Erythrit und Vanille glatt rühren. 2 EL davon mit dem restlichen Kakao verrühren.',
            'Die helle Creme dick auf den Boden streichen, die dunkle Creme als Kleckse daraufsetzen und mit dem Löffelstiel zu einem Wirbel ziehen.'],
  frage='Monte: erst die helle Creme, erst die Schoko oder alles verrühren?', tags='#monte #bowl #nurfürdich #schokolade #fitmitkev', name='Monte-Bowl nur für dich', menge='1 Bowl, kleine Auflaufform 15 × 10 cm', emo='🤎',
  prompt=_BOWL+"filled with a dark brown moist chocolate hazelnut sponge layer at the bottom and a very thick smooth snow-white milk cream layer on top, the white cream decorated with a large soft swirl of light brown chocolate cream, a plain teaspoon has taken one scoop out of the front corner clearly showing the dark chocolate sponge and the thick white cream layer, no nuts, no chocolate pieces."),
 Franzbroetchen=_rep('g112','Franzbroetchen',hook='Sonntags-Frühstück:',name='Franzbrötchen aus Skyr-Teig',menge='12 Stück',emo='🥐',
  intro='Sonntag, Kaffee, und dazu ein warmes Franzbrötchen wie in Hamburg: Skyr-Teig ohne Hefe, Zimt-Füllung, in der Mitte mit dem Kochlöffel eingedrückt, damit die typische Form entsteht. Ohne Gehzeit, also noch vor dem Frühstück fertig: {k} kcal und {p} g Eiweiß pro Stück statt 380 für das große vom Bäcker!',
  frage='Franzbrötchen: kennt ihr die auch außerhalb von Hamburg?',
  prompt="Five homemade Franzbrötchen (flattened German cinnamon pastries from Hamburg, each one a rolled cinnamon swirl pressed down deeply in the middle so that the layers bulge out on both sides) lying on a round white plate"+FORM.replace('dish','plate')+"golden brown with dark caramelized cinnamon swirls, one lying on top torn open showing soft light layers with dark cinnamon filling, a small white bowl of ground cinnamon beside the plate, no icing, no raisins, no nuts."),
 Gewuerzkuchen=_rep('g121','Gewuerzkuchen',hook='Der Winter-Klassiker:',emo='🤎',
  intro='Omas Gewürzkuchen vom Blech mit Schokoglasur: saftig durch Apfelmus und Skyr, würzig wie Lebkuchen, ohne Butter im Teig. Wer nach den Feiertagen noch Lebkuchengewürz im Schrank hat, weiß jetzt, wohin damit: {k} kcal und {p} g Eiweiß pro Stück statt 300 für den Gewürzkuchen vom Bäcker!',
  prompt="A rectangular German spice sheet cake (Gewürzkuchen) cut into neat squares lying on a white rectangular serving platter"+FORM.replace('dish','platter')+"moist dark brown spiced sponge covered with a thin glossy dark chocolate glaze, one square lifted out and lying on its side in front on a small white plate clearly showing the moist dark brown crumb, a plain cake fork beside the small plate, two cinnamon sticks beside the platter, no nuts on top, no sprinkles, no icing sugar, no cream."),
 BunterTeller=dict(key='BunterTeller', suess=True, hook='Reste vom bunten Teller?', titel=['BUNTER-TELLER-','KUCHEN'], portion='pro Scheibe', anzahl=16, vs=320,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('3 Stück','Eier','eier','ei',st=3), Z('250 g','Skyr','skyr','skyr',250), Z('80 g','Erythrit','erythrit','erythrit',80),
           Z('100 ml','Milch (1,5 %)','milch','milch',100), Z('150 g','Weihnachts-Schokolade','zartbitterschokolade','schokolade',150), Z('100 g','Lebkuchen','schoko_lebkuchen','lebkuchen',100), Z('50 g','Nüsse','haselnuesse','haselnuesse',50)],
  ex=['1 Päckchen Backpulver, 1 Prise Salz','1 TL Öl für die Form'], exnut=[[40,0,0,4.5]],
  intro='Der bunte Teller ist noch halb voll, und keiner mag mehr Schoko-Weihnachtsmänner sehen? Dann ab damit in den Kuchen: Schokolade, Lebkuchen und Nüsse werden grob gehackt und kommen in einen saftigen Rührteig mit Skyr statt Butter. Jede Scheibe sieht anders aus: {k} kcal und {p} g Eiweiß pro Scheibe statt 320 für ein Stück Schoko-Nuss-Kuchen vom Bäcker!',
  schritte=['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und eine Kastenform (30 cm) dünn mit Öl einpinseln. Schokolade, Lebkuchen und Nüsse grob hacken.',
            'Eier und Erythrit 3 Minuten schaumig schlagen, Skyr und Milch unterrühren. Mehl, Backpulver und Salz kurz unterheben.',
            'Zwei Drittel der gehackten Reste unter den Teig heben, in die Form füllen und den Rest darüberstreuen.',
            '50 Minuten backen (Stäbchenprobe), 10 Minuten in der Form abkühlen lassen und stürzen.'],
  frage='Was bleibt bei euch vom bunten Teller immer übrig?', tags='#resteverwertung #kastenkuchen #schokokuchen #weihnachtsreste #fitmitkev', name='Bunter-Teller-Kuchen', menge='16 Scheiben, Kastenform 30 cm', emo='🍫',
  prompt="A golden brown loaf cake lying on a light wooden board"+FORM.replace('dish','board')+"three thick slices cut off and lying overlapping in front clearly showing the light yellow crumb full of dark chocolate chunks, small brown gingerbread pieces and chopped hazelnuts, the top of the loaf studded with chocolate chunks and chopped hazelnuts, a few plain unwrapped chocolate pieces and whole hazelnuts lying beside the board, no icing, no powdered sugar, no wrapped sweets, no figures."),
 Sektkuchen=dict(key='Sektkuchen', suess=True, hook='Für Silvester:', titel=['SEKTKUCHEN','VOM BLECH'], portion='pro Stück', anzahl=20, vs=290,
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300), Z('4 Stück','Eier','eier','ei',st=4), Z('200 g','Skyr','skyr','skyr',200), Z('120 g','Erythrit','erythrit','erythrit',120),
           Z('200 ml','Sekt (trocken)','sekt','sekt',200), Z('60 g','Butter (weich)','butter','butter',60), Z('1 Stück','Zitrone','zitrone','zitrone',0), Z('60 g','Puder-Erythrit','puderzucker','puderery',60)],
  ex=['1 Päckchen Backpulver, 1 Prise Salz'], exnut=[],
  intro='Wenn um Mitternacht die Korken knallen, steht bei uns schon der passende Kuchen auf dem Tisch: ein lockerer Rührkuchen vom Blech mit Sekt im Teig und Sekt im Guss. Er bleibt tagelang saftig, also am besten schon am Vortag backen. Backen Kinder mit, nimmst du Orangensaft statt Sekt: {k} kcal und {p} g Eiweiß pro Stück statt 290 für den Klassiker mit viel Butter und Zucker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech (30 × 40 cm) mit Backpapier auslegen.',
            'Eier, Erythrit und Butter 3 Minuten schaumig schlagen. Skyr, 150 ml Sekt und die abgeriebene Zitronenschale unterrühren, dann Mehl, Backpulver und Salz kurz unterheben.',
            'Den Teig auf das Blech streichen und 20–25 Minuten goldgelb backen. Auskühlen lassen.',
            'Puder-Erythrit mit 3–4 EL Sekt und 1 TL Zitronensaft zu einem dicken Guss rühren, auf dem Kuchen verstreichen, fest werden lassen und in 20 Stücke schneiden.'],
  frage='Silvester: Sekt, Bowle oder lieber Kinderpunsch?', tags='#sektkuchen #silvester #blechkuchen #backen #fitmitkev', name='Sektkuchen vom Blech', menge='20 Stücke, Backblech', emo='🥂',
  prompt="A rectangular light golden sheet cake cut into neat squares lying on a light wooden board"+FORM.replace('dish','board')+"the top covered with a thin white glossy sugar glaze and a little grated yellow lemon zest, two squares lying on a small white plate in front clearly showing the fluffy light yellow crumb from the side, one elegant champagne flute filled with golden sparkling wine with fine bubbles standing behind the board on the right, half a lemon beside the board, no berries, no sprinkles, no candles, no decoration."),
 RaffaelloBowl=_rep('g119','RaffaelloBowl',hook='Nur für dich:',menge='1 Bowl, kleine Auflaufform 15 × 10 cm',
  intro='Raffaello als Bowl nur für dich: ein heller Kokos-Biskuit, darauf eine dicke weiße Vanille-Kokos-Creme, obendrauf Kokosraspeln und ganze Mandeln wie in der Praline. In 12 Minuten gebacken, und die Pralinenschachtel vom Fest kann zu bleiben: {k} kcal und {p} g Eiweiß die ganze Bowl statt 620 für 10 Raffaello!',
  prompt=_BOWL+"filled with a pale golden coconut sponge layer at the bottom and a very thick smooth snow-white vanilla coconut cream layer on top, the whole top generously covered with white desiccated coconut, five whole blanched almonds lying in a row along the back edge, a plain teaspoon has taken one scoop out of the front corner clearly showing the pale sponge and the thick white cream layer, no chocolate, no wafers, no candy."),
 CamembertPfaennchen=dict(key='CamembertPfaennchen', suess=False, hook='Fürs Raclette:', titel=['BACK-CAMEMBERT','AUS DEM PFÄNNCHEN'], portion='pro Portion', anzahl=4, vs=550,
  zutaten=[Z('250 g','Camembert (leicht)','camembert','camembert_light',250), Z('1 Stück','Birne','birne','birne',150), Z('80 g','Preiselbeeren (Glas)','preiselbeeren','preiselbeeren',80),
           Z('20 g','Semmelbrösel','semmelbroesel','semmelbroesel',20), Z('2 Zweige','Rosmarin','rosmarin','gewuerz_',0)],
  ex=['Pfeffer'], exnut=[],
  intro='Back-Camembert mit Preiselbeeren, nur ohne Panade und ohne Fritteuse: Der Käse kommt mit Birne ins Raclette-Pfännchen, obendrauf ein paar Brösel, die unter dem Grill knusprig werden. Innen läuft er, oben knackt es, und der Klecks Preiselbeeren gehört natürlich dazu: {k} kcal und {p} g Eiweiß pro Portion (2 Pfännchen) statt 550 für den frittierten vom Teller!',
  schritte=['Den Camembert in 8 Stücke schneiden, die Birne in kleine Würfel.',
            'In jedes Raclette-Pfännchen ein paar Birnenwürfel und ein Stück Camembert geben, mit Semmelbröseln und etwas Rosmarin bestreuen und pfeffern.',
            'Unter dem Raclette-Grill 5–6 Minuten backen, bis der Käse weich ist und die Brösel goldbraun sind. Mit einem Klecks Preiselbeeren servieren.',
            'Ohne Raclette: in kleinen ofenfesten Förmchen 8 Minuten bei 200 °C Ober-/Unterhitze backen.'],
  frage='Back-Camembert: mit Preiselbeeren oder ohne?', tags='#raclette #camembert #silvester #pfännchen #fitmitkev', name='Back-Camembert aus dem Raclette-Pfännchen', menge='4 Portionen = 8 Pfännchen', emo='🧀',
  prompt="Four small black non-stick rectangular raclette pans with short black handles standing side by side on a light wooden board"+FORM.replace('dish','board')+"each pan filled with a soft melted wedge of white camembert cheese with a golden brown crispy breadcrumb crust on small pale pear cubes, a dollop of dark red lingonberry jam on each and a few tiny green rosemary needles, in the front pan the cheese is cut open and creamy melted cheese flows out, a small white bowl of dark red lingonberry jam and a fresh rosemary sprig beside the board, no raclette grill, no bread, no bacon."),
 PizzaHawaii=_rep('g121','PizzaHawaii',
  intro='Ananas auf Pizza: Die einen lieben es, die anderen verlassen den Raum. Bei uns wird sie jedes Mal aufgegessen: Teig aus Skyr ohne Hefe und ohne Gehzeit, in 25 Minuten auf dem Tisch, mit Schinken, Ananas und viel Käse. Eine ganze Pizza für dich: {k} kcal und {p} g Eiweiß pro Pizza statt 950 für die Pizza Hawaii vom Lieferdienst!',
  prompt="A round homemade thin crust pizza Hawaii lying on a round dark metal pizza tray"+FORM.replace('dish','tray')+"golden crispy edge, red tomato sauce, plenty of golden melted cheese, pink ham pieces and yellow pineapple chunks, sprinkled with dried oregano, cut into six slices, one slice lifted slightly at the front with long stretchy melted cheese strings, a plain pizza cutter wheel lying beside the tray, no second pizza, no basil leaves, no olives, no fresh pineapple."),
 PaprikaAuflauf=dict(key='PaprikaAuflauf', suess=False, hook='Ohne Füllen:', titel=['GEFÜLLTE PAPRIKA','ALS AUFLAUF'], portion='pro Portion', anzahl=4, vs=650,
  zutaten=[Z('400 g','Rinderhack','rinderhack','hack',400), Z('3 Stück','Paprika (bunt)','paprika','paprika_st',st=3), Z('150 g','Reis (roh)','reis','reis',150), Z('400 g','Passierte Tomaten','passierte_tomaten','tomaten',400),
           Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('300 ml','Gemüsebrühe','gemuesebruehe','bruehe',300), Z('100 g','Reibekäse light','reibekaese_light','reibekaese',100), Z('2 TL','Paprikapulver','paprikapulver','paprikapulver',0)],
  ex=['1 TL Öl, 1 Zehe Knoblauch','Salz, Pfeffer, etwas Petersilie'], exnut=[[45,0,0,5]],
  intro='Gefüllte Paprika wie bei Oma, nur ohne Füllen, ohne Zubinden und ohne Umkippen im Topf: Hack, Paprika und Reis kommen einfach zusammen in die Auflaufform. Der Reis gart in der Tomatensoße gleich mit, und oben wird der Käse goldbraun: {k} kcal und {p} g Eiweiß pro Portion statt 650 für zwei gefüllte Paprika mit Reis und Soße!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Zwiebel und Knoblauch würfeln und mit dem Hack im Öl krümelig anbraten, mit Paprikapulver, Salz und Pfeffer würzen.',
            'Die Paprika würfeln. Hack, Paprika, den rohen Reis, passierte Tomaten und Brühe in einer Auflaufform (30 × 20 cm) verrühren.',
            'Mit Alufolie abdecken und 35 Minuten backen, bis der Reis gar ist.',
            'Die Folie entfernen, den Käse darüberstreuen und 10 Minuten goldbraun überbacken. Mit Petersilie bestreuen.'],
  frage='Gefüllte Paprika: Reis in die Füllung oder Reis extra?', tags='#gefülltepaprika #auflauf #hackfleisch #familienessen #fitmitkev', name='Gefüllte-Paprika-Auflauf', menge='4 Portionen, Auflaufform 30 × 20 cm', emo='🫑',
  prompt="A rectangular white ceramic baking dish"+FORM+"filled with a colorful baked casserole of browned minced beef, red, yellow and green bell pepper pieces and rice in red tomato sauce, covered with golden brown melted cheese with a few darker spots, sprinkled with fresh chopped green parsley, one portion scooped out and lying on a white plate in front clearly showing rice, minced meat and colorful pepper pieces, a plain fork beside the plate, no whole stuffed peppers."),
 Mutzen=_rep('g121','Mutzen',hook='Für Silvester:',emo='🎆',
  intro='Im Rheinland gehören Mutzen zu Silvester und Karneval: fluffig, zimtig und dick in Puder gewälzt. Meine kommen aus dem Ofen statt aus dem heißen Fett, und der Quark-Teig ist in 5 Minuten gerührt. Am besten gleich das doppelte Blech backen: {k} kcal und {p} g Eiweiß pro Stück statt 120 für die frittierten!',
  frage='Mutzen, Berliner oder Quarkbällchen: Was gibt es bei euch an Silvester?', tags='#mutzen #silvester #ohnefritteuse #backen #fitmitkev',
  prompt="Many small golden brown German Mutzen pastries (puffy irregular diamond-shaped pillows) generously dusted with white powdered sugar piled high in a wide shallow light wooden bowl"+FORM.replace('dish','bowl')+"one pastry in front broken open showing the fluffy pale yellow crumb inside, a small fine-mesh sieve with powdered sugar lying beside the bowl, no paper bag, no chocolate, no jam, no filling, no doughnut holes."),
 DoenerKuchen=_rep('g120','DoenerKuchen',hook='Döner zum Anschneiden:',
  prompt="A round savory pie standing on a round white cake platter"+FORM.replace('dish','platter')+"baked in a springform with the ring removed: a golden brown bread dough crust with a high rim, filled with browned spiced chicken strips, soft fried onion rings and golden melted cheese, the top covered with fresh shredded iceberg lettuce, diced red tomato and cucumber pieces and a zigzag drizzle of white garlic sauce, one wedge lifted out on a cake server at the front clearly showing the crust and the chicken filling, a small white bowl of white garlic sauce beside the platter, no fries, no bread on the side."),
 Zitronencreme=dict(key='Zitronencreme', suess=True, hook='Nach dem Raclette:', titel=['ZITRONENCREME','WIE BEI OMA'], portion='pro Schälchen', anzahl=6, vs=280,
  zutaten=[Z('500 g','Skyr','skyr','skyr',500), Z('100 g','Schlagsahne','sahne','sahne',100), Z('3 Stück','Zitronen','zitrone','zitrone',0), Z('70 g','Erythrit','erythrit','erythrit',70),
           Z('4 Blatt','Gelatine','gelatine','gelatine',7)],
  ex=[], exnut=[[25,0,6,0]],
  intro='Nach Raclette oder Fondue passt nichts Schweres mehr rein, aber ein Schälchen Zitronencreme geht immer: luftig, frisch und so sauer-süß wie die von Oma aus der großen Schüssel. Meine ist mit Skyr gemacht und braucht nur wenig Sahne: {k} kcal und {p} g Eiweiß pro Schälchen statt 280 für die klassische mit viel Sahne und Zucker!',
  schritte=['Die Gelatine 5 Minuten in kaltem Wasser einweichen. Von 1 Zitrone die Schale abreiben und alle Zitronen auspressen (ca. 120 ml Saft).',
            'Skyr, Erythrit, Zitronensaft und Zitronenschale glatt rühren.',
            'Die Gelatine ausdrücken und in einem kleinen Topf bei schwacher Hitze auflösen. Erst 3 EL von der Creme einrühren, dann alles zügig unter die restliche Creme rühren.',
            'Die Sahne steif schlagen und unterheben. In 6 Schälchen füllen und 3 Stunden kalt stellen.'],
  frage='Zitronencreme: schön sauer oder lieber mild?', tags='#zitronencreme #dessert #silvester #omasrezepte #fitmitkev', name='Zitronencreme wie bei Oma', menge='6 Schälchen', emo='🍋',
  prompt="Three small white ceramic dessert bowls standing close together on a light wooden board"+FORM.replace('dish','board')+"each bowl filled to the top with a thick airy pale yellow lemon cream with a soft swirl on top, garnished with a little finely grated yellow lemon zest and one thin half slice of lemon, a plain teaspoon has taken one scoop out of the front bowl showing the fluffy cream, one halved lemon lying beside the board, no berries, no mint, no biscuits, no whipped cream topping."),
 Champignons=_rep('g119','Champignons',hook='Fürs Silvester-Buffet:',name='Champignons mit Knoblauchsoße wie von der Kirmes',menge='4 Portionen',anzahl=4,emo='🍄',
  zutaten=[Z('1,2 kg','Champignons','champignons','champignons',1200), Z('4 Stück','Zwiebeln','zwiebeln','zwiebel',st=4), Z('4 TL','Öl','oel','oel',20), Z('600 g','Skyr','skyr','skyr',600),
           Z('4 Zehen','Knoblauch','knoblauch','knoblauch',0), Z('1 Bund','Petersilie','petersilie','petersilie',0)],
  intro='Champignons mit Knoblauchsoße wie von der Kirmes, nur gleich eine ganze Pfanne fürs Buffet: kräftig angebraten, mit einem dicken Klecks Soße aus Skyr statt aus Mayo und Sahne. Das spart mehr als die Hälfte, und die Pfanne ist trotzdem als Erstes leer: {k} kcal und {p} g Eiweiß pro Portion statt 450 für die Schale vom Stand!',
  schritte=['Die Champignons putzen und halbieren, die Zwiebeln in Streifen schneiden.',
            'Das Öl in einer großen Pfanne stark erhitzen und die Champignons in zwei Portionen kräftig anbraten, bis sie braun sind. Die Zwiebeln 3 Minuten mitbraten, mit Salz und Pfeffer würzen.',
            'Den Skyr mit gepresstem Knoblauch, der Hälfte der gehackten Petersilie, Salz und Pfeffer verrühren.',
            'Die Champignons mit der Knoblauchsoße und der restlichen Petersilie servieren.'],
  frage='Champignons: mit viel Knoblauch oder lieber mild?', tags='#champignons #knoblauch #silvester #partyrezepte #fitmitkev',
  prompt="A large black cast iron pan"+FORM.replace('dish','pan')+"filled to the brim with golden brown pan-fried halved button mushrooms and soft browned onion strips, sprinkled with fresh chopped green parsley, a thick dollop of white creamy garlic yogurt sauce in the middle of the mushrooms, a small white bowl with more white garlic sauce and a garlic bulb beside the pan, a plain wooden cooking spoon resting on the pan edge, no bread, no meat, no skewers."),
 KaeseLauchAuflauf=dict(key='KaeseLauchAuflauf', suess=False, hook='Kennt jeder als Suppe:', titel=['KÄSE-LAUCH-','AUFLAUF MIT HACK'], portion='pro Portion', anzahl=4, vs=720,
  zutaten=[Z('400 g','Rinderhack','rinderhack','hack',400), Z('600 g','Kartoffeln','kartoffeln','kartoffeln',600), Z('3 Stangen','Lauch','lauch','lauch',450), Z('150 g','Frischkäse light','frischkaese_light','frischkaese',150),
           Z('200 ml','Gemüsebrühe','gemuesebruehe','bruehe',200), Z('100 ml','Milch (1,5 %)','milch','milch',100), Z('80 g','Reibekäse light','reibekaese_light','reibekaese',80), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1)],
  ex=['1 TL Öl','Salz, Pfeffer, Muskat'], exnut=[[45,0,0,5]],
  intro='Käse-Lauch-Suppe mit Hack stand früher auf jeder Silvesterparty. Ich mache daraus einen Auflauf: Kartoffeln, Hack und Lauch in einer cremigen Käsesoße, oben goldbraun überbacken. Schmeckt wie die Suppe, macht aber richtig satt, und keiner braucht einen Löffel: {k} kcal und {p} g Eiweiß pro Portion statt 720 mit Schmelzkäse und Sahne!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Kartoffeln schälen, in dünne Scheiben schneiden und 8 Minuten in Salzwasser vorkochen. Den Lauch in Ringe schneiden.',
            'Die Zwiebel würfeln und mit dem Hack im Öl krümelig anbraten. Den Lauch 3 Minuten mitbraten und mit Salz, Pfeffer und Muskat würzen.',
            'Frischkäse, Brühe und Milch verrühren. Kartoffeln und Hack-Lauch-Mischung in eine Auflaufform (30 × 20 cm) schichten und die Soße darübergießen.',
            'Mit dem Käse bestreuen und 25 Minuten goldbraun backen.'],
  frage='Käse-Lauch-Suppe: Gab es die bei euch auch auf jeder Party?', tags='#käselauch #auflauf #hackfleisch #silvester #fitmitkev', name='Käse-Lauch-Auflauf mit Hack', menge='4 Portionen, Auflaufform 30 × 20 cm', emo='😋',
  prompt="An oval white ceramic baking dish"+FORM+"filled with a creamy baked casserole of thin potato slices, browned minced beef and many light green leek rings in a creamy pale cheese sauce, covered with golden brown melted cheese with a few darker spots, a large serving spoon lifting one portion at the front with stretchy melted cheese strings, clearly showing potato slices, minced meat and green leek rings, a fresh leek stalk lying beside the dish, no plate, no bread, no soup."),
 FondueBuch=dict(key='FondueBuch', suess=False, hook='1 von 37 aus meinem Buch:', titel=['BRÜHE-FONDUE','MIT 3 SKYR-DIPS'], portion='pro Portion', anzahl=4, vs=900, fix=(480,68,None,None),
  zutaten=[Z('400 g','Rinderhüfte','rinderstreifen','rinderhuefte',400), Z('400 g','Putenbrust','haehnchenbrust','haehnchen',400), Z('300 g','Brokkoli','brokkoli','brokkoli',300), Z('250 g','Champignons','champignons','champignons',250),
           Z('1 Stück','Paprika','rote_paprika','paprika_st',st=1), Z('1,5 l','Gemüsebrühe','gemuesebruehe','bruehe',1500), Z('450 g','Skyr (für die Dips)','skyr','skyr',450), Z('1 Bund','Schnittlauch & Petersilie','schnittlauch_und_petersilie','petersilie',0)],
  ex=['160 g Baguette, 2 EL Ketchup light, 1 TL Honig','1 TL Currypulver, 1 Zehe Knoblauch, Salz, Pfeffer'], exnut=[],
  intro='Fleisch und Gemüse in heißer Brühe garen, dazu drei Skyr-Dips. Am Ende hast du noch eine leckere Suppe.',
  schritte=['Rinderhüfte und Putenbrust in mundgerechte Würfel schneiden. Brokkoli in Röschen teilen, Champignons halbieren, Paprika in Stücke schneiden.',
            'Für die Dips den Skyr auf 3 Schälchen verteilen: Kräuter-Dip mit Kräutern, Knoblauch und Salz. Curry-Dip mit Curry, Honig und Salz. Cocktail-Dip mit Ketchup light und Pfeffer.',
            'Brühe aufkochen und in den Fonduetopf füllen. Fleisch und Gemüse auf Fonduegabeln in der heißen Brühe 2–4 Minuten garen.',
            'Mit Baguette und den Dips servieren. Die Brühe am Ende als Suppe genießen.'],
  frage='Fondue: mit Brühe, mit Öl oder mit Käse?', tags='#fondue #silvester #dips #festtagsküche #fitmitkev', name='Brühe-Fondue mit 3 Skyr-Dips', menge='4 Portionen', emo='🫕',
  prompt="A stainless steel fondue pot filled with clear golden hot broth standing on a small black burner on a light wooden board"+FORM.replace('dish','board')+"two long fondue forks resting in the pot, in front of the pot a white plate with raw red beef cubes and pale turkey cubes, green broccoli florets, halved white mushrooms and red bell pepper pieces, and three small white bowls with dips: a white herb dip with green chives, a yellow curry dip and a light pink cocktail dip, a few slices of baguette beside the plate, no cheese, no oil, no candles."),
 Schneewittchen=_rep('g120','Schneewittchen',hook='Von Omas Kaffeetafel:',
  prompt="Three squares of German Schneewittchen sheet cake lying staggered on a white rectangular serving plate"+FORM.replace('dish','plate')+"each square clearly showing from the side a marbled light and dark sponge base with dark red sour cherries, a thick layer of smooth pale yellow vanilla cream and a thin glossy dark chocolate top with a light wavy pattern, behind the plate the rest of the cut sheet cake on a light wooden board, a plain cake fork beside the plate, no whipped cream, no fresh cherries, no powdered sugar."),
 PhiladelphiaTorte=_rep('g106','PhiladelphiaTorte',datei='/home/claude/fitmitkev-bilder/tools/g106/extra2811.py',hook='Ohne Backen:',
  intro='Die Philadelphia-Torte, die früher auf keiner Feier gefehlt hat: knuspriger Keksboden, darauf eine zitronige Frischkäse-Creme, die im Kühlschrank von allein fest wird. Kein Ofen, 20 Minuten Arbeit, am Vortag gemacht und zu Silvester einfach aus dem Kühlschrank geholt. Bei mir mit Skyr statt Sahne: {k} kcal und {p} g Eiweiß pro Stück statt 350 für das Original!',
  frage='Philadelphia-Torte: mit Zitrone oder mit Mandarinen, wie kennt ihr sie?', tags='#philadelphiatorte #ohnebacken #kühlschranktorte #silvester #fitmitkev',
  prompt="A round no-bake lemon cream cheese fridge cake standing on a round white cake plate"+FORM.replace('dish','plate')+"a thin golden butter biscuit crumb base and a thick smooth pale lemon-yellow cream layer about 5 cm tall with a clean straight edge and a flat glossy top, the top decorated with a ring of thin overlapping lemon slices along the edge, one slice of the cake lifted out on a cake server at the front clearly showing the crumb base and the creamy pale yellow filling from the side, half a lemon beside the plate, no berries, no cream rosettes, no mint."),
 ApfelOhneMehl=_rep('g115','ApfelOhneMehl',hook='Saftig & nussig:',
  intro='Ein Apfelkuchen ohne Mehl und ohne Butter, der trotzdem saftig ist? Geht: gemahlene Mandeln, Eier und Skyr als Teig, obendrauf Apfelspalten mit Zimt und Mandelblättchen. Alles in einer Schüssel gerührt, und die Äpfel aus der Obstschale kommen auch noch weg: {k} kcal und {p} g Eiweiß pro Stück statt 330 für ein Stück Apfelkuchen vom Bäcker!',
  prompt="A round golden almond apple cake about 4 cm tall standing on a light wooden board"+FORM.replace('dish','board')+"the top covered with thin apple slices arranged like a fan in a circle, dusted with cinnamon and sprinkled with golden flaked almonds, two slices cut and pulled slightly apart at the front clearly showing the moist golden crumb with apple pieces from the side, a plain cake server lying beside the board, one whole red apple beside it, no powdered sugar, no cream, no raisins."),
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
PLURAL={'Franzbroetchen','Mutzen','Champignons'}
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
