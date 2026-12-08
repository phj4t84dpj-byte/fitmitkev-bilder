# -*- coding: utf-8 -*-
# G116 – Mi 9.12.2026, Test-Tag mit 10 Rezepten, dazu Mehrwert 17:45 (MW17) und Buch-Rezept 20:15.
# Plan nach der 50-Tage-Analyse (claude/analyse-50-tage-dezember.md): süße Treffer-Kandidaten auf 11–13 und 15–17 Uhr, kleine Zahl pro Stück,
# Kalter-Hund-Familie, Wölkchen/Makronen, Kirmes/Bäcker-Klassiker, Kinder-Süßigkeit-Bowls; kein Dessert im Glas, keine Klöße außer dem Buch-Rezept.
#   06:50 Hefezopf wie vom Bäcker      Wiederholer (g93, zuletzt 22.11.), neues Foto
#   08:20 Berliner aus dem Ofen         neu (Kirmes-/Bäcker-Familie)
#   09:40 Orangen-Wölkchen              Variante der Winter-Wölkchen (g102)
#   11:00 Zuckerkuchen vom Blech        TEST 11:00, komplett neu (Nostalgie-Klassiker)
#   11:40 Benjamin-Blümchen-Bowl        Wiederholer (g95, zuletzt 24.11.), neues Foto
#   12:20 Reibekuchen wie vom Weihnachtsmarkt   herzhaft, Wiederholer (g89, zuletzt 21.11.), neues Foto
#   13:00 Gewürzkuchen mit Käsekuchen-Schicht   USA-Test (Vorbild Pumpkin Cheesecake Bars), neu
#   14:20 Pingui-Bowl                   neu (Kinder-Süßigkeit-Bowl)
#   15:40 Kalter Hund mit Nougat        Variante der Kalter-Hund-Familie
#   16:40 Bethmännchen                  neu, kleine Zahl pro Stück
# Buch-Rezept 20:15: Germknödel ohne Hefe (wortgleich aus „Festtagsküche in leicht“, Festtags-Desserts · 52), Werte fest (fix).
import sys, os, importlib.util
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4, BLECH, BRETT, TELLER
SERIE='G116'
NUT.setdefault('nougatcreme',(530,6,57,31))
def _rep(mod,key,hook,prompt,**kw):
    """Rezept unverändert aus einem früheren Tagesbau holen; Schriftzug und Foto neu, auf Wunsch auch Intro/Tags (kw)."""
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(f'{mod}_data_rep',f); m=importlib.util.module_from_spec(sp)
    sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    r=dict([x for x in m.R if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]
    r['hook']=hook; r['prompt']=prompt+P_END; r['rep']=mod; r.update(kw); r.setdefault('kurz',['–','–','–'])
    return r
PLATTE=" seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, "
HOLZ=" seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, "
SCHALE=" seen from above at a 45 degree angle, the whole bowl fully visible with empty table space left and right of it, "
NEU=dict(
 # ---------------- WIEDERHOLER (Rezept gleich, neues Foto) ----------------
 Hefezopf=_rep('g93','Hefezopf','Sonntagsgefühl am Mittwoch:',
  "A big golden braided German yeast loaf (Hefezopf) with three thick strands, the shiny glazed top sprinkled with golden flaked almonds, on a light wooden board"+HOLZ+"three thick slices cut from the front end lying in front clearly showing the fluffy white crumb, a small bowl of strawberry jam and a small dish of butter beside the board, no glasses.",
  intro='Hefezopf wie vom Bäcker zum Frühstück: fluffig, goldbraun und mit Mandelblättchen obendrauf. Skyr im Teig ersetzt die Hälfte der Butter: {k} kcal und {p} g Eiweiß pro Scheibe statt 260 für eine Scheibe Butterzopf vom Bäcker!',
  frage='Hefezopf: mit Butter, mit Marmelade oder einfach pur?', tags='#hefezopf #wievombäcker #frühstück #fitmitkev', ex=['½ TL Salz','zum Servieren: etwas Butter oder Erdbeer-Fruchtaufstrich']),
 BenjaminBowl=_rep('g95','BenjaminBowl','Kennst du die noch?',
  "A small rectangular white ceramic baking dish"+SCHALE.replace('bowl','dish')+"filled with a dark chocolate sponge layer at the bottom, a thick smooth pink strawberry cream layer on top, small dollops of chocolate cream and a few colourful sugar sprinkles, a spoon has taken one scoop out of the front corner showing the dark sponge and the pink cream layer from the side, a few red strawberries beside the dish, no glasses, no jars."),
 Reibekuchen=_rep('g89','Reibekuchen','Wie vom Weihnachtsmarkt:',
  "A white plate"+PLATTE+"with three crispy golden brown round potato pancakes (German Reibekuchen, flat round grated potato fritters with crispy lacy edges) slightly overlapping, a big spoonful of pale yellow apple sauce beside them on the plate, a fork on the plate, one pancake cut open in front showing the grated potato texture, a small white bowl of apple sauce beside the plate.",
  titel=['REIBEKUCHEN','MIT APFELMUS']),
 # ---------------- VARIANTEN DER TREFFER-FAMILIEN ----------------
 OrangenWoelkchen=dict(key='OrangenWoelkchen', suess=True, hook='Zergehen auf der Zunge:', titel=['ORANGEN-','WÖLKCHEN'], portion='pro Stück', anzahl=30, vs=80,
  zutaten=[Z('200 g','Magerquark','magerquark','quark',200), Z('100 g','Gemahlene Mandeln','gemahlene_mandeln','mandeln',100), Z('80 g','Speisestärke','speisestaerke','speisestaerke',80),
           Z('60 g','Erythrit','erythrit','erythrit',60), Z('1 Stück','Ei','ei','ei',st=1), Z('1 Stück','Bio-Orange (Abrieb)','orange','orange',0),
           Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',0)],
  ex=['1 TL Backpulver, 1 Prise Salz','Puder-Erythrit zum Bestäuben'], exnut=[],
  intro='Kokos, Zimt, Eierlikör: Eure Wölkchen gehören zu den Plätzchen, die ihr am häufigsten speichert. Jetzt kommt die Wintersorte mit Orange: Quark, gemahlene Mandeln und der Abrieb einer ganzen Bio-Orange, ganz ohne Butter und Mehl. In 10 Minuten gerührt, 15 Minuten im Ofen: {k} kcal pro Wölkchen statt 80 für ein Butterplätzchen!',
  schritte=['Die Orangenschale fein abreiben. Quark, Ei, Erythrit, Vanille, Orangenabrieb und eine Prise Salz glatt rühren. Mandeln, Speisestärke und Backpulver mischen und unterrühren. Den Teig 10 Minuten quellen lassen.',
            'Mit zwei Teelöffeln 30 kleine Häufchen auf ein Backblech mit Backpapier setzen und mit feuchten Fingern rund formen.',
            'Bei 170 °C Ober-/Unterhitze 15–18 Minuten backen, bis die Unterseite leicht goldgelb ist. Abkühlen lassen und dick mit Puder-Erythrit bestäuben.'],
  frage='Wölkchen: Kokos, Zimt oder Orange, welche Sorte ist deine?', tags='#wölkchen #plätzchen #orange #weihnachtsbäckerei #fitmitkev',
  prompt="Many small round soft white quark cookies (German Wölkchen, small domed cookies) thickly dusted with powdered sugar, piled on a round white plate"+PLATTE+"a few fine strands of orange zest on top, one cookie broken in half in front showing the soft tender pale crumb, half an orange with the cut side up and a few cookies lying on the table beside the plate."),
 KalterHundNougat=dict(key='KalterHundNougat', suess=True, hook='Ohne Backen:', titel=['KALTER HUND','MIT NOUGAT'], portion='pro Scheibe', anzahl=14, vs=330,
  zutaten=[Z('40 Stück','Butterkekse (ca. 220 g)','butterkekse','butterkeks',st=40), Z('250 g','Skyr','skyr','skyr',250), Z('30 g','Backkakao','backkakao','kakao',30),
           Z('50 g','Erythrit','erythrit','erythrit',50), Z('60 g','Nuss-Nougat-Creme','nuss_nougat_creme','nougatcreme',60),
           Z('60 g','Zartbitterschokolade','zartbitterschokolade','schokolade',60), Z('50 ml','Milch (1,5 %)','milch','milch',50)],
  ex=['ein paar Haselnüsse zum Garnieren'], exnut=[],
  intro='Kalter Hund ist euer absoluter Liebling, und Nougat geht im Advent immer. Also beides zusammen: Butterkekse und eine Nougat-Schokocreme aus Skyr, Kakao und Zartbitterschokolade, Schicht für Schicht in der Kastenform. Ohne Backen und ohne Kokosfett: {k} kcal und {p} g Eiweiß pro Scheibe statt 330 für eine Scheibe vom Original!',
  schritte=['Die Schokolade mit der Milch über dem Wasserbad schmelzen und die Nuss-Nougat-Creme darin glatt rühren. Skyr, Kakao und Erythrit glatt rühren und die Schokomasse zügig unterrühren.',
            'Eine Kastenform (25 cm) mit Frischhaltefolie auslegen. Abwechselnd eine dünne Schicht Creme und eine Lage Butterkekse einfüllen, mit Creme beginnen und mit Creme abschließen.',
            'Mindestens 4 Stunden, am besten über Nacht, kalt stellen, stürzen und in 14 Scheiben schneiden.'],
  frage='Kalter Hund: klassisch, mit Spekulatius oder mit Nougat?', tags='#kalterhund #nougat #ohnebacken #advent #fitmitkev',
  prompt="A loaf-shaped no-bake chocolate biscuit cake (German Kalter Hund) with a smooth glossy dark chocolate nougat coating on a light wooden board"+HOLZ+"several slices cut in front clearly showing many thin horizontal layers alternating thin pale rectangular butter biscuits and dark chocolate nougat cream from the side, one slice lying flat on a small white plate, three rectangular pale butter biscuits and a few whole hazelnuts lying beside the board."),
 # ---------------- NEU ----------------
 Berliner=dict(key='Berliner', suess=True, hook='Ganz ohne Fett-Topf:', titel=['BERLINER','AUS DEM OFEN'], portion='pro Stück', anzahl=12, vs=300,
  zutaten=[Z('350 g','Dinkelmehl','dinkelmehl','dinkelmehl',350), Z('½ Würfel','Frische Hefe (21 g)','frische_hefe','hefe',21), Z('120 ml','Milch (1,5 %)','milch','milch',120),
           Z('150 g','Skyr','skyr','skyr',150), Z('30 g','Butter (weich)','butter','butter',30), Z('40 g','Erythrit','erythrit','erythrit',40),
           Z('1 Stück','Ei','ei','ei',st=1), Z('150 g','Erdbeer-Fruchtaufstrich','erdbeer_fruchtaufstrich','fruchtaufstrich',150)],
  ex=['Prise Salz','20 g Puder-Erythrit zum Bestäuben'], exnut=[],
  intro='Berliner, Krapfen, Kreppel, Pfannkuchen: Jeder nennt sie anders, aber alle lieben sie. Bei mir kommen sie aus dem Ofen statt aus dem heißen Fett: fluffiger Hefeteig mit Skyr, gefüllt mit Erdbeer-Fruchtaufstrich und dick mit Puder bestäubt. {k} kcal und {p} g Eiweiß pro Stück statt 300 für einen frittierten Berliner vom Bäcker!',
  schritte=['Die Hefe in der lauwarmen Milch auflösen. Mit Mehl, Skyr, weicher Butter, Erythrit, Ei und einer Prise Salz 8 Minuten zu einem glatten Teig kneten und abgedeckt 1 Stunde gehen lassen.',
            'Den Teig in 12 Stücke teilen, zu Kugeln formen, auf ein Backblech mit Backpapier setzen, leicht flach drücken und weitere 30 Minuten gehen lassen.',
            'Bei 180 °C Ober-/Unterhitze 12–15 Minuten goldbraun backen und abkühlen lassen.',
            'Den Fruchtaufstrich in einen Spritzbeutel mit langer Tülle füllen, seitlich in jeden Berliner stechen und füllen. Dick mit Puder-Erythrit bestäuben.'],
  frage='Berliner, Krapfen oder Pfannkuchen: Wie heißen sie bei dir?', tags='#berliner #krapfen #wievombäcker #backen #fitmitkev',
  prompt="Several round fluffy golden brown German doughnuts (Berliner, filled yeast buns without a hole) thickly dusted with powdered sugar on a round white plate"+PLATTE+"one doughnut cut in half in front showing the fluffy white crumb and the bright red strawberry jam filling in the middle, a little jam running out, a small bowl of strawberry jam beside the plate, no hole in the doughnuts, no glaze, no sprinkles."),
 Zuckerkuchen=dict(key='Zuckerkuchen', suess=True, hook='Wie früher beim Bäcker:', titel=['ZUCKERKUCHEN','VOM BLECH'], portion='pro Stück', anzahl=20, vs=290,
  zutaten=[Z('400 g','Dinkelmehl','dinkelmehl','dinkelmehl',400), Z('½ Würfel','Frische Hefe (21 g)','frische_hefe','hefe',21), Z('200 ml','Milch (1,5 %)','milch','milch',200),
           Z('150 g','Skyr','skyr','skyr',150), Z('1 Stück','Ei','ei','ei',st=1), Z('70 g','Butter (kalt)','butter','butter',70),
           Z('120 g','Erythrit','erythrit','erythrit',120), Z('100 g','Schmand light','schmand_light','schmand_light',100)],
  ex=['Prise Salz'], exnut=[],
  intro='Zuckerkuchen vom Blech kennt jeder noch vom Bäcker oder von Omas Kaffeetafel: ein fluffiger Hefeteig mit vielen kleinen Mulden, darin Butterflöckchen und eine süße Kruste. Bei mir mit Skyr im Teig, Schmand statt Sahne und viel weniger Butter: {k} kcal und {p} g Eiweiß pro Stück statt 290 für ein Stück vom Bäcker!',
  schritte=['Die Hefe in der lauwarmen Milch auflösen. Mit Mehl, Skyr, Ei, 40 g Erythrit und einer Prise Salz 8 Minuten zu einem glatten Teig kneten und abgedeckt 1 Stunde gehen lassen.',
            'Den Teig auf einem Backblech (30 × 40 cm) mit Backpapier ausrollen und 20 Minuten gehen lassen. Mit dem Finger viele tiefe Mulden in den Teig drücken.',
            'Den Schmand dünn auf dem Teig verstreichen. Die kalte Butter in kleinen Flöckchen in die Mulden setzen und das restliche Erythrit gleichmäßig darüber streuen.',
            'Bei 200 °C Ober-/Unterhitze 15–18 Minuten goldbraun backen, abkühlen lassen und in 20 Stücke schneiden.'],
  frage='Zuckerkuchen: Kennst du ihn noch vom Bäcker?', tags='#zuckerkuchen #blechkuchen #wievombäcker #wiebeioma #fitmitkev',
  prompt=BLECH+"a German sugar sheet cake (Zuckerkuchen) seen from above at a 45 degree angle, the whole tray fully visible with empty table space left and right of it, a fluffy golden yeast dough with many small round dimples filled with shiny melted butter and a crunchy golden caramelised sugar crust, cut into rectangles, two pieces on a small white plate in front clearly showing the fluffy pale yellow crumb and the thin sugary top from the side, no fruit, no almonds, no icing."),
 GewuerzKaesekuchen=dict(key='GewuerzKaesekuchen', suess=True, hook='Zwei Lieblinge in einem:', titel=['GEWÜRZKUCHEN','MIT KÄSEKUCHEN-SCHICHT'], portion='pro Stück', anzahl=16, vs=340,
  zutaten=[Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200), Z('4 Stück','Eier','eier','ei',st=4), Z('150 g','Skyr','skyr','skyr',150),
           Z('400 g','Magerquark','magerquark','quark',400), Z('140 g','Erythrit','erythrit','erythrit',140), Z('2 TL','Lebkuchengewürz','lebkuchengewuerz','lebkuchengewuerz',0),
           Z('20 g','Backkakao','backkakao','kakao',20), Z('1 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',37)],
  ex=['100 ml Milch (1,5 %)','1 Päckchen Backpulver, Prise Salz'], exnut=[(48,3.4,4.9,1.5)],
  intro='Omas Gewürzkuchen vom Blech gehört zu euren absoluten Lieblingen, Käsekuchen sowieso. Hier kommt beides zusammen: unten ein saftiger Gewürzkuchen mit Lebkuchengewürz und Kakao, obendrauf eine cremige Käsekuchen-Schicht aus Quark. Mit Skyr statt Butter: {k} kcal und {p} g Eiweiß pro Stück statt 340 für ein Stück vom Bäcker!',
  schritte=['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und eine Form (20 × 30 cm) mit Backpapier auslegen.',
            '3 Eier mit 80 g Erythrit 3 Minuten schaumig schlagen, Skyr und Milch unterrühren. Mehl, Kakao, Lebkuchengewürz, Backpulver und eine Prise Salz mischen, unterheben und den Teig in die Form streichen.',
            'Quark, 1 Ei, Puddingpulver und 60 g Erythrit glatt rühren und vorsichtig auf dem Teig verstreichen.',
            '35–40 Minuten backen, bis die Quarkschicht fest ist. Auskühlen lassen, mindestens 2 Stunden kalt stellen und in 16 Stücke schneiden.'],
  frage='Gewürzkuchen: pur mit Guss oder mit Käsekuchen-Schicht?', tags='#gewürzkuchen #käsekuchen #blechkuchen #advent #fitmitkev',
  prompt="A rectangular baking dish lined with baking paper with a two-layer cake seen from above at a 45 degree angle, the whole dish fully visible with empty table space left and right of it, a dark brown spiced gingerbread cake layer at the bottom and a thick smooth pale creamy cheesecake layer on top lightly dusted with cinnamon, cut into neat squares, two squares on a small white plate in front clearly showing the two distinct layers from the side: dark brown spice cake below and pale yellow-white cheesecake above, a cinnamon stick and one star anise beside the plate."),
 PinguiBowl=dict(key='PinguiBowl', suess=True, hook='Nur für dich:', titel=['PINGUI-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=560,
  zutaten=[Z('1 Stück','Ei','ei','ei',st=1), Z('20 g','Dinkelmehl','dinkelmehl','dinkelmehl',20), Z('10 g','Backkakao','backkakao','kakao',10),
           Z('25 g','Erythrit','erythrit','erythrit',25), Z('200 g','Skyr','skyr','skyr',200), Z('15 g','Zartbitterschokolade','zartbitterschokolade','schokolade',15),
           Z('½ TL','Backpulver','backpulver','backpulver',0), Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',0)],
  ex=[], exnut=[],
  intro='Pingui aus dem Kühlregal als Bowl nur für dich: unten ein saftiger Schoko-Biskuit, darauf eine dicke weiße Milchcreme aus Skyr und Vanille, obendrauf eine knackige Schokoschicht. Kalt am besten: {k} kcal und {p} g Eiweiß die ganze Bowl statt 560 für 4 Pingui!',
  schritte=['Ei, Mehl, Kakao, 15 g Erythrit, 50 g Skyr und Backpulver glatt rühren, in eine gefettete Glasform (15 × 10 cm) geben und bei 180 °C Ober-/Unterhitze 12 Minuten backen. Abkühlen lassen.',
            '150 g Skyr mit Vanille und 10 g Erythrit glatt rühren und dick auf den Biskuit streichen.',
            'Die Schokolade schmelzen, dünn über die Creme streichen und 30 Minuten kalt stellen, bis sie fest ist.'],
  frage='Pingui: Wer hat sie früher auch direkt aus dem Kühlschrank gegessen?', tags='#pingui #bowl #schokolade #nurfürdich #fitmitkev',
  prompt="A small rectangular white ceramic baking dish"+SCHALE.replace('bowl','dish')+"filled with a dark chocolate sponge layer at the bottom, a thick smooth snow-white milk cream layer in the middle and a thin glossy dark chocolate layer on top, a spoon has taken one scoop out of the front corner showing the three layers from the side: dark sponge, thick white cream and the thin dark chocolate top, a few squares of dark chocolate beside the dish, no glasses, no jars, no packaging."),
 Bethmaennchen=dict(key='Bethmaennchen', suess=True, hook='Klein, aber oho:', titel=['BETHMÄNNCHEN','IN LEICHT'], portion='pro Stück', anzahl=36, vs=80,
  zutaten=[Z('150 g','Marzipan-Rohmasse','marzipanrohmasse','marzipan',150), Z('100 g','Gemahlene Mandeln','gemahlene_mandeln','mandeln',100),
           Z('40 g','Puder-Erythrit','puderzucker','puderery',40), Z('1 Stück','Ei','ei','ei',st=1), Z('54 Stück','Mandelhälften (ca. 25 g)','mandeln','mandeln',25)],
  ex=['1 TL Rosenwasser (wer mag)'], exnut=[],
  intro='Bethmännchen sind die kleinen Frankfurter Marzipan-Klassiker mit drei Mandelhälften: außen goldbraun, innen weich. Bei mir mit weniger Marzipan, dafür mehr gemahlenen Mandeln und Puder-Erythrit statt Puderzucker. Fünf Zutaten, 15 Minuten im Ofen: {k} kcal pro Stück statt 80 für ein Bethmännchen vom Bäcker!',
  schritte=['Das Ei trennen. Marzipan grob würfeln und mit Mandeln, Puder-Erythrit, Eiweiß und Rosenwasser zu einem glatten Teig verkneten.',
            'Aus dem Teig 36 kleine Kugeln formen und auf ein Backblech mit Backpapier setzen. An jede Kugel 3 Mandelhälften von unten nach oben andrücken.',
            'Das Eigelb mit 1 TL Wasser verquirlen, die Kugeln damit bestreichen und bei 160 °C Ober-/Unterhitze 12–15 Minuten goldgelb backen.'],
  frage='Bethmännchen: Kennst du sie, oder sind sie bei euch unbekannt?', tags='#bethmännchen #marzipan #plätzchen #weihnachtsbäckerei #fitmitkev',
  prompt="Many small round golden marzipan cookies (German Bethmännchen), each with three blanched almond halves pressed upright against the sides, the shiny golden tops brushed with egg yolk, piled on a round white plate"+PLATTE+"one cookie cut in half in front showing the soft pale marzipan inside, a few blanched almond halves lying on the table beside the plate, no chocolate, no powdered sugar."),
 # ---------------- 20:15 BUCH-REZEPT (wortgleich aus „Festtagsküche in leicht“, Festtags-Desserts · 52; Werte fest wie gedruckt) ----------------
 GermknoedelBuch=dict(key='GermknoedelBuch', suess=True, hook='Wie auf der Skihütte:', titel=['GERMKNÖDEL','OHNE HEFE'], portion='pro Knödel', anzahl=4, vs=650, fix=(395,21,None,None),
  zutaten=[Z('250 g','Magerquark','magerquark','quark',250), Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('1 Stück','Ei','ei','ei',st=1),
           Z('50 g','Erythrit','erythrit','erythrit',50), Z('80 g','Pflaumenmus','pflaumenmus','pflaumenmus',80), Z('20 g','Gemahlener Mohn','mohn','mohn',20),
           Z('400 ml','Milch (1,5 %)','milch','milch',400), Z('15 g','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',15)],
  ex=[], exnut=[],
  intro='', schritte=[], frage='Germknödel: Mohn obendrauf oder lieber ohne?', tags='#germknödel #weihnachtsmarkt #dessert #rezeptbuch #fitmitkev',
  prompt="A wide shallow white bowl"+SCHALE+"with one big round fluffy white steamed dumpling (German Germknödel) sitting in a pool of creamy pale yellow vanilla sauce, the top sprinkled with dark grey ground poppy seeds and a dusting of powdered sugar, the dumpling cut open at the front showing the dark purple plum jam filling inside, a spoon beside the bowl, a small bowl of poppy seeds beside it, no glasses."),
)
for _k,_r in NEU.items():
    _r.setdefault('kurz',['–','–','–'])
    if not _r['prompt'].endswith(P_END): _r['prompt']+=P_END
ALLE=dict(NEU)
import suesse; suesse.wahl(ALLE)   # „Erythrit oder … g Zucker“ auf Kachel und im Kommentar; das Buch-Rezept (fix) bleibt wortgleich wie im Buch
R=list(ALLE.values())
PLURAL={'Berliner','OrangenWoelkchen','Bethmaennchen'}
NAME={'Hefezopf':'Hefezopf wie vom Bäcker','BenjaminBowl':'Benjamin-Blümchen-Bowl nur für dich','Reibekuchen':'Reibekuchen wie vom Weihnachtsmarkt',
      'OrangenWoelkchen':'Orangen-Wölkchen','KalterHundNougat':'Kalter Hund mit Nougat','Berliner':'Berliner aus dem Ofen','Zuckerkuchen':'Zuckerkuchen vom Blech',
      'GewuerzKaesekuchen':'Gewürzkuchen mit Käsekuchen-Schicht','PinguiBowl':'Pingui-Bowl nur für dich','Bethmaennchen':'Bethmännchen in leicht',
      'GermknoedelBuch':'Germknödel ohne Hefe'}
MENGE={'Hefezopf':'16 Scheiben','BenjaminBowl':'1 Bowl, Glasform 15 × 10 cm','Reibekuchen':'4 Portionen, 12 Reibekuchen','OrangenWoelkchen':'30 Stück',
       'KalterHundNougat':'14 Scheiben, Kastenform 25 cm','Berliner':'12 Stück','Zuckerkuchen':'20 Stücke, Blech 30 × 40 cm','GewuerzKaesekuchen':'16 Stücke, Form 20 × 30 cm',
       'PinguiBowl':'1 Bowl, Glasform 15 × 10 cm','Bethmaennchen':'36 Stück','GermknoedelBuch':'4 Knödel'}
EMO={'Hefezopf':'🥰','BenjaminBowl':'🐘','Reibekuchen':'😋','OrangenWoelkchen':'🍊','KalterHundNougat':'😍','Berliner':'🤤','Zuckerkuchen':'🥰',
     'GewuerzKaesekuchen':'😍','PinguiBowl':'🐧','Bethmaennchen':'🎄','GermknoedelBuch':'⛷️'}
ORDER={'OrangenWoelkchen':[0,1,2,3,5,4,6],'KalterHundNougat':[0,1,2,3,4,6,5],'Zuckerkuchen':[0,1,2,3,6,5,4,7],'Bethmaennchen':[0,1,2,4,3]}
TILES='/home/claude/fitmitkev-bilder/tools/tiles_orig'

if __name__=='__main__':
    import re
    for r in R:
        k,p,c,f=macros4(r); assert r['vs']>k and len(r['zutaten'])<=8 and k<=500, (r['key'],k,r['vs'])
        txt=r['intro']+' '.join(r['schritte'])+r['frage']+r['tags']
        for w in ('abnehm','esn ','melly','gta','miracel','ohne zucker','zugesetzter zucker','zuckerfrei','#gesundbacken','höflich','xylit'): assert w not in txt.lower(), (r['key'],w)
        assert not re.search(r'\bUSA\b|[Aa]merika', txt), (r['key'],'USA im Text')
        for z in r['zutaten']:
            if not os.path.exists(f"{TILES}/{z['tile']}.png"): print('   KACHEL FEHLT:',r['key'],z['tile'])
            assert len(z['name'])<=32, z['name']
        assert r['key'] in NAME and r['key'] in MENGE and r['key'] in EMO, r['key']
        print(f"{r['key']:20s} {k:4d} kcal {p:3d}P {str(c):>4}K {str(f):>4}F {r['portion']} × {r['anzahl']} vs {r['vs']} | {r['hook']} {' '.join(r['titel'])}")
        if '-v' in sys.argv:
            for z in r['zutaten']: print('    ',z['menge'],z['name'])
    assert len({r['hook'] for r in R})==len(R), 'Schriftzug doppelt'
    print('ok', len(R))
