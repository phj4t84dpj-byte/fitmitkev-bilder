# -*- coding: utf-8 -*-
# G113 – So 6.12.2026 (2. Advent, Nikolaus): 20 Rezeptbeiträge = 19 süß + 1 herzhafter Weihnachtsmarkt-Klassiker um 12:20
# (Kev 4.12., 10:22: „ja Weihnachtsmarkt klassiker klingt gut !“), dazu Mehrwert 17:45 und Buch-Rezept 20:15. Keine Bowls.
# Schon eingeplant und NICHT hier: 09:00 Glühwein-Skyr-Käsekuchen (tools/x1), 13:00 Löffel-Cookie (tools/us1).
# Fertig aus dem Samstagsbau (Boards G112-…, Texte tools/g112/g112_reserve.json): Honigkuchen vom Blech, Eierlikör-Streuselkuchen.
#
# NEU nach Kevs Regel vom 4.12., 11:14 („wenn wir Dinge haben die funktionieren, probier verschiedene Varianten aus,
# das ist ja dann keine Wiederhlung sondern was neues“) – Varianten der Treffer der letzten Tage:
#   Orangenkuchen ohne Mehl & Butter  <- Zitronenkuchen ohne Mehl und Butter (g94)
#   Mohn-Kirsch-Kuchen vom Blech      <- Mohnkuchen mit Skyr vom Blech (g108)
#   Lebkuchen-Schnitten mit Pflaumenmus <- Lebkuchen vom Blech (g91)
#   Cola-Kuchen vom Blech             <- Fanta-Kuchen vom Blech (g105)
#   Schmalzkuchen ohne Fritteuse      <- Mutzen ohne Fritteuse (g89)
#   Eiweißbrötchen                    <- Eiweißbrot aus Frischkäse (g106); Brot statt süß, Kev beim Zeigen darauf hinweisen
#   Flammkuchen-Langos (12:20, herzhaft) <- Langos ohne Fritteuse (g91), Kev 4.12., 10:26: „Wegen Langos - lass dir verschiedene Varianten einfallen“
# Komplett neu: Raffaello-Torte ohne Backen (Test 11:00, Klassiker), Florentiner, Haferflocken-Plätzchen.
# Wiederholer (alle zuletzt am oder vor dem 22.11. gelaufen, also 14 Tage Abstand; Auswahl nach Reichweite ÷ Tagesmitte, Zahlen nicht im Repo):
#   Blitz-Käsekuchen mit Keksboden (g96), Ofen-Donuts (gta), Kokosmakronen aus 3 Zutaten (g97), 1 Teig – 5 Sorten Plätzchen (g99),
#   Zimt-Schoko-Crossies (g98), Zimtschnecken-Skyr-Kuchen (g96). Rezept unverändert, Foto und Schriftzug neu.
# Buch-Rezept 20:15: Dampfnudeln mit Vanillesoße (1 von 37 aus „Festtagsküche in leicht“, Seite „Festtags-Desserts · 53“), Rezept und Werte wortgleich.
import sys, os, glob, importlib.util
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4, BLECH, BRETT, TELLER
SERIE='G113'
for _k,_v in {'schinkenwuerfel':(125,21,1,4)}.items(): NUT.setdefault(_k,_v)
def _rep(mod,key,hook,prompt,**kw):
    """Rezept unverändert aus einem früheren Tagesbau holen; Schriftzug und Foto neu, auf Wunsch auch Intro/Tags (kw)."""
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(f'{mod}_data_rep',f); m=importlib.util.module_from_spec(sp)
    sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    r=dict([x for x in m.R if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]
    r['hook']=hook; r['prompt']=prompt+P_END; r['rep']=mod; r.update(kw); r.setdefault('kurz',['–','–','–'])
    return r
PLATTE=" seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, "
NEU=dict(
 # ---------------- VARIANTEN DER TREFFER ----------------
 Orangenkuchen=dict(key='Orangenkuchen', suess=True, hook='Saftig & fruchtig:', titel=['ORANGENKUCHEN','OHNE MEHL & BUTTER'], portion='pro Stück', anzahl=8, vs=320,
  zutaten=[Z('150 g','Gemahlene Mandeln','gemahlene_mandeln','mandeln',150), Z('3 Stück','Eier','eier','ei',st=3), Z('200 g','Skyr','skyr','skyr',200),
           Z('70 g','Erythrit','erythrit','erythrit',70), Z('1 Stück','Bio-Orange','orange','orange',0), Z('1 TL','Backpulver','backpulver','backpulver',0)],
  ex=[], exnut=[(36,0.6,7,0.2)],   # Saft der Orange (ca. 80 ml)
  intro='Mein Zitronenkuchen ohne Mehl und Butter war bei euch der Renner, jetzt kommt die Winter-Version mit Orange: gemahlene Mandeln, Eier, Skyr und eine ganze Bio-Orange, obendrauf ein Orangenguss. Sechs Zutaten, eine Schüssel: {k} kcal und {p} g Eiweiß pro Stück statt 320 für das Stück Orangenkuchen vom Bäcker!',
  schritte=['Die Orangenschale fein abreiben, den Saft auspressen. Eier und 60 g Erythrit schaumig schlagen, Skyr, Orangenschale und die Hälfte vom Saft unterrühren.',
            'Gemahlene Mandeln und Backpulver unterheben, in eine Springform (20 cm) mit Backpapier füllen und bei 170 °C Ober-/Unterhitze 35–40 Minuten goldbraun backen.',
            'Den noch warmen Kuchen mehrmals einstechen und mit 3 EL Orangensaft tränken. Abkühlen lassen.',
            '10 g gemahlenes Erythrit mit 2 TL Orangensaft zu einem Guss verrühren und über den Kuchen streichen.'],
  frage='Orange oder Zitrone: Welcher Kuchen gewinnt bei euch?', tags='#orangenkuchen #ohnemehl #backen #advent #fitmitkev',
  prompt="A round golden orange almond cake about 5 cm tall on a round white cake plate seen from above at a 45 degree angle, the whole cake fully visible with empty table space left and right of it, the top covered with a thin glossy white icing glaze and sprinkled with fine orange zest, one slice cut out and lying on a small white plate in front showing the moist golden yellow crumb from the side, half an orange with the cut side up beside the plate."+P_END),
 MohnKirsch=dict(key='MohnKirsch', suess=True, hook='Drei Schichten vom Blech:', titel=['MOHN-KIRSCH-','KUCHEN'], portion='pro Stück', anzahl=20, vs=380,
  zutaten=[Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200), Z('4 Stück','Eier','eier','ei',st=4), Z('750 g','Skyr','skyr','skyr',750),
           Z('150 g','Mohn (gemahlen)','mohn','mohn',150), Z('400 ml','Milch (1,5 %)','milch','milch',400),
           Z('2 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',74), Z('150 g','Erythrit','erythrit','erythrit',150),
           Z('1 Glas','Sauerkirschen (350 g abgetropft)','sauerkirschen','sauerkirschen_glas',350)],
  ex=['40 g Butter (kalt)','1 TL Backpulver'], exnut=[(296,0.3,0.2,32.8)],
  intro='Mein Mohnkuchen mit Skyr kam bei euch richtig gut an, deshalb gibt es ihn jetzt mit Kirschen: dünner Mürbeteig, dicke Mohnschicht, saftige Sauerkirschen und obendrauf die cremige Skyr-Schicht. Mit Skyr statt Quark und Sahne: {k} kcal und {p} g Eiweiß pro Stück statt 380 für ein Stück vom Bäcker!',
  schritte=['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen. Mehl, Butter, 1 Ei, 30 g Erythrit und Backpulver verkneten und auf ein Blech (30 × 40 cm) mit Backpapier drücken.',
            '5 EL von der kalten Milch mit 1 Päckchen Puddingpulver glatt rühren. Die restliche Milch mit Mohn und 40 g Erythrit aufkochen, das Puddingpulver einrühren und 1 Minute köcheln lassen.',
            'Die Mohnmasse auf den Boden streichen und die abgetropften Kirschen darauf verteilen.',
            'Skyr, 3 Eier, das zweite Puddingpulver und 80 g Erythrit glatt rühren, über Mohn und Kirschen streichen und 40–45 Minuten backen. Abkühlen lassen und in 20 Stücke schneiden.'],
  frage='Mohnkuchen: pur oder mit Kirschen?', tags='#mohnkuchen #kirschen #blechkuchen #backen #fitmitkev',
  prompt=BLECH+"a German poppy seed cherry cheesecake sheet cake seen from above at a 45 degree angle, the whole tray fully visible with empty table space left and right of it, cut into square pieces, a smooth pale golden cream top, two pieces on a small white plate in front clearly showing the layers from the side: a thin golden shortcrust base, a thick dark grey-blue poppy seed layer with dark red sour cherries in it and a creamy white top layer, a small bowl of dark red sour cherries beside the tray."+P_END),
 LebkSchnitten=dict(key='LebkSchnitten', suess=True, hook='Gefüllt & saftig:', titel=['LEBKUCHEN-SCHNITTEN','MIT PFLAUMENMUS'], portion='pro Stück', anzahl=24, vs=170,
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300), Z('60 g','Gemahlene Mandeln','gemahlene_mandeln','mandeln',60), Z('60 g','Honig','honig','honig',60),
           Z('80 g','Erythrit','erythrit','erythrit',80), Z('2 Stück','Eier','eier','ei',st=2), Z('150 g','Skyr','skyr','skyr',150),
           Z('200 g','Pflaumenmus','pflaumenmus','pflaumenmus',200), Z('60 g','Zartbitterschokolade','zartbitterschokolade','schokolade',60)],
  ex=['3 TL Lebkuchengewürz, 20 g Backkakao','2 TL Backpulver'], exnut=[(70,4.4,2,4)],
  intro='Mein Lebkuchen vom Blech war einer eurer Lieblinge, jetzt kommt er gefüllt: zwei weiche Lebkuchen-Schichten, dazwischen Pflaumenmus, obendrauf Zartbitterschokolade. Ohne Ausrollen und ohne Ausstechen, saftig dank Skyr: {k} kcal pro Stück statt 170 für ein gleich großes Stück gefüllten Lebkuchen aus der Packung!',
  schritte=['Mehl, Mandeln, Kakao, Backpulver und Lebkuchengewürz mischen. Honig, Erythrit, Eier und Skyr verrühren und alles zu einem weichen Teig verarbeiten.',
            'Auf ein Backblech (30 × 40 cm) mit Backpapier streichen und bei 170 °C Ober-/Unterhitze 18–20 Minuten backen. Abkühlen lassen und quer halbieren.',
            'Eine Hälfte mit dem Pflaumenmus bestreichen und die zweite Hälfte daraufsetzen.',
            'Die Schokolade schmelzen, oben verstreichen und fest werden lassen. In 24 Stücke schneiden.'],
  frage='Lebkuchen: lieber gefüllt oder pur?', tags='#lebkuchen #pflaumenmus #weihnachtsbäckerei #backen #fitmitkev',
  prompt="Square filled German gingerbread slices stacked on a white plate seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, each slice made of two soft dark brown spiced cake layers with a thin dark purple plum jam filling in between and a glossy dark chocolate glaze on top, one slice in front lying on its side clearly showing the two cake layers and the plum jam filling, a small bowl of dark plum jam and a cinnamon stick beside the plate."+P_END),
 ColaKuchen=dict(key='ColaKuchen', suess=True, hook='Wie beim Kindergeburtstag:', titel=['COLA-KUCHEN','VOM BLECH'], portion='pro Stück', anzahl=20, vs=300,
  zutaten=[Z('4 Stück','Eier','eier','ei',st=4), Z('150 g','Erythrit','erythrit','erythrit',150), Z('200 ml','Cola Zero','cola_zero','fanta',200),
           Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('30 g','Backkakao','backkakao','kakao',30), Z('500 g','Skyr','skyr','skyr',500),
           Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200), Z('30 g','Zartbitterschokolade','zartbitterschokolade','schokolade',30)],
  ex=['50 ml neutrales Öl, 1 Päckchen Backpulver','1 Päckchen Sofort-Gelatine'], exnut=[(450,0,0,50)],
  intro='Wer den Fanta-Kuchen kennt, kennt auch seinen dunklen Bruder: den Cola-Kuchen vom Kindergeburtstag. Ein lockerer Schokoteig mit Cola, darauf eine dicke weiße Creme und Schokoraspel. Bei mir mit Cola Zero und Skyr statt Sahne und Schmand: {k} kcal und {p} g Eiweiß pro Stück statt 300 vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech (30 × 40 cm) mit Backpapier auslegen.',
            'Die Eier mit 100 g Erythrit 3 Minuten schaumig schlagen. Öl und Cola unterrühren, Mehl, Kakao und Backpulver kurz unterheben. Auf das Blech streichen und 15–18 Minuten backen, dann auskühlen lassen.',
            'Skyr, Frischkäse und restliches Erythrit glatt rühren, die Sofort-Gelatine einrühren und die Creme auf den Boden streichen.',
            'Die Schokolade fein raspeln, darüberstreuen und den Kuchen mindestens 2 Stunden kalt stellen. In 20 Stücke schneiden.'],
  frage='Cola-Kuchen oder Fanta-Kuchen: Was gab es bei euch auf dem Kindergeburtstag?', tags='#colakuchen #blechkuchen #kindheit #backen #fitmitkev',
  prompt="A rectangular sheet cake on a light wooden board seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, a few squares already cut: a dark brown chocolate sponge base with a thick layer of white cream on top, sprinkled with fine dark chocolate shavings, one square slice on a small white plate in front clearly showing the dark chocolate sponge and the thick white cream layer from the side, a small plain glass of dark cola without ice beside the board."+P_END),
 Schmalzkuchen=dict(key='Schmalzkuchen', suess=True, hook='Wie vom Weihnachtsmarkt:', titel=['SCHMALZKUCHEN','OHNE FRITTEUSE'], portion='pro Stück', anzahl=40, vs=50,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('150 g','Magerquark','magerquark','quark',150), Z('1 Stück','Ei','ei','ei',st=1),
           Z('40 g','Erythrit','erythrit','erythrit',40), Z('2 TL','Backpulver','backpulver','backpulver',0), Z('4 EL','Milch (1,5 %)','milch','milch',60),
           Z('1 EL','Öl','oel','oel',10), Z('20 g','Puder-Erythrit','puderzucker','puderery',20)],
  ex=['1 TL Vanilleextrakt','Prise Salz'], exnut=[],
  intro='Schmalzkuchen gehören zum Weihnachtsmarkt wie der Glühwein: kleine goldbraune Teigkissen, dick mit Puder bestäubt, direkt aus der Tüte. Meine kommen aus dem Ofen statt aus dem Fett, der Quark-Teig ist in 5 Minuten geknetet: {k} kcal pro Stück statt 50 für die frittierten vom Stand!',
  schritte=['Quark, Ei, 3 EL Milch, Öl, Erythrit, Vanille und eine Prise Salz verrühren. Mehl und Backpulver zügig unterkneten, bis ein glatter Teig entsteht.',
            'Auf wenig Mehl 1 cm dick ausrollen und in etwa 40 kleine Rauten (3 cm) schneiden.',
            'Auf ein Blech mit Backpapier setzen, dünn mit der restlichen Milch bestreichen und bei 200 °C Ober-/Unterhitze 9–11 Minuten goldbraun backen (im Airfryer 6–7 Minuten bei 180 °C).',
            'Noch warm dick mit Puder-Erythrit bestäuben und am besten sofort essen.'],
  frage='Schmalzkuchen oder Mutzen: Was holst du dir auf dem Weihnachtsmarkt?', tags='#schmalzkuchen #weihnachtsmarkt #ohnefritteuse #fitmitkev',
  prompt="A white plate piled high with many small golden brown diamond-shaped puffy pillows of baked dough (German Schmalzkuchen, bite-sized puffy pastry pieces), generously dusted with white powdered sugar,"+PLATTE+"a few pieces lying on the table in front, one broken open showing a fluffy light inside, a little powdered sugar dusted on the wooden table."+P_END),
 Eiweissbroetchen=dict(key='Eiweissbroetchen', suess=False, hook='Ohne Mehl & ohne Hefe:', titel=['EIWEISS-','BRÖTCHEN'], portion='pro Brötchen', anzahl=8, vs=250,
  zutaten=[Z('250 g','Körniger Frischkäse','huettenkaese','huettenkaese',250), Z('2 Stück','Eier','eier','ei',st=2),
           Z('220 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',220), Z('30 g','Leinsamen (geschrotet)','leinsamen','leinsamen',30),
           Z('30 g','Kürbiskerne','kuerbiskerne','kuerbiskerne',30), Z('1 Päckchen','Backpulver','backpulver','gewuerz_',15)],
  ex=['1 TL Salz, 1 TL Brotgewürz'], exnut=[],
  intro='Mein Eiweißbrot aus körnigem Frischkäse war einer eurer liebsten Beiträge, jetzt gibt es dasselbe als Brötchen fürs Sonntagsfrühstück: ohne Mehl, ohne Hefe, ohne Gehzeit. Verrühren, formen, backen: {k} kcal und {p} g Eiweiß pro Brötchen statt 250 für ein Körnerbrötchen vom Bäcker, das nur rund 8 g Eiweiß hat!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Blech mit Backpapier belegen.',
            'Körnigen Frischkäse und Eier mit einer Gabel oder dem Pürierstab grob glatt rühren. Haferflocken, Leinsamen, Backpulver, Salz und Brotgewürz unterrühren und 10 Minuten quellen lassen.',
            'Mit feuchten Händen 8 Brötchen formen, aufs Blech setzen, mit den Kürbiskernen bestreuen und diese leicht andrücken.',
            '25–30 Minuten goldbraun backen und auf einem Gitter abkühlen lassen.'],
  frage='Sonntagsbrötchen: süß oder herzhaft belegt?', tags='#eiweißbrötchen #frühstück #highprotein #ohnemehl #fitmitkev',
  prompt="Eight round rustic homemade oat protein bread rolls with a golden brown crust topped with green pumpkin seeds on a light wooden board seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, one roll in front cut in half showing a moist light beige crumb with visible oat flakes and flax seeds, nothing spread on it."+P_END),
 # ---------------- 12:20 HERZHAFTER WEIHNACHTSMARKT-KLASSIKER ----------------
 FlammLangos=dict(key='FlammLangos', suess=False, hook='Knusprig aus der Pfanne:', titel=['FLAMMKUCHEN-','LANGOS'], portion='pro Stück', anzahl=4, vs=700,
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300), Z('250 g','Skyr (Teig und Creme)','skyr','skyr',250), Z('1 Päckchen','Backpulver','backpulver','backpulver',0),
           Z('50 g','Frischkäse light','frischkaese_light','frischkaese',50), Z('1 Stück','Rote Zwiebel','rote_zwiebel','zwiebel',st=1),
           Z('100 g','Schinkenwürfel (mager)','kochschinken','schinkenwuerfel',100), Z('1 EL','Öl','oel','oel',10), Z('½ Bund','Schnittlauch','schnittlauch','schnittlauch',0)],
  ex=['100 ml lauwarmes Wasser','1 TL Salz, Pfeffer'], exnut=[],
  intro='Der Langos ohne Fritteuse war diese Woche euer Liebling, deshalb kommt jetzt die Flammkuchen-Variante: knuspriger Fladen aus der Pfanne, Skyr-Frischkäse-Creme statt Schmand, dazu knusprige Schinkenwürfel, rote Zwiebeln und Schnittlauch. {k} kcal und {p} g Eiweiß pro Langos statt rund 700 für den frittierten vom Stand!',
  schritte=['Mehl, 150 g Skyr, Backpulver, ½ TL Salz und 100 ml lauwarmes Wasser zu einem glatten Teig kneten, in 4 Stücke teilen und jedes dünn zu einem Fladen ausrollen.',
            'Eine beschichtete Pfanne mit wenig Öl stark erhitzen und die Fladen je 2–3 Minuten pro Seite backen, bis sie Blasen werfen und goldbraun sind.',
            'Die Schinkenwürfel in der Pfanne ohne weiteres Fett knusprig braten. Die Zwiebel in feine Ringe schneiden.',
            '100 g Skyr mit Frischkäse, Salz und Pfeffer verrühren, auf die heißen Fladen streichen und mit Schinken, Zwiebelringen und Schnittlauchröllchen belegen.'],
  frage='Langos: Flammkuchen-Art oder klassisch mit Knoblauch und Käse?', tags='#langos #flammkuchen #weihnachtsmarkt #ohnefritteuse #fitmitkev',
  prompt="A white plate with one round golden brown crispy Hungarian langos flatbread with puffy bubbly edges, spread with a thick layer of white cream, topped with small crispy pink ham cubes, thin red onion rings and finely chopped green chives,"+PLATTE+"one piece of the langos torn off in front showing a soft fluffy inside, plain and simple, no cheese."+P_END),
 # ---------------- 11:00 TEST: KLASSIKER, KOMPLETT NEU ----------------
 RaffaelloTorte=dict(key='RaffaelloTorte', suess=True, hook='Ohne Backen:', titel=['RAFFAELLO-','TORTE'], portion='pro Stück', anzahl=12, vs=450,
  zutaten=[Z('20 Stück','Löffelbiskuits','loeffelbiskuit','loeffelbiskuit',st=20), Z('500 g','Skyr','skyr','skyr',500), Z('250 g','Magerquark','magerquark','quark',250),
           Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200), Z('100 g','Kokosraspel','kokosraspel','kokosraspel',100),
           Z('90 g','Erythrit','erythrit','erythrit',90), Z('30 g','Mandeln (ganz)','mandeln','mandeln',30), Z('6 Blatt','Gelatine','gelatine','gelatine',10)],
  ex=['150 ml Milch (1,5 %)','1 TL Vanilleextrakt'], exnut=[(70,5.1,7.4,2.3)],
  intro='Raffaello als Torte, ganz ohne Backen: ein Boden aus Löffelbiskuits, darauf eine dicke Kokos-Creme, obendrauf Kokosraspel und Mandeln. Schmeckt wie die weiße Kugel aus der Packung, nur mit Skyr und Quark statt Sahne und Mascarpone: {k} kcal und {p} g Eiweiß pro Stück statt 450 für das Stück klassische Raffaello-Torte!',
  schritte=['Den Boden einer Springform (26 cm) mit Backpapier auslegen, die Löffelbiskuits dicht an dicht hineinlegen (Lücken mit Bruchstücken füllen) und mit 100 ml Milch beträufeln.',
            'Gelatine 5 Minuten in kaltem Wasser einweichen. Skyr, Quark, Frischkäse, Erythrit, Vanille und 70 g Kokosraspel glatt rühren.',
            'Gelatine ausdrücken und in 50 ml heißer (nicht kochender) Milch auflösen. Erst 3 EL Creme einrühren, dann alles zügig unter die restliche Creme rühren.',
            'Die Creme auf dem Boden glatt streichen, mit den restlichen Kokosraspeln bestreuen und mit den Mandeln verzieren. Mindestens 4 Stunden, am besten über Nacht, kalt stellen.'],
  frage='Raffaello oder Rocher: Was nimmst du zuerst vom Teller?', tags='#raffaellotorte #ohnebacken #kokos #torte #fitmitkev',
  prompt="A round white no-bake coconut cream cake about 6 cm tall on a round white cake plate seen from above at a 45 degree angle, the whole cake fully visible with empty table space left and right of it, the top completely covered with white shredded coconut and decorated with a ring of whole brown almonds with skin, one slice cut out and lying on a small white plate in front clearly showing from the side a thin base of pale ladyfinger biscuits and a thick smooth white coconut cream layer, a small heap of shredded coconut and a few whole brown almonds beside the plate, no chocolate, no pralines, no balls."+P_END),
 # ---------------- PLÄTZCHEN, KOMPLETT NEU ----------------
 Florentiner=dict(key='Florentiner', suess=True, hook='Knusprig wie vom Konditor:', titel=['FLORENTINER','OHNE BUTTER'], portion='pro Stück', anzahl=20, vs=90,   # gleich großer klassischer Florentiner (rund 17 g, gut 500 kcal je 100 g); im Plätzchen-Check MW9 stand „ca. 80“ für kleinere
  zutaten=[Z('150 g','Mandelblättchen','mandelblaettchen','mandelblaettchen',150), Z('2 Stück','Eiweiß','eiweiss','eiweiss',70), Z('50 g','Erythrit','erythrit','erythrit',50),
           Z('20 g','Honig','honig','honig',20), Z('1 Stück','Bio-Orange (Abrieb)','orange','orange',0), Z('60 g','Zartbitterschokolade','zartbitterschokolade','schokolade',60)],
  ex=['Prise Salz'], exnut=[],
  intro='Florentiner sind die Edel-Plätzchen vom Konditor: hauchdünn, knusprig, karamellig, unten Schokolade. Klassisch mit Butter, Sahne und viel Zucker, bei mir halten Eiweiß und ein Löffel Honig die Mandeln zusammen. Nur 6 Zutaten, in 10 Minuten auf dem Blech: {k} kcal pro Stück statt rund 90 für einen gleich großen klassischen Florentiner!',
  schritte=['Eiweiß mit Erythrit, Honig, Orangenabrieb und einer Prise Salz verrühren (nicht steif schlagen). Die Mandelblättchen unterheben, bis alle überzogen sind.',
            'Mit einem Esslöffel 20 Häufchen mit Abstand auf zwei Bleche mit Backpapier setzen und mit einer feuchten Gabel hauchdünn flach drücken.',
            'Bei 170 °C Ober-/Unterhitze 10–12 Minuten goldbraun backen und auf dem Blech vollständig auskühlen lassen, erst dann werden sie knusprig.',
            'Die Schokolade schmelzen, die Unterseiten damit bestreichen und mit der Schokoseite nach oben fest werden lassen.'],
  frage='Florentiner: selbst backen oder lieber vom Konditor?', tags='#florentiner #plätzchen #weihnachtsbäckerei #backen #fitmitkev',
  prompt="A white plate piled with thin round golden brown crispy almond lace cookies (Florentines) made of caramelized flaked almonds, a few of them turned over showing a smooth dark chocolate coated underside,"+PLATTE+"three cookies lying on the table in front, one of them broken in half, a small heap of flaked almonds and half an orange beside the plate."+P_END),
 Haferplaetzchen=dict(key='Haferplaetzchen', suess=True, hook='Omas Knusper-Klassiker:', titel=['HAFERFLOCKEN-','PLÄTZCHEN'], portion='pro Stück', anzahl=30, vs=75,
  zutaten=[Z('200 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',200), Z('60 g','Butter (weich)','butter','butter',60), Z('1 Stück','Ei','ei','ei',st=1),
           Z('80 g','Erythrit','erythrit','erythrit',80), Z('60 g','Dinkelmehl','dinkelmehl','dinkelmehl',60), Z('100 g','Skyr','skyr','skyr',100), Z('1 TL','Zimt','zimt','zimt',0)],
  ex=['1 TL Backpulver','Prise Salz'], exnut=[],
  intro='Haferflockenplätzchen wie bei Oma: außen knusprig, innen weich, mit einem Hauch Zimt. Der Teig ist in 5 Minuten gerührt, ohne Ausrollen und ohne Ausstechen. Mit halb so viel Butter und Skyr im Teig: {k} kcal pro Stück statt 75 für ein klassisches Haferflockenplätzchen!',
  schritte=['Butter mit Erythrit cremig rühren, dann Ei und Skyr unterrühren.',
            'Haferflocken, Mehl, Backpulver, Zimt und eine Prise Salz unterrühren und den Teig 15 Minuten quellen lassen.',
            'Mit zwei Teelöffeln 30 Häufchen auf zwei Bleche mit Backpapier setzen und leicht flach drücken.',
            'Bei 180 °C Ober-/Unterhitze 12–14 Minuten goldbraun backen und auf dem Blech abkühlen lassen.'],
  frage='Haferflockenplätzchen: pur, mit Rosinen oder mit Schokolade?', tags='#haferflockenplätzchen #plätzchen #weihnachtsbäckerei #wiebeioma #fitmitkev',
  prompt="A white plate piled with small round rustic golden brown oatmeal cookies with a rough surface of visible oat flakes,"+PLATTE+"a few cookies lying on the table in front, one broken in half showing a soft light inside, a small heap of rolled oats and a cinnamon stick beside the plate, no chocolate, no raisins."+P_END),
 # ---------------- 20:15 BUCH-REZEPT (wortgleich aus „Festtagsküche in leicht“, Werte fest wie gedruckt) ----------------
 DampfnudelnBuch=dict(key='DampfnudelnBuch', suess=True, hook='1 von 37 aus meinem Buch:', titel=['DAMPFNUDELN','MIT VANILLESOSSE'], portion='pro Portion', anzahl=8, vs=450, fix=(245,10,None,None),
  zutaten=[Z('400 g','Dinkelmehl','dinkelmehl','dinkelmehl',400), Z('½ Würfel','Frische Hefe','frische_hefe','hefe',21), Z('450 ml','Milch (1,5 %)','milch','milch',450),
           Z('100 g','Skyr','skyr','skyr',100), Z('1 Stück','Ei','ei','ei',st=1), Z('60 g','Erythrit','erythrit','erythrit',60),
           Z('15 g','Butter','butter','butter',15), Z('1 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',37)],
  ex=['150 ml Wasser','1 Prise Salz'], exnut=[],
  intro='', schritte=[], frage='Dampfnudeln: mit Vanillesoße oder mit Mohn und Pflaumenmus?', tags='#dampfnudeln #vanillesoße #wiebeioma #rezeptbuch #fitmitkev',
  prompt="A dark pan with six round fluffy white steamed yeast dumplings (German Dampfnudeln) with a smooth pale top, in front of it a small white plate with one single dumpling with a golden brown crispy bottom, generously covered with creamy pale yellow vanilla sauce, seen from above at a 45 degree angle, the pan and the plate fully visible with empty table space left and right of them, a small white jug of vanilla sauce beside the plate."+P_END),
)
# ---------------- WIEDERHOLER: Rezept unverändert, Schriftzug und Foto neu ----------------
REP=dict(
 BlitzKaesekuchen=_rep('g96','BlitzKaesekuchen','Eine Schüssel, 10 Minuten:',
  "A round baked cheesecake with a thin cookie crumb base, about 5 cm tall, on a round white cake plate seen from above at a 45 degree angle, the whole cake fully visible with empty table space left and right of it, a smooth golden yellow top with slightly darker golden edges, one slice cut out and lying on a small white plate in front showing the creamy white smooth filling and the thin cookie base from the side, two plain rectangular butter biscuits with scalloped edges beside the plate."),
 Donuts=_rep('gta','Donuts','Aus dem Ofen statt frittiert:',
  "Six baked ring donuts on a white plate seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, the tops dipped in glossy dark chocolate glaze and decorated with a few colorful sugar sprinkles, one donut lying on the table in front with a bite taken out showing the soft pale baked crumb.",
  intro='Donuts wie vom Bäcker, nur aus dem Ofen statt aus der Fritteuse: Skyr-Teig in die Donutform, 12 Minuten backen, in Zartbitterschokolade tunken und Streusel drauf. {k} kcal und {p} g Eiweiß pro Donut statt 300 für den Donut vom Bäcker!',
  tags='#donuts #ohnefritteuse #backen #fitmitkev'),
 Kokosmakronen=_rep('g97','Kokosmakronen','Aus nur 3 Zutaten:',
  "Homemade coconut macaroons: small rough white mounds of shredded coconut with golden brown toasted tips, arranged on a light wooden board seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, two macaroons lying on the table in front, one of them broken open showing the moist white inside, a little shredded coconut scattered beside, no chocolate.",
  intro='Drei Zutaten, kein Mehl, keine Butter: Eiweiß steif schlagen, Kokosraspel und Süße unterheben, 15 Minuten backen. Außen knusprig, innen saftig, 25 Stück vom Blech: {k} kcal pro Makrone statt 110 für die Kokosmakrone vom Bäcker!',
  tags='#kokosmakronen #plätzchen #weihnachtsbäckerei #fitmitkev'),
 EinTeig=_rep('g99','EinTeig','Nur einmal kneten:',
  "A light wooden board with five different kinds of small homemade Christmas cookies arranged in five neat rows: pale golden star-shaped butter cookies, star-shaped cookies sprinkled with brown cinnamon, dark brown chocolate star-shaped cookies, pale round thumbprint cookies coated in white shredded coconut with a glossy red jam center, and dark brown chocolate thumbprint cookies with a glossy red jam center, seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, a few cookies lying on the table in front, a small star-shaped metal cookie cutter beside."),
 Crossies=_rep('g98','Crossies','Nur 4 Zutaten:',
  "Many small irregular rough rocky clusters made of crunchy golden cornflakes glued together with glossy dark chocolate, individual cornflake flakes clearly visible sticking out of every cluster, a few toasted flaked almonds on them, lying in rows on a sheet of white baking paper on a light wooden board seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, three clusters on the table in front, a cinnamon stick beside, no cake, no brownies, no squares."),
 ZimtschneckenSkyrKuchen=_rep('g96','ZimtschneckenSkyrKuchen','Wie eine riesige Zimtschnecke:',
  "A round pale golden crustless cheesecake on a round white cake plate seen from above at a 45 degree angle, the whole cake fully visible with empty table space left and right of it, a clearly visible brown cinnamon spiral swirl pattern on top and thin lines of white cream cheese glaze drizzled over it, one slice cut out and lying on a small white plate in front showing the creamy pale filling with brown cinnamon streaks from the side, two cinnamon sticks beside the plate.",
  intro='Mein Skyr-Kuchen als Zimtschnecke: cremige Vanille-Skyr-Masse, darin ein Zimt-Butter-Strudel, obendrauf der typische Frischkäse-Guss. Ohne Boden, in einer Schüssel gerührt, 12 Stücke: {k} kcal und {p} g Eiweiß pro Stück statt 400 für den Zimtschnecken-Kuchen vom Bäcker!'),
)
for _k,_r in NEU.items(): _r['kurz']=['–','–','–']
ALLE={**NEU,**REP}
import suesse; suesse.wahl(ALLE)   # „Erythrit oder … g Zucker“ auf Kachel und im Kommentar (Kev 4.12., 00:10 „Ok“); das Buch-Rezept (fix) bleibt wortgleich wie im Buch
R=list(ALLE.values())
PLURAL={'Schmalzkuchen','Eiweissbroetchen','Florentiner','Haferplaetzchen','Donuts','Kokosmakronen','Crossies','LebkSchnitten','DampfnudelnBuch'}
NAME={'Orangenkuchen':'Orangenkuchen ohne Mehl und Butter','MohnKirsch':'Mohn-Kirsch-Kuchen vom Blech','LebkSchnitten':'Lebkuchen-Schnitten mit Pflaumenmus',
      'ColaKuchen':'Cola-Kuchen vom Blech','Schmalzkuchen':'Schmalzkuchen ohne Fritteuse','Eiweissbroetchen':'Eiweißbrötchen aus körnigem Frischkäse',
      'FlammLangos':'Flammkuchen-Langos ohne Fritteuse','RaffaelloTorte':'Raffaello-Torte ohne Backen','Florentiner':'Florentiner ohne Butter',
      'Haferplaetzchen':'Haferflockenplätzchen wie bei Oma','DampfnudelnBuch':'Dampfnudeln mit Vanillesoße',
      'BlitzKaesekuchen':'Blitz-Käsekuchen mit Keksboden','Donuts':'Donuts aus dem Ofen','Kokosmakronen':'Kokosmakronen aus 3 Zutaten',
      'EinTeig':'1 Teig – 5 Sorten Plätzchen','Crossies':'Zimt-Schoko-Crossies','ZimtschneckenSkyrKuchen':'Zimtschnecken-Skyr-Kuchen'}
