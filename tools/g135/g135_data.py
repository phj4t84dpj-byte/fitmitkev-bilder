# -*- coding: utf-8 -*-
# G135 – Fr 25.12.2026 (1. Weihnachtsfeiertag), Hauptseite: 19 Rezept-Boards im Raster ab 24.12. (16:50 = MW32 „Reste-Tricks“).
# Treffer-Kalender: Zimtschnecken-Oats (06:00), Yogurette-Bowl (10:30), Pizza-Schnecken (11:55). Imbiss (am Feiertag nur 2): Pizza-Schnecken, Cheeseburger-Lasagne.
# Wiederholer mit neuem Foto: dazu Grießbrei-Bowl (17:35, bisher nur 1x), Glühweinkuchen (22:00, bisher nur 1x). Buch 19:45: Schnitzel mit Kartoffelsalat (Wohlfühlküche in leicht).
# Neu: Frühstücks-Auflauf (Brötchen vom Vortag), Maulwurfkuchen, Schneekuchen, Schoko-Salami (Plätzchen-Reste), Heiße-Liebe-Kuchen (TEST), Pfirsich-Hähnchen überbacken,
#   Engelskuchen aus übrigem Eiweiß (USA-TEST), Daim-Torte, Butterkekskuchen, Karamellpudding aus 4 Zutaten, After-Eight-Kuchen, Mandelkuchen ohne Mehl und Butter.
# Regeln: kein Plätzchen-Beitrag, kein Diät-Ton 24.–26.12., Bowls/Imbiss/Herzhaftes nur bis 18:15 (außer Buch), lange Zeiten nie hervorheben, kein Dessert im Glas.
import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE='G135'
NUT.setdefault('pfirsich_dose',(70,0.5,16,0.1)); NUT.setdefault('krokant',(480,7,62,22)); NUT.setdefault('minztafel',(430,2.5,74,13)); NUT.setdefault('plaetzchen',(460,7,66,18))
_META={}
def _rep(mod,key,hook=None,prompt=None,datei=None,**kw):
    f=datei or f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(f'{mod}_data_rep_{key}',f); m=importlib.util.module_from_spec(sp)
    sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=list(m.ALLE.values()) if hasattr(m,'ALLE') else (m.R if hasattr(m,'R') else list(m.NEU.values()))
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
_BL='Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech (30 × 40 cm) mit Backpapier auslegen.'
NEU=dict(
 ZimtschneckenOats=_rep('g119','ZimtschneckenOats',hook='Fertig, wenn du aufstehst:',portion='pro Portion',vs=450,name='Zimtschnecken-Overnight-Oats',menge='2 Portionen, 2 kleine Schüsseln',emo='🥰',
  intro='Schmeckt wie eine Zimtschnecke mit Frosting, ist aber ein Frühstück, das lange satt macht: Haferflocken, Skyr und Zimt ziehen über Nacht im Kühlschrank durch, morgens kommt nur noch ein Klecks Frischkäse-Creme obendrauf. Am Abend in 5 Minuten gerührt, und am Feiertag steht morgens niemand in der Küche: {k} kcal und {p} g Eiweiß pro Portion statt 450 für eine Zimtschnecke mit Guss vom Bäcker!',
  schritte=['Haferflocken, 240 g Skyr, Milch, Zimt, Erythrit und Vanille verrühren und auf 2 kleine Schüsseln verteilen.',
            'Abdecken und über Nacht (mindestens 4 Stunden) in den Kühlschrank stellen.',
            'Morgens 60 g Skyr mit dem Frischkäse glatt rühren, als Frosting auf die Oats geben und mit etwas Zimt bestäuben.'],
  frage='Feiertag: früh aufstehen oder endlich mal ausschlafen?',tags='#overnightoats #zimtschnecken #frühstück #vorbereiten #fitmitkev',
  prompt="One small round white ceramic bowl filled with thick creamy light beige cinnamon overnight oats with visible soft oat flakes"+FORM.replace('dish','bowl')+"topped with a big smooth swirl of white cream cheese frosting with a brown cinnamon spiral like on a cinnamon roll, a little cinnamon dusted over it, exactly one plain teaspoon lying on the table right beside the bowl."),
 FruehstuecksAuflauf=dict(key='FruehstuecksAuflauf', suess=False, hook='Alle werden satt:', titel=['FRÜHSTÜCKS-','AUFLAUF'], portion='pro Portion', anzahl=6, vs=620,
  zutaten=[Z('4 Stück','Brötchen vom Vortag','broetchen','broetchen_st',st=4), Z('6 Stück','Eier','eier','ei',st=6), Z('300 ml','Milch (1,5 %)','milch','milch',309), Z('200 g','Skyr','skyr','skyr',200),
           Z('150 g','Kochschinken','kochschinken','kochschinken',150), Z('100 g','Reibekäse light','reibekaese_light','reibekaese',100), Z('1 Stück','Rote Paprika','rote_paprika','paprika_st',st=1), Z('1 Bund','Schnittlauch','schnittlauch','schnittlauch',0)],
  ex=['1 TL Öl für die Form','Salz, Pfeffer, etwas Muskat'], exnut=[[45,0,0,5]],
  intro='Die Brötchen von gestern sind hart, und morgen früh sitzen wieder alle am Tisch? Dann mach einen Auflauf daraus: Brötchenwürfel, Schinken und Paprika in die Form, Eier und Skyr darüber, Käse drauf, fertig. Du kannst ihn abends vorbereiten und morgens nur noch in den Ofen schieben: {k} kcal und {p} g Eiweiß pro Portion statt 620 mit Speck und Sahne!',
  schritte=['Die Brötchen in 3 cm große Würfel schneiden und in eine gefettete Auflaufform (20 × 30 cm) geben. Schinken und Paprika klein würfeln und darüber verteilen.',
            'Eier, Milch, Skyr, Salz, Pfeffer und Muskat verquirlen und darübergießen. Die Brötchen leicht hineindrücken und mindestens 20 Minuten ziehen lassen, gern auch über Nacht im Kühlschrank.',
            'Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Den Käse darüberstreuen und 35 Minuten backen, bis die Eier gestockt sind und der Käse goldbraun ist.',
            '5 Minuten ruhen lassen, mit Schnittlauch bestreuen und in 6 Stücke teilen.'],
  frage='Frühstück am Feiertag: süß oder herzhaft?', tags='#frühstück #brunch #auflauf #resteverwertung #fitmitkev', name='Frühstücks-Auflauf mit Brötchen, Schinken und Ei', menge='6 Portionen, Auflaufform 20 × 30 cm', emo='🍳',
  prompt="A rectangular white ceramic baking dish with a golden brown breakfast bread casserole"+FORM+"crispy toasted bread roll cubes sticking out on top, fluffy baked egg in between, small pink ham cubes, small red bell pepper cubes, bubbling melted golden cheese, sprinkled with fresh green chives, one square portion already lifted out and lying on a small white plate in front clearly showing the fluffy egg and bread layers inside, a plain fork beside the small plate."),
 Maulwurfkuchen=dict(key='Maulwurfkuchen', suess=True, hook='Innen steckt Banane:', titel=['MAULWURF-','KUCHEN'], portion='pro Stück', anzahl=12, vs=390,
  zutaten=[Z('4 Stück','Eier','eier','ei',st=4), Z('130 g','Erythrit','erythrit','erythrit',130), Z('120 g','Dinkelmehl','dinkelmehl','dinkelmehl',120), Z('40 g','Backkakao','backkakao','kakao',40),
           Z('500 g','Skyr','skyr','skyr',500), Z('100 g','Schlagsahne','sahne','sahne',100), Z('3 Stück','Bananen','banane','banane',st=3), Z('40 g','Zartbitterschokolade','zartbitterschokolade','schokolade',40)],
  ex=['40 ml neutrales Öl','1 Päckchen Backpulver, 1 TL Vanilleextrakt','1 Päckchen Sofort-Gelatine'], exnut=[[331,0,0,36.8]],
  intro='Auf jedem Kindergeburtstag stand er auf dem Tisch, und die Erwachsenen haben heimlich mitgegessen: außen dunkle Schokokrümel wie ein Maulwurfshügel, darunter dicke Creme mit Schokostückchen und ganz unten Banane. In meiner Creme steckt Skyr statt zwei Becher Sahne: {k} kcal und {p} g Eiweiß pro Stück statt 390!',
  schritte=['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und eine Springform (26 cm) mit Backpapier auslegen. Eier mit 90 g Erythrit 4 Minuten schaumig schlagen, 100 g Skyr und das Öl unterrühren. Mehl, Kakao und Backpulver mischen und unterheben.',
            'In die Form füllen, 25 Minuten backen und auskühlen lassen. Den Kuchen mit einem Löffel etwa 1 cm tief aushöhlen, dabei einen 2 cm breiten Rand stehen lassen. Das Innere fein zerbröseln.',
            'Die Bananen längs halbieren und den Boden damit auslegen. Die Sahne steif schlagen. 400 g Skyr mit 40 g Erythrit und Vanille glatt rühren, die Sofort-Gelatine einrühren, dann Sahne und gehackte Schokolade unterheben.',
            'Die Creme wie einen Hügel auf die Bananen streichen und rundherum mit den Kuchenkrümeln bedecken. Mindestens 2 Stunden kalt stellen und in 12 Stücke schneiden.'],
  frage='Maulwurfkuchen: mit Banane oder lieber mit Kirschen?', tags='#maulwurfkuchen #schokokuchen #banane #backen #fitmitkev', name='Maulwurfkuchen in leicht', menge='12 Stücke, Springform 26 cm', emo='🍌',
  prompt="A whole round dome-shaped German mole cake (Maulwurfkuchen) on a round white cake plate"+FORM.replace('dish','plate')+"the dome completely covered with dark brown chocolate cake crumbs, one slice cut out and lying on a small white plate in front clearly showing a thin dark chocolate cake base, thick pieces of banana and above them a high dome of white cream with small chocolate flakes, a plain fork beside the small plate."),
 Schneekuchen=dict(key='Schneekuchen', suess=True, hook='Weiße Weihnachten:', titel=['SCHNEEKUCHEN','VOM BLECH'], portion='pro Stück', anzahl=20, vs=290,
  zutaten=[Z('4 Stück','Eier','eier','ei',st=4), Z('130 g','Erythrit','erythrit','erythrit',130), Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('650 g','Skyr','skyr','skyr',650),
           Z('250 ml','Kokosmilch light','kokosmilch_light','kokosmilch',250), Z('250 g','Magerquark','magerquark','quark',250), Z('80 g','Kokosraspel','kokosraspel','kokosraspel',80), Z('40 ml','Neutrales Öl','oel','oel',36.8)],
  ex=['1 Päckchen Backpulver, 1 TL Vanilleextrakt','1 Päckchen Sofort-Gelatine'], exnut=[],
  intro='Falls es draußen wieder nur regnet, gibt es weiße Weihnachten eben auf dem Blech: ein saftiger Boden mit Kokosmilch, darauf eine dicke helle Creme und obendrauf so viele Kokosraspel, dass es aussieht wie frisch gefallener Schnee: {k} kcal und {p} g Eiweiß pro Stück statt 290 mit Sahne und Butter!',
  schritte=[_BL,
            'Eier mit 80 g Erythrit 3 Minuten schaumig schlagen. 150 g Skyr, Öl und 200 ml Kokosmilch unterrühren, Mehl und Backpulver kurz unterheben. Auf das Blech streichen, 20 Minuten backen und noch warm mit 50 ml Kokosmilch beträufeln. Auskühlen lassen.',
            '500 g Skyr, Magerquark, 50 g Erythrit und Vanille glatt rühren, die Sofort-Gelatine einrühren und die Creme auf den Boden streichen.',
            'Die Kokosraspel dick darüberstreuen, 1 Stunde kalt stellen und in 20 Stücke schneiden.'],
  frage='Liegt bei euch Schnee, oder regnet es?', tags='#schneekuchen #kokoskuchen #blechkuchen #weihnachtskaffee #fitmitkev', name='Schneekuchen vom Blech', menge='20 Stücke, Backblech 30 × 40 cm', emo='❄️',
  prompt="A rectangular snow-white coconut sheet cake cut into squares on a light wooden board"+FORM.replace('dish','board')+"a pale yellow moist sponge base with a very thick smooth white cream layer, the top thickly covered with fluffy white shredded coconut like fresh snow, one square slice on a small white plate in front clearly showing the pale sponge and the thick white cream with coconut on top, a plain fork beside the small plate."),
 SchokoSalami=dict(key='SchokoSalami', suess=True, hook='Übrige Plätzchen?', titel=['SCHOKO-SALAMI','OHNE BACKEN'], portion='pro Scheibe', anzahl=20, vs=150,
  zutaten=[Z('150 g','Plätzchen oder Kekse','butterkekse','plaetzchen',150), Z('120 g','Zartbitterschokolade','zartbitterschokolade','schokolade',120), Z('100 g','Skyr','skyr','skyr',100), Z('30 g','Butter','butter','butter',30),
           Z('40 g','Mandeln','mandeln','mandeln',40), Z('15 g','Backkakao','backkakao','kakao',15), Z('30 g','Erythrit','erythrit','erythrit',30)],
  ex=['1 EL Puder-Erythrit oder Puderzucker zum Wälzen'], exnut=[],
  intro='Sieht aus wie Salami, schmeckt aber nach Schokolade: In dieser Rolle landet bei mir alles, was in der Plätzchendose zerbrochen oder übrig ist. Kekse zerbrechen, unter die Schokomasse heben, aufrollen, kalt stellen, in Scheiben schneiden. Der Ofen bleibt aus: {k} kcal pro Scheibe statt 150 mit viel Butter und Zucker!',
  schritte=['Die Plätzchen in kleine Stücke brechen, nicht zu Krümeln. Die Mandeln grob hacken.',
            'Schokolade und Butter schmelzen und 5 Minuten abkühlen lassen. Skyr (zimmerwarm), Kakao und Erythrit glatt unterrühren, dann Plätzchen und Mandeln unterheben.',
            'Die Masse auf Backpapier geben, zu einer Rolle von etwa 25 cm Länge formen, fest einwickeln und die Enden wie bei einem Bonbon zudrehen. Mindestens 3 Stunden kalt stellen.',
            'In Puder-Erythrit oder Puderzucker wälzen, überschüssigen Puder abklopfen und in 20 Scheiben schneiden. Im Kühlschrank aufbewahren.'],
  frage='Wie viele Plätzchen sind bei euch noch übrig?', tags='#schokosalami #ohnebacken #resteverwertung #schokolade #fitmitkev', name='Schoko-Salami ohne Backen', menge='20 Scheiben', emo='🍫',
  prompt="A dark brown chocolate salami log dusted all over with white powdered sugar so that it looks like a real salami, lying on a light wooden cutting board"+FORM.replace('dish','board')+"half of it cut into round slices that are fanned out in front, the cut surfaces clearly showing dark chocolate with many pale golden biscuit pieces and chopped almonds like the fat pieces in a salami, a plain kitchen knife lying behind the log on the right."),
 YoguretteBowl=_rep('g119','YoguretteBowl',hook='Nur für dich:',menge='1 Portion, Auflaufform 15 × 10 cm',emo='🍓',
  intro='Die Yogurette kommt aus Omas Naschschublade, die Bowl aus deinem Ofen: unten saftiger Schokokuchen, darauf eine dicke rosa Creme aus Skyr und Erdbeeren, obendrauf Schokoraspel und Erdbeerstückchen. Eine kleine Form, ein Löffel, und niemand muss etwas abgeben: {k} kcal und {p} g Eiweiß die ganze Bowl statt 560 für eine Packung Yogurette!',
  frage='Yogurette: aus dem Kühlschrank oder zimmerwarm?',tags='#yogurette #bowl #erdbeeren #nurfürdich #fitmitkev',
  prompt=_BOWL+"a dark moist chocolate cake base inside, on top of it a very thick smooth pink strawberry yogurt cream, sprinkled with fine dark chocolate shavings and small red strawberry pieces, one front corner spooned out clearly showing the dark chocolate cake and the thick pink cream layer, exactly one plain teaspoon in the dish."),
 HeisseLiebe=dict(key='HeisseLiebe', suess=True, hook='Zum Fest der Liebe:', titel=['HEISSE-LIEBE-','KUCHEN'], portion='pro Stück', anzahl=20, vs=280,
  zutaten=[Z('4 Stück','Eier','eier','ei',st=4), Z('150 g','Erythrit','erythrit','erythrit',150), Z('220 g','Dinkelmehl','dinkelmehl','dinkelmehl',220), Z('650 g','Skyr','skyr','skyr',650),
           Z('250 g','Magerquark','magerquark','quark',250), Z('600 g','Himbeeren (TK)','himbeeren','himbeeren',600), Z('45 ml','Neutrales Öl','oel','oel',41), Z('2 TL','Vanilleextrakt','vanilleextrakt','vanille',0)],
  ex=['20 g Speisestärke','1 Päckchen Backpulver, 1 Päckchen Sofort-Gelatine'], exnut=[[70,0,17.2,0]],
  intro='Vanilleeis mit heißen Himbeeren heißt in jeder Eisdiele „Heiße Liebe“. Hier ist der Becher als Kuchen vom Blech: lockerer Boden, eine dicke Schicht Vanillecreme und obendrauf eine Decke aus Himbeeren. Passender wird es heute nicht mehr: {k} kcal und {p} g Eiweiß pro Stück statt 280 mit Sahne!',
  schritte=[_BL,
            'Eier mit 80 g Erythrit 3 Minuten schaumig schlagen, 150 g Skyr und das Öl unterrühren, Mehl und Backpulver kurz unterheben. Auf das Blech streichen, 15–18 Minuten backen und auskühlen lassen.',
            '500 g Skyr, Magerquark, 50 g Erythrit und Vanille glatt rühren, die Sofort-Gelatine einrühren, auf den Boden streichen und kalt stellen.',
            'Die Himbeeren mit 20 g Erythrit aufkochen. Die Stärke in 3 EL kaltem Wasser anrühren, einrühren und 1 Minute köcheln. 15 Minuten abkühlen lassen, auf der Creme verteilen und 1 Stunde kalt stellen. Wer mag, hebt ein paar Löffel auf und gibt sie heiß auf das Stück.'],
  frage='Heiße Liebe in der Eisdiele: Wer bestellt die auch immer?', tags='#heißeliebe #himbeeren #blechkuchen #eisbecher #fitmitkev', name='Heiße-Liebe-Kuchen vom Blech', menge='20 Stücke, Backblech 30 × 40 cm', emo='❤️',
  prompt="A rectangular raspberry vanilla sheet cake cut into squares on a light wooden board"+FORM.replace('dish','board')+"a pale yellow fluffy sponge base, a very thick smooth white vanilla cream layer and on top a glossy deep red raspberry sauce with many whole raspberries, a little of the red sauce running down the cream at the edges, one square slice on a small white plate in front clearly showing the three layers yellow, white and red, a plain fork beside the small plate."),
 PizzaSchnecken=_rep('g119','PizzaSchnecken',hook='Für den faulen Feiertag:',emo='🍕',menge='12 Stück, Backblech',
  intro='Nach dem großen Festessen will abends niemand mehr lange kochen: Teig aus Skyr und Mehl kneten, mit Tomate, Schinken und Käse belegen, aufrollen, schneiden, ab in den Ofen. Ohne Hefe und ohne Wartezeit, und kalt schmecken sie auch noch am nächsten Tag: {k} kcal und {p} g Eiweiß pro Schnecke statt 200 für eine Pizza-Schnecke vom Bäcker!',
  frage='Pizza-Schnecken: mit Schinken, Salami oder nur Käse?',tags='#pizzaschnecken #pizza #ohnehefe #fingerfood #fitmitkev',
  prompt="A light wooden board with about nine round golden brown baked pizza rolls (savory pinwheels)"+FORM.replace('dish','board')+"spirals of soft dough with red tomato sauce, small pink ham pieces and melted golden cheese bubbling on top, sprinkled with dried oregano, one pizza roll pulled apart in front with a long melted cheese string clearly showing the soft layers."),
 PfirsichHaehnchen=dict(key='PfirsichHaehnchen', suess=False, hook='Wie früher, in leicht:', titel=['PFIRSICH-HÄHNCHEN','ÜBERBACKEN'], portion='pro Portion', anzahl=4, vs=850,
  zutaten=[Z('600 g','Hähnchenbrust','haehnchenbrust','haehnchen',600), Z('1 Dose','Pfirsichhälften (250 g)','pfirsichhaelften','pfirsich_dose',250), Z('180 g','Reis','reis','reis',180), Z('200 g','Skyr','skyr','skyr',200),
           Z('100 g','Reibekäse light','reibekaese_light','reibekaese',100), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('250 ml','Gemüsebrühe','gemuesebruehe','bruehe',250), Z('2 TL','Currypulver','currypulver','curry',0)],
  ex=['1 EL Speisestärke','1 TL Öl','Salz, Pfeffer, etwas Petersilie'], exnut=[[35,0,8.6,0],[45,0,0,5]],
  intro='Fleisch mit Pfirsich und Käse überbacken gab es in den 80ern auf jeder Familienfeier, gleich neben dem Toast Hawaii. Ich mache es mit zarter Hähnchenbrust, und die Currysoße wird mit Skyr cremig statt mit Sahne. Dazu Reis, der die Soße aufsaugt: {k} kcal und {p} g Eiweiß pro Portion statt 850!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und den Reis nach Packung kochen. Die Hähnchenbrust in 8 flache Stücke schneiden, salzen, pfeffern und im heißen Öl von jeder Seite 2 Minuten anbraten. In eine Auflaufform (20 × 30 cm) legen.',
            'In derselben Pfanne die gewürfelte Zwiebel anbraten, das Currypulver kurz mitrösten und mit der Brühe ablöschen. Die Stärke in 2 EL kaltem Wasser anrühren, einrühren und 2 Minuten köcheln. Vom Herd nehmen und den Skyr unterrühren.',
            'Die Soße über das Fleisch gießen. Die Pfirsiche abtropfen lassen, in Spalten schneiden und wie einen Fächer auf die Stücke legen. Mit dem Käse bestreuen.',
            '15–18 Minuten goldbraun überbacken, bis das Fleisch durchgegart ist (Kerntemperatur mindestens 75 °C). Mit Reis und Petersilie servieren.'],
  frage='Obst zum Fleisch: ja gern oder auf keinen Fall?', tags='#überbacken #hähnchen #pfirsich #festessen #fitmitkev', name='Pfirsich-Hähnchen überbacken', menge='4 Portionen, Auflaufform 20 × 30 cm', emo='🍑',
  prompt="A rectangular white ceramic baking dish with baked chicken breast pieces"+FORM+"each piece of chicken topped with one shiny orange canned peach half and melted golden brown cheese, everything in a creamy yellow curry sauce, sprinkled with a little green parsley, one piece of chicken with peach and cheese already served on a white plate in front next to a portion of loose white rice with yellow curry sauce, a plain fork beside the plate."),
 Engelskuchen=dict(key='Engelskuchen', suess=True, hook='Vom Himmel hoch:', titel=['ENGELSKUCHEN','OHNE BUTTER'], portion='pro Stück', anzahl=12, vs=290,
  zutaten=[Z('10 Stück','Eiweiß (350 g)','eiweiss','eiweiss',350), Z('130 g','Dinkelmehl','dinkelmehl','dinkelmehl',130), Z('160 g','Erythrit','erythrit','erythrit',160), Z('1 Stück','Zitrone','zitrone','zitrone',0),
           Z('250 g','Skyr','skyr','skyr',250), Z('250 g','Himbeeren (TK)','himbeeren','himbeeren',250), Z('2 TL','Vanilleextrakt','vanilleextrakt','vanille',0)],
  ex=['20 g Speisestärke','1 Prise Salz'], exnut=[[70,0,17.2,0]],
  intro='Vom Backen ist noch Eiweiß übrig? Dann ist das dein Kuchen: Er besteht fast nur aus Eischnee und wird so locker und weiß wie eine Wolke. Kein Eigelb, keine Butter, kein Öl. Dazu gibt es einen Klecks Himbeer-Skyr. Eiweiß lässt sich übrigens gut einfrieren, bis du genug zusammen hast: {k} kcal und {p} g Eiweiß pro Stück statt 290 für ein Stück Rührkuchen!',
  schritte=['Den Ofen auf 170 °C Ober-/Unterhitze vorheizen. Eine Springform mit Rohrboden (26 cm) bereitstellen und nicht einfetten: Der Teig klettert am Rand hoch, dafür braucht er Halt.',
            'Eiweiß mit Salz und 1 TL Zitronensaft schaumig schlagen. 140 g Erythrit nach und nach einrieseln lassen und etwa 6 Minuten weiterschlagen, bis der Schnee glänzt und steif steht. Vanille und etwas Zitronenschale unterrühren.',
            'Mehl und Stärke in drei Portionen darübersieben und vorsichtig unterheben. In die Form füllen, glatt streichen und 35 Minuten backen.',
            'Die Form umdrehen, auf eine Flasche stellen und den Kuchen kopfüber auskühlen lassen, dann bleibt er hoch. Den Rand mit einem Messer lösen. Aufgetaute Himbeeren mit 20 g Erythrit zerdrücken, unter den Skyr ziehen und dazu servieren.'],
  frage='Was macht ihr mit übrigem Eiweiß?', tags='#engelskuchen #eiweißreste #himbeeren #backen #fitmitkev', name='Engelskuchen aus übrigem Eiweiß', menge='12 Stücke, Springform mit Rohrboden 26 cm', emo='😇',
  prompt="A tall round white angel food cake with a hole in the middle on a round white cake plate"+FORM.replace('dish','plate')+"light golden thin crust on the outside, one slice cut out and lying on a small white plate in front clearly showing the snow-white extremely fluffy airy crumb, a spoonful of pink raspberry yogurt cream with a few whole red raspberries beside the slice on the small plate, a plain fork beside the small plate."),
 DaimTorte=dict(key='DaimTorte', suess=True, hook='Wie beim Möbel-Schweden:', titel=['DAIM-TORTE','IN LEICHT'], portion='pro Stück', anzahl=12, vs=430,
  zutaten=[Z('5 Stück','Eier','eier','ei',st=5), Z('150 g','Gemahlene Mandeln','gemahlene_mandeln','mandeln',150), Z('110 g','Erythrit','erythrit','erythrit',110), Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200),
           Z('200 ml','Milch (1,5 %)','milch','milch',206), Z('20 g','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',20), Z('60 g','Krokant (oder Daim)','krokant','krokant',60), Z('100 g','Zartbitterschokolade','zartbitterschokolade','schokolade',100)],
  ex=['30 g Mandelblättchen für den Rand','1 Prise Salz'], exnut=[[180,6.3,1.5,15.9]],
  intro='Es gibt Leute, die fahren nur wegen dieser Torte ins Möbelhaus: dünne Mandelböden, Vanillecreme, knuspriges Karamell und obendrauf Schokolade. Zu Hause musst du danach kein Regal aufbauen. Die Creme rühre ich mit Frischkäse statt mit viel Butter: {k} kcal und {p} g Eiweiß pro Stück statt 430!',
  schritte=['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und eine Springform (26 cm) mit Backpapier auslegen. Die Eier trennen. Eiweiß mit Salz und 80 g Erythrit steif schlagen, die Mandeln vorsichtig unterheben, in die Form streichen und 25 Minuten backen. Auskühlen lassen und einmal waagerecht durchschneiden.',
            'Eigelb, Milch, Puddingpulver und 30 g Erythrit in einem Topf glatt rühren und unter ständigem Rühren aufkochen, bis die Creme dick wird. Auskühlen lassen und den Frischkäse unterrühren.',
            'Den ersten Boden mit der Hälfte der Creme bestreichen und mit der Hälfte Krokant bestreuen. Den zweiten Boden auflegen, die restliche Creme und den restlichen Krokant darauf verteilen. 1 Stunde kalt stellen.',
            'Die Schokolade schmelzen, etwas abkühlen lassen und dünn darauf verstreichen. Die Mandelblättchen an den Rand drücken. Noch einmal 1 Stunde kalt stellen und mit einem heißen Messer in 12 Stücke schneiden.'],
  frage='Möbelhaus: erst die Torte oder erst die Kerzen?', tags='#daimtorte #mandeltorte #weihnachtskaffee #torte #fitmitkev', name='Daim-Torte in leicht', menge='12 Stücke, Springform 26 cm', emo='🤤',
  prompt="A flat round Swedish style almond caramel torte on a round white cake plate"+FORM.replace('dish','plate')+"covered on top with a smooth layer of glossy milk chocolate brown glaze sprinkled with small golden crunchy caramel brittle pieces, one slice cut out and lying on a small white plate in front clearly showing two thin light brown almond meringue layers, two layers of pale yellow vanilla cream with small crunchy caramel pieces and the chocolate layer on top, a plain fork beside the small plate."),
 Butterkekskuchen=dict(key='Butterkekskuchen', suess=True, hook='Schmeckt wie Kindheit:', titel=['BUTTERKEKS-','KUCHEN'], portion='pro Stück', anzahl=20, vs=320,
  zutaten=[Z('4 Stück','Eier','eier','ei',st=4), Z('130 g','Erythrit','erythrit','erythrit',130), Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200), Z('750 g','Skyr','skyr','skyr',750),
           Z('250 g','Magerquark','magerquark','quark',250), Z('20 Stück','Butterkekse','butterkekse','butterkeks',st=20), Z('40 g','Zartbitterschokolade','zartbitterschokolade','schokolade',40), Z('45 ml','Neutrales Öl','oel','oel',41)],
  ex=['1 Päckchen Backpulver, 1 TL Vanilleextrakt','1 Päckchen Sofort-Gelatine'], exnut=[],
  intro='Butterkekse in Milch getunkt, so fing für viele alles an. Dieser Kuchen schmeckt genau danach: ein lockerer Boden, eine dicke Vanillecreme und auf jedem Stück ein ganzer Butterkeks, der über Nacht schön weich wird. Dazu ein paar Streifen Schokolade: {k} kcal und {p} g Eiweiß pro Stück statt 320 mit Pudding-Buttercreme!',
  schritte=[_BL,
            'Eier mit 80 g Erythrit 3 Minuten schaumig schlagen, 150 g Skyr und das Öl unterrühren, Mehl und Backpulver kurz unterheben. Auf das Blech streichen, 18 Minuten backen und auskühlen lassen.',
            '600 g Skyr, Magerquark, 50 g Erythrit und Vanille glatt rühren, die Sofort-Gelatine einrühren und die Creme auf den Boden streichen.',
            'Die Butterkekse dicht an dicht darauflegen (5 × 4 Stück). Die Schokolade schmelzen und in dünnen Streifen darüberziehen. Mindestens 3 Stunden kalt stellen, dann sind die Kekse weich, und du schneidest an ihnen entlang.'],
  frage='Butterkeks: Wer hat früher auch zuerst die Ecken abgeknabbert?', tags='#butterkekskuchen #blechkuchen #kekskuchen #backen #fitmitkev', name='Butterkekskuchen vom Blech', menge='20 Stücke, Backblech 30 × 40 cm', emo='🥰',
  prompt="A rectangular sheet cake on a light wooden board"+FORM.replace('dish','board')+"a fluffy pale yellow sponge base, a very thick smooth white vanilla cream layer and on top a neat grid of plain golden brown rectangular butter biscuits with scalloped edges and without any lettering, thin stripes of dark chocolate drizzled across the biscuits, one rectangular piece with one whole biscuit on top on a small white plate in front clearly showing the yellow sponge and the thick white cream, a plain fork beside the small plate."),
 Karamellpudding=dict(key='Karamellpudding', suess=True, hook='Aus nur 4 Zutaten:', titel=['KARAMELL-','PUDDING'], portion='pro Portion', anzahl=6, vs=330,
  zutaten=[Z('5 Stück','Eier','eier','ei',st=5), Z('500 ml','Milch (1,5 %)','milch','milch',515), Z('70 g','Zucker','zucker','zucker',70), Z('2 TL','Vanilleextrakt','vanilleextrakt','vanille',0)],
  ex=[], exnut=[],
  intro='Stürzen, kurz warten, und dann läuft der Karamell von allein über den Pudding: So ein Nachtisch macht am Tisch immer Eindruck. Dabei brauchst du nur Eier, Milch, Vanille und Zucker, und für den Karamell reichen 50 g für alle sechs Portionen. Du machst ihn am Tag vorher und hast am Feiertag deine Ruhe: {k} kcal und {p} g Eiweiß pro Portion statt 330 mit Sahne!',
  schritte=['50 g Zucker in einem kleinen Topf bei mittlerer Hitze schmelzen, nicht rühren, nur schwenken, bis er goldbraun ist. Sofort in eine runde ofenfeste Form (18 cm) gießen und schwenken, bis der Boden bedeckt ist. Vorsicht, Karamell ist sehr heiß.',
            'Den Ofen auf 150 °C Ober-/Unterhitze vorheizen. Die Milch mit 20 g Zucker und Vanille erwärmen, nicht kochen. Die Eier verquirlen, die warme Milch langsam einrühren und alles durch ein Sieb in die Form gießen.',
            'Die Form in eine größere Form stellen, heißes Wasser bis zur halben Höhe angießen und 50 Minuten stocken lassen. In der Mitte darf der Pudding noch leicht wackeln. In 6 kleinen Förmchen geht es auch, dann reichen 35 Minuten.',
            'Mindestens 4 Stunden kalt stellen, am besten über Nacht. Den Rand mit einem Messer lösen und auf einen Teller mit Rand stürzen, denn der Karamell läuft als Soße heraus.'],
  frage='Nachtisch: lieber Karamell oder lieber Schokolade?', tags='#karamellpudding #dessert #4zutaten #nachtisch #fitmitkev', name='Karamellpudding aus 4 Zutaten', menge='6 Portionen, runde Form 18 cm', emo='🍮',
  prompt="One large smooth round caramel custard pudding (creme caramel, turned out of its mould) on a round white plate"+FORM.replace('dish','plate')+"silky pale yellow custard with a shiny dark amber caramel top, glossy thin amber caramel sauce running down the sides and pooling on the plate, one spoonful taken out at the front clearly showing the smooth silky custard inside, exactly one plain dessert spoon on the plate."),
 GriessBowl=_rep('g119','GriessBowl',hook='Nur für dich:',menge='1 Portion',emo='🍒',
  intro='Draußen kalt, drinnen Grießbrei: cremig gekocht, ein Klecks Skyr unter den warmen Brei und heiße Sauerkirschen mit etwas Zimt obendrauf. In 10 Minuten fertig, und du musst nicht einmal vom Sofa zum Bäcker: {k} kcal und {p} g Eiweiß die ganze Bowl statt 480 für eine Schüssel Grießbrei mit Zucker und Kirschen!',
  frage='Grießbrei: mit Kirschen oder mit Zimt und Zucker?',tags='#grießbrei #kirschen #wiebeioma #nurfürdich #fitmitkev',
  prompt="A round wide white ceramic bowl filled with thick creamy pale yellow semolina pudding (Griessbrei)"+FORM.replace('dish','bowl')+"topped in the middle with a generous portion of hot glossy dark red sour cherries in thick red cherry sauce slowly running over the creamy semolina, a little cinnamon dusted over it, exactly one plain teaspoon in the bowl."),
 CheeseburgerLasagne=dict(key='CheeseburgerLasagne', suess=False, hook='Zwei Lieblinge in einem:', titel=['CHEESEBURGER-','LASAGNE'], portion='pro Portion', anzahl=4, vs=900,
  zutaten=[Z('8 Stück','Lasagneplatten','lasagneplatten','lasagneplatten',160), Z('400 g','Rinderhack (mager)','rinderhack','hack',400), Z('400 g','Passierte Tomaten','passierte_tomaten','tomaten',400), Z('250 g','Skyr','skyr','skyr',250),
           Z('4 Scheiben','Cheddar light','cheddar_light','kaesescheiben',80), Z('3 Stück','Gewürzgurken','gewuerzgurken','gurken',100), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('1 EL','Senf','senf','senf',15)],
  ex=['1 EL Tomatenmark','1 TL Paprikapulver','Salz, Pfeffer'], exnut=[[17,0.8,2.8,0.1]],
  intro='Burger oder Lasagne? Hier musst du dich nicht entscheiden: würziges Hack mit Zwiebeln, saure Gürkchen, eine helle Soße mit Senf und obendrauf geschmolzener Cheddar, alles in Schichten. Schmeckt wie ein Cheeseburger, nur dass die ganze Familie davon satt wird: {k} kcal und {p} g Eiweiß pro Portion statt 900 für einen Cheeseburger mit Pommes!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Die Zwiebel fein würfeln und mit dem Hack krümelig anbraten. Tomatenmark und Paprikapulver kurz mitrösten, passierte Tomaten zugeben, salzen, pfeffern und 10 Minuten köcheln.',
            'Skyr und Senf glatt rühren, mit Salz und Pfeffer würzen. Die Gewürzgurken in Scheiben schneiden.',
            'In einer Auflaufform (20 × 30 cm) schichten: Hacksoße, Lasagneplatten, Senf-Skyr, Gurkenscheiben. So weitermachen, bis alles verbraucht ist, zuletzt Hacksoße. Den Cheddar darauflegen.',
            '35–40 Minuten backen und 10 Minuten ruhen lassen, dann hält sie beim Schneiden zusammen. Mit den restlichen Gurkenscheiben servieren.'],
  frage='Cheeseburger: mit Gurke oder ohne?', tags='#cheeseburger #lasagne #auflauf #familienessen #fitmitkev', name='Cheeseburger-Lasagne', menge='4 Portionen, Auflaufform 20 × 30 cm', emo='🍔',
  prompt="A rectangular white ceramic baking dish with a baked cheeseburger lasagna"+FORM+"the top covered with melted glossy orange cheddar cheese slices and round green pickle slices, the edges golden brown and bubbling, one high square piece already served on a white plate in front clearly showing from the side the layers of pasta sheets, juicy ground beef in tomato sauce, creamy white sauce, pickle slices and melted orange cheddar, a plain fork beside the plate."),
 SchnitzelBuch=dict(key='SchnitzelBuch', suess=False, hook='1 von 36 aus meinem Buch:', titel=['SCHNITZEL MIT','KARTOFFELSALAT'], portion='pro Portion', anzahl=4, vs=950, fix=(455,44,None,None),
  zutaten=[Z('4 Stück','Putenschnitzel (à 125 g)','haehnchenbrust','haehnchen',500), Z('800 g','Kartoffeln (festkochend)','kartoffeln','kartoffeln',800), Z('150 g','Skyr','skyr','skyr',150), Z('2 Stück','Eier','eier','ei',st=2),
           Z('60 g','Semmelbrösel','semmelbroesel','semmelbroesel',60), Z('4 Stück','Gewürzgurken (150 g)','gewuerzgurken','gurken',150), Z('1 Stück','Rote Zwiebel','rote_zwiebel','zwiebel',st=1), Z('1 EL','Senf','senf','senf',15)],
  ex=['30 g Dinkelmehl','2 TL Öl','100 ml Gurkenwasser','1 Zitrone','Salz, Pfeffer'], exnut=[],
  intro='Knusprig aus dem Ofen statt aus der Pfanne, der Kartoffelsalat mit Skyr statt Mayo.',
  schritte=['Kartoffeln mit Schale garen, pellen und in Scheiben schneiden.',
            'Skyr, Senf, Gurkenwasser, Salz und Pfeffer verrühren. Gurken und Zwiebel fein würfeln und mit dem Dressing unter die warmen Kartoffeln heben. 30 Minuten ziehen lassen.',
            'Schnitzel dünn klopfen, salzen und pfeffern. Nacheinander in Mehl, verquirltem Ei und Semmelbröseln wenden.',
            'Auf ein Blech mit Backpapier legen, dünn mit Öl bestreichen und bei 220 °C Umluft 12–15 Minuten knusprig backen (nach der Hälfte wenden).',
            'Mit Zitronenspalten und Kartoffelsalat servieren.'],
  frage='Zum Schnitzel: Kartoffelsalat oder Pommes?', tags='#schnitzel #kartoffelsalat #hausmannskost #familienessen #fitmitkev', name='Schnitzel mit Kartoffelsalat', menge='4 Portionen', emo='😋',
  prompt="A large round white plate"+FORM.replace('dish','plate')+"with two golden brown crispy breaded thin schnitzel cutlets with a fresh lemon wedge on top, beside them a generous portion of creamy potato salad with round potato slices, small green pickle cubes and small red onion cubes, a plain fork on the right beside the plate."),
 AfterEightKuchen=dict(key='AfterEightKuchen', suess=True, hook='Es ist nach acht:', titel=['AFTER-EIGHT-','KUCHEN'], portion='pro Stück', anzahl=12, vs=390,
  zutaten=[Z('4 Stück','Eier','eier','ei',st=4), Z('130 g','Erythrit','erythrit','erythrit',130), Z('100 g','Dinkelmehl','dinkelmehl','dinkelmehl',100), Z('30 g','Backkakao','backkakao','kakao',30),
           Z('500 g','Skyr','skyr','skyr',500), Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200), Z('80 g','Zartbitterschokolade','zartbitterschokolade','schokolade',80), Z('6 Stück','After Eight','minztafel','minztafel',50)],
  ex=['40 ml neutrales Öl, 2 EL Milch','1 TL Backpulver','1 Päckchen Sofort-Gelatine','10 g frische Minze, dazu 2–3 Tropfen Pfefferminzöl für Lebensmittel'], exnut=[[331,0,0,36.8],[14,1,1.5,0.5]],
  intro='Irgendjemand bekommt zu Weihnachten immer eine Packung After Eight. Sechs Stück davon wandern bei mir auf diesen Kuchen: dunkler Schokoboden, eine dicke Creme mit frischer Minze und ein glänzender Guss obendrauf. Kalt aus dem Kühlschrank schmeckt er am besten: {k} kcal und {p} g Eiweiß pro Stück statt 390!',
  schritte=['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und eine Springform (24 cm) mit Backpapier auslegen. Eier mit 80 g Erythrit 4 Minuten schaumig schlagen, 100 g Skyr und das Öl unterrühren. Mehl, Kakao und Backpulver mischen und unterheben. 25 Minuten backen und auskühlen lassen.',
            'Die Minze sehr fein hacken. 400 g Skyr, Frischkäse und 50 g Erythrit glatt rühren, die Minze unterrühren, mit Pfefferminzöl abschmecken und die Sofort-Gelatine einrühren. Auf den Boden streichen und 1 Stunde kalt stellen.',
            'Die Schokolade mit der Milch schmelzen, etwas abkühlen lassen und dünn über die Creme gießen.',
            'Die After Eight diagonal halbieren und hineinstecken. Noch einmal 1 Stunde kalt stellen und in 12 Stücke schneiden.'],
  frage='Minze und Schokolade: himmlisch oder wie Zahnpasta?', tags='#aftereight #minzschokolade #schokokuchen #torte #fitmitkev', name='After-Eight-Kuchen', menge='12 Stücke, Springform 24 cm', emo='🌿',
  prompt="A round chocolate mint cake on a round white cake plate"+FORM.replace('dish','plate')+"a dark chocolate sponge base, a very thick smooth white mint cream layer and a thin glossy dark chocolate glaze on top, decorated with a ring of twelve small thin dark chocolate triangles standing in the glaze, one slice cut out and lying on a small white plate in front clearly showing the dark sponge, the thick white cream and the glossy dark glaze, a plain fork beside the small plate."),
 Mandelkuchen=dict(key='Mandelkuchen', suess=True, hook='Saftig bis zum letzten Stück:', titel=['MANDELKUCHEN OHNE','MEHL & BUTTER'], portion='pro Stück', anzahl=12, vs=380,
  zutaten=[Z('5 Stück','Eier','eier','ei',st=5), Z('200 g','Gemahlene Mandeln','gemahlene_mandeln','mandeln',200), Z('150 g','Skyr','skyr','skyr',150), Z('120 g','Erythrit','erythrit','erythrit',120),
           Z('1 Stück','Zitrone (Schale)','zitrone','zitrone',0), Z('20 g','Mandelblättchen','mandelblaettchen','mandelblaettchen',20)],
  ex=['1 TL Backpulver','etwas Puder-Erythrit oder Puderzucker zum Bestäuben'], exnut=[],
  intro='Manchmal braucht ein Kuchen gar nicht viel: gemahlene Mandeln statt Mehl, Skyr statt Butter, dazu Eier und etwas Zitronenschale. Er geht nur wenig auf, bleibt dafür tagelang saftig und schmeckt am zweiten Tag sogar noch besser: {k} kcal und {p} g Eiweiß pro Stück statt 380 für ein Stück klassischen Mandelkuchen!',
  schritte=['Den Ofen auf 170 °C Ober-/Unterhitze vorheizen und eine Springform (24 cm) mit Backpapier auslegen.',
            'Die Eier trennen. Eigelb, 80 g Erythrit, Skyr und die abgeriebene Zitronenschale cremig rühren. Mandeln und Backpulver unterrühren.',
            'Das Eiweiß mit 40 g Erythrit steif schlagen und in zwei Portionen vorsichtig unterheben. In die Form füllen und mit den Mandelblättchen bestreuen.',
            '35 Minuten goldbraun backen (Stäbchenprobe), auskühlen lassen und vor dem Servieren bestäuben.'],
  frage='Kuchen ohne Mehl: Habt ihr das schon mal probiert?', tags='#mandelkuchen #ohnemehl #saftigerkuchen #backen #fitmitkev', name='Mandelkuchen ohne Mehl und Butter', menge='12 Stücke, Springform 24 cm', emo='😍',
  prompt="A flat round golden brown almond cake on a round white cake plate"+FORM.replace('dish','plate')+"the top covered with toasted flaked almonds and a light dusting of white powdered sugar, one slice cut out and lying on a small white plate in front clearly showing the moist dense pale yellow almond crumb, a plain fork beside the small plate."),
 Gluehweinkuchen=_rep('g115','Gluehweinkuchen',hook='Glühwein übrig?',vs=350,emo='🍷',
  intro='In der Flasche ist noch ein Rest Glühwein, aber niemand will ihn mehr trinken? Dann kommt er in den Teig: ein dunkler, saftiger Kastenkuchen mit gehackter Schokolade, Lebkuchengewürz und einem rosa Glühwein-Guss. Mit Skyr statt Butter: {k} kcal und {p} g Eiweiß pro Stück statt 350 für ein Stück vom Bäcker!',
  frage='Glühwein: lieber im Becher oder im Kuchen?',tags='#glühweinkuchen #kastenkuchen #resteverwertung #backen #fitmitkev',
  prompt="A dark brown rectangular loaf cake (chocolate mulled wine cake) on a light wooden board"+FORM.replace('dish','board')+"covered on top with a thick pale pink mulled wine icing running down the sides, three slices cut off and lying in front clearly showing the moist dark brown crumb with small melted dark chocolate pieces."),
)
NEU['Gluehweinkuchen']['schritte'][-1]+=' Essen Kinder mit, nimmst du einfach Kinderpunsch statt Glühwein.'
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
PLURAL={'PizzaSchnecken'}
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
_SUF=(" Homemade, standing on a light wooden table, behind it a plain warm beige wall with soft golden bokeh fairy lights out of focus, cozy warm Christmas mood, "
 "natural soft warm light, shallow depth of field, professional food photography, realistic, appetizing, slightly imperfect like homemade, already served, no hands, no people, "
 "no text, no packaging, no logos, no fir branches, nothing else on the table, the left third of the table is completely empty, the upper third of the image is plain warm beige background with a few bokeh lights.")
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