MENGE={'Orangenkuchen':'8 Stücke, Springform 20 cm','MohnKirsch':'20 Stücke, Blech 30 × 40 cm','LebkSchnitten':'24 Stücke','ColaKuchen':'20 Stücke, Blech 30 × 40 cm',
       'Schmalzkuchen':'ca. 40 Stück','Eiweissbroetchen':'8 Brötchen','FlammLangos':'4 Stück','RaffaelloTorte':'12 Stücke, Springform 26 cm',
       'Florentiner':'20 Stück','Haferplaetzchen':'30 Stück','DampfnudelnBuch':'8 Dampfnudeln',
       'BlitzKaesekuchen':'8 Stücke, Springform 20 cm','Donuts':'6 Stück','Kokosmakronen':'25 Stück','EinTeig':'50 Plätzchen','Crossies':'20 Stück',
       'ZimtschneckenSkyrKuchen':'12 Stücke, Springform 26 cm'}
EMO={'Orangenkuchen':'🍊','MohnKirsch':'😍','LebkSchnitten':'🤤','ColaKuchen':'🥰','Schmalzkuchen':'😋','Eiweissbroetchen':'💪','FlammLangos':'🤤','RaffaelloTorte':'🥥',
     'Florentiner':'😍','Haferplaetzchen':'🤗','DampfnudelnBuch':'🥰','BlitzKaesekuchen':'😍','Donuts':'🍩','Kokosmakronen':'🥥','EinTeig':'🎄','Crossies':'😋',
     'ZimtschneckenSkyrKuchen':'🤤'}
# Kachel-Reihenfolge nur fürs Board (Rezepttext bleibt in Zubereitungs-Reihenfolge): kurzes Etikett in die Pfeil-Zeile,
# lange Etiketten („Erythrit oder … g Zucker“) nicht auf Höhe des Titels (Prüfung „TITEL ZU NAH“ im Render-Skript).
ORDER={'MohnKirsch':[0,2,3,4,6,5,1,7],'ColaKuchen':[0,2,3,4,1,6,5,7],'FlammLangos':[0,2,4,3,1,5,6,7],'RaffaelloTorte':[0,6,2,3,4,5,1,7],
       'Donuts':[0,1,2,3,6,5,4,7],'Kokosmakronen':[0,2,1]}
TILES='/home/claude/fitmitkev-bilder/tools/tiles_orig'

if __name__=='__main__':
    for r in R:
        k,p,c,f=macros4(r); assert r['vs']>k and len(r['zutaten'])<=8 and k<=500, (r['key'],k,r['vs'])
        txt=r['intro']+' '.join(r['schritte'])+r['frage']+r['tags']
        for w in ('abnehm','esn ','melly','gta','miracel','ohne zucker','zugesetzter zucker','#gesundbacken','höflich'): assert w not in txt.lower(), (r['key'],w)
        import re; assert not re.search(r'\bUSA\b|[Aa]merika', txt), (r['key'],'USA im Text')
        for z in r['zutaten']:
            if not os.path.exists(f"{TILES}/{z['tile']}.png"): print('   KACHEL FEHLT:',r['key'],z['tile'])
            assert len(z['name'])<=32, z['name']
        assert r['key'] in NAME and r['key'] in MENGE and r['key'] in EMO, r['key']
        print(f"{r['key']:24s} {k:4d} kcal {p:3d}P {str(c):>4}K {str(f):>4}F {r['portion']} × {r['anzahl']} vs {r['vs']} | {r['hook']} {' '.join(r['titel'])}"+(f"  [aus {r['rep']}]" if r.get('rep') else ''))
        if '-v' in sys.argv:
            for z in r['zutaten']: print('    ',z['menge'],z['name'])
    print('ok', len(R))
