# -*- coding: utf-8 -*-
# G110 – Do 3.12.2026: 16 süß (Kuchen 6 · Bowls 5 · Plätzchen 5, Weihnachten, kein Dessert im Glas) + 4 herzhafte.
# Kev 1.12. (Dialog): Königsberger Klopse in leicht (neues Foto) + Apfel-Pudding-Streuselkuchen (Mitbewerber-Hits).
# Archiv-Rezepte (archiv/rezepte.json, > 14 Tage nicht gelaufen) neu als Z-Daten; Wiederholer über _rep mit neuem Foto.
# Buch-Rezept 20:15: Crème brûlée ohne Sahne (1 von 37 aus „Festtagsküche in leicht“, Buchfoto festtag-creme-brulee.jpg).
import sys, os
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g106_data import NUT, PIECE, nut, Z, macros4, P_END, KL, OEL
NUT.setdefault('marzipan',(450,8,50,25)); NUT.setdefault('gewuerz_',(0,0,0,0))
NUT.setdefault('rotwein',(85,0.1,2.6,0)); NUT.setdefault('erdnussmus',(610,26,12,50)); NUT.setdefault('zucker',(400,0,100,0))
NUT.setdefault('kochcreme7',(84,3,4.5,7)); NUT.setdefault('orange',(47,1,12,0.1))
TAB='A rectangular baking tray'
BOWL=("A single portion in a small rectangular clear glass baking dish with handles and intact transparent glass walls, seen from the front at a 30 degree angle, "
      "the whole dish with both handles fully visible with empty table space left and right of it, ")
PLATE="A round white plate "
BOARD="on a light wooden board seen from above at a 45 degree angle, the whole cake fully visible with empty table space left and right of it, "
NEU=dict(
 # ---------------- KUCHEN ----------------
 ApfelPuddingStreusel=dict(key='ApfelPuddingStreusel', suess=True, hook='Vom Blech:', titel=['APFEL-PUDDING-','STREUSELKUCHEN'], portion='pro Stück', anzahl=12, vs=400,
  zutaten=[Z('250 g','Dinkelmehl (150 g Teig, 100 g Streusel)','dinkelmehl','dinkelmehl',250), Z('550 g','Skyr (150 g Teig, 400 g Pudding)','skyr','skyr',550),
           Z('1 Stück','Ei','ei','ei',st=1), Z('90 g','Erythrit','erythrit','erythrit',90), Z('3 Stück','Äpfel (ca. 450 g)','aepfel','apfel',st=3),
           Z('2 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',74), Z('400 ml','Milch (1,5 %)','milch','milch',400), Z('1 TL','Zimt','zimt','zimt_',0)],
  ex=['40 g Butter (kalt, für die Streusel)','1 TL Backpulver'], exnut=[(296,0.3,0.2,33)],
  intro='Apfel-Pudding-Streuselkuchen vom Blech: ein Skyr-Boden, darauf Apfelspalten mit Zimt, eine dicke Schicht Vanillepudding und obendrauf knusprige Butterstreusel. Skyr im Teig und im Pudding: {k} kcal und {p} g Eiweiß pro Stück statt 400 für ein Stück vom Bäcker!',
  schritte=['Den Pudding aus Puddingpulver, Milch und 30 g Erythrit kochen, etwas abkühlen lassen und 400 g Skyr unterrühren.',
            '150 g Mehl, 150 g Skyr, Ei, 30 g Erythrit und Backpulver verkneten und auf einem kleinen Blech (ca. 25 × 35 cm) mit Backpapier ausrollen. Die Äpfel in Spalten schneiden, mit Zimt mischen und darauf verteilen, den Pudding darüberstreichen.',
            '100 g Mehl, 30 g Erythrit und die kalte Butter zu Streuseln verreiben und darüberstreuen.',
            'Bei 180 °C Ober-/Unterhitze 40 Minuten backen, auskühlen lassen, kalt stellen und in 12 Stücke schneiden.'],
  frage='Streusel: mit Zimt oder ohne?', tags='#apfelkuchen #streuselkuchen #puddingkuchen #blechkuchen #fitmitkev',
  prompt=TAB+" with German apple pudding crumble sheet cake seen from above at a 45 degree angle, the whole tray fully visible with empty table space left and right of it, a thick layer of coarse golden brown butter crumble streusel on top, cut into square pieces, two pieces on a small white plate in front clearly showing from the side a thin pale cake base, a layer of soft cinnamon apple slices, a thick creamy pale yellow vanilla pudding layer and the golden crumble on top."+P_END),
 # ---------------- BOWLS ----------------
 StollenBowl=dict(key='StollenBowl', suess=True, hook='Nur für dich:', titel=['STOLLEN-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=650,
  zutaten=[Z('80 g','Skyr','skyr','skyr',80), Z('1 Stück','Ei','ei','ei',st=1), Z('30 g','Dinkelmehl','dinkelmehl','dinkelmehl',30),
           Z('20 g','Erythrit (15 g Teig, 5 g zum Bestäuben)','erythrit','erythrit',20), Z('10 g','Rosinen','rosinen','rosinen',10),
           Z('10 g','Mandeln (gehackt)','mandeln','mandeln',10), Z('15 g','Marzipanrohmasse','marzipanrohmasse','marzipan',15), Z('5 g','Butter (geschmolzen)','butter','butter',5)],
  ex=['½ TL Backpulver','½ TL Stollengewürz (oder Zimt)','etwas Zitronenabrieb'], exnut=[],
  intro='Stollen nur für dich: saftig, mit Rosinen, Mandeln und einem Marzipan-Kern, ohne Hefe und ohne tagelanges Durchziehen. Noch warm mit Butter bestrichen und weiß bestäubt: {k} kcal und {p} g Eiweiß die ganze Bowl statt 650 für zwei dicke Scheiben Butterstollen!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Skyr, Ei, 15 g Erythrit, Stollengewürz und Zitronenabrieb verrühren, Mehl und Backpulver unterrühren, Rosinen und Mandeln unterheben.',
            'Die Hälfte des Teigs in eine kleine Glasform (15 × 10 cm) geben, das Marzipan zu einer flachen Rolle formen, in die Mitte legen und mit dem restlichen Teig bedecken.',
            '20–22 Minuten backen, noch warm mit der geschmolzenen Butter bestreichen und mit 5 g fein gemahlenem Erythrit bestäuben. Lauwarm löffeln.'],
  frage='Stollen: mit oder ohne Marzipan?', tags='#stollen #christstollen #bowl #weihnachtsbäckerei #fitmitkev',
  prompt=BOWL+"a golden baked Christmas stollen cake inside with raisins and chopped almonds, the top thickly dusted with fine white powdered sweetener, one front corner spooned out showing a soft yellow crumb with raisins and a pale yellow marzipan core in the middle, exactly one plain teaspoon in the dish, nothing else beside the dish."+P_END),
 BaumkuchenBowl=dict(key='BaumkuchenBowl', suess=True, hook='Nur für dich:', titel=['BAUMKUCHEN-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=520,
  zutaten=[Z('1 Stück','Ei','ei','ei',st=1), Z('60 g','Skyr','skyr','skyr',60), Z('15 g','Dinkelmehl','dinkelmehl','dinkelmehl',15),
           Z('10 g','Speisestärke','speisestaerke','speisestaerke',10), Z('15 g','Erythrit','erythrit','erythrit',15), Z('15 g','Marzipanrohmasse','marzipanrohmasse','marzipan',15),
           Z('5 g','Butter (geschmolzen)','butter','butter',5), Z('10 g','Zartbitterschokolade','zartbitterschokolade','schokolade',10)],
  ex=['¼ TL Backpulver','etwas Vanille'], exnut=[],
  intro='Baumkuchen nur für dich: Schicht für Schicht unter dem Grill gebacken, mit Marzipan im Teig und einer Haube aus Zartbitter. Mit Skyr statt viel Butter: {k} kcal und {p} g Eiweiß die ganze Bowl statt 520 für ein Stück Baumkuchen aus der Konditorei!',
  schritte=['Das Marzipan fein reiben. Ei, Skyr, Erythrit, Marzipan und geschmolzene Butter glatt rühren, Mehl, Stärke, Backpulver und Vanille unterrühren.',
            'Den Backofengrill auf höchster Stufe vorheizen und eine kleine Glasform (15 × 10 cm) mit Backpapier auslegen. 2 EL Teig dünn verstreichen und auf der mittleren Schiene 2–3 Minuten grillen, bis die Schicht goldbraun ist.',
            'So weitermachen, bis der Teig aufgebraucht ist (ca. 6 Schichten). Abkühlen lassen, die Schokolade schmelzen, darüberstreichen und fest werden lassen.'],
  frage='Baumkuchen: mit Zartbitter oder mit Vollmilch?', tags='#baumkuchen #bowl #weihnachtsbäckerei #fitmitkev',
  prompt=BOWL+"a German Baumkuchen layer cake inside covered with a smooth glossy dark chocolate glaze, one front corner spooned out clearly showing many thin alternating pale yellow and golden brown layers like tree rings, exactly one plain teaspoon in the dish, nothing else beside the dish."+P_END),
 RotweinBowl=dict(key='RotweinBowl', suess=True, hook='Nur für dich:', titel=['ROTWEINKUCHEN-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=600,
  zutaten=[Z('1 Stück','Ei','ei','ei',st=1), Z('50 g','Skyr','skyr','skyr',50), Z('30 g','Dinkelmehl','dinkelmehl','dinkelmehl',30),
           Z('20 g','Erythrit','erythrit','erythrit',20), Z('5 g','Backkakao','backkakao','kakao',5), Z('30 ml','Trockener Rotwein','rotwein','rotwein',30),
           Z('15 g','Zartbitterschokolade (10 g gehackt, 5 g Glasur)','zartbitterschokolade','schokolade',15), Z('½ TL','Zimt','zimt','zimt_',0)],
  ex=['½ TL Backpulver'], exnut=[],
  intro='Rotweinkuchen nur für dich: saftig, mit Schokostückchen und Zimt, obendrauf ein Schoko-Guss. Der Winterklassiker ohne Butter und mit Erythrit statt Zucker: {k} kcal und {p} g Eiweiß die ganze Bowl statt 600 für ein Stück Rotweinkuchen!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Das Ei mit dem Erythrit schaumig schlagen, Skyr und Rotwein unterrühren.',
            'Mehl, Kakao, Zimt und Backpulver mischen, unterheben und 10 g gehackte Schokolade unterrühren. In eine kleine Glasform (15 × 10 cm) mit Backpapier füllen und 20 Minuten backen.',
            'Abkühlen lassen, die restliche Schokolade schmelzen und darüberziehen. Der Alkohol verfliegt beim Backen größtenteils.'],
  frage='Rotweinkuchen: gehört der für dich zum Winter dazu?', tags='#rotweinkuchen #winterkuchen #bowl #fitmitkev',
  prompt=BOWL+"a dark moist chocolate red wine cake inside with a thin glossy dark chocolate glaze drizzled on top, one front corner spooned out showing a dark brown moist crumb with small melted chocolate pieces, exactly one plain teaspoon in the dish, one cinnamon stick beside the dish."+P_END),
 # ---------------- PLÄTZCHEN ----------------
 Crinkles=dict(key='Crinkles', suess=True, hook='Innen wie Brownie:', titel=['SCHOKO-','CRINKLES'], portion='pro Stück', anzahl=24, vs=90,
  zutaten=[Z('150 g','Dinkelmehl','dinkelmehl','dinkelmehl',150), Z('40 g','Backkakao','backkakao','kakao',40), Z('100 g','Skyr','skyr','skyr',100),
           Z('2 Stück','Eier','eier','ei',st=2), Z('120 g','Erythrit (90 g Teig, 30 g zum Wälzen)','erythrit','erythrit',120),
           Z('50 g','Zartbitterschokolade','zartbitterschokolade','schokolade',50), Z('1 TL','Backpulver','backpulver','backpulver',0)],
  ex=['Prise Salz'], exnut=[],
  intro='Schoko-Crinkles: außen die weiße, aufgerissene Kruste, innen weich wie ein Brownie. Ohne Butter, mit Skyr im Teig: {k} kcal pro Stück statt 90 für einen Crinkle-Keks vom Bäcker!',
  schritte=['Die Schokolade schmelzen. Eier mit 90 g Erythrit schaumig schlagen, Skyr und Schokolade unterrühren.',
            'Mehl, Kakao, Backpulver und eine Prise Salz unterheben und den Teig 1 Stunde kalt stellen. 30 g Erythrit fein zu Puder mahlen.',
            '24 Kugeln formen, dick im Puder wälzen und mit Abstand auf ein Blech mit Backpapier setzen. Bei 180 °C Ober-/Unterhitze 10–12 Minuten backen, sie sollen innen weich bleiben.'],
  frage='Crinkles: kanntest du die schon?', tags='#crinkles #schokoplätzchen #plätzchen #weihnachtsbäckerei #fitmitkev',
  prompt=PLATE+"with round dark chocolate crinkle cookies, each about 5 cm, with a thick white powdered coating cracked open showing glossy dark brown chocolate in the cracks, piled up, seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, one cookie in front broken in half showing a soft fudgy brownie-like inside."+P_END),
 Orangentaler=dict(key='Orangentaler', suess=True, hook='Duften nach Weihnachten:', titel=['ORANGEN-SCHOKO-','TALER'], portion='pro Taler', anzahl=35, vs=95,
  zutaten=[Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200), Z('50 g','Gemahlene Mandeln','gemahlene_mandeln','mandeln',50), Z('70 g','Erythrit','erythrit','erythrit',70),
           Z('80 g','Butter (weich)','butter','butter',80), Z('80 g','Skyr','skyr','skyr',80), Z('1 Stück','Ei','ei','ei',st=1),
           Z('1 Stück','Bio-Orange (Abrieb + 2 EL Saft)','orange','orange',30), Z('80 g','Zartbitterschokolade','zartbitterschokolade','schokolade',80)],
  ex=[], exnut=[],
  intro='Orangen-Schoko-Taler: mürbe, nach frischer Orange duftend und zur Hälfte in Zartbitter getaucht. Mit Skyr statt der halben Butter: {k} kcal pro Taler statt 95 für einen Orangentaler vom Bäcker!',
  schritte=['Weiche Butter mit Erythrit cremig rühren, Ei, Skyr, Orangenabrieb und 2 EL Orangensaft unterrühren. Mehl und Mandeln dazugeben und glatt kneten.',
            'Zu einer Rolle (ca. 4 cm Durchmesser) formen, in Folie wickeln und 1 Stunde kalt stellen. In 5 mm dicke Scheiben schneiden und bei 180 °C Ober-/Unterhitze 10–12 Minuten hellgolden backen.',
            'Die Schokolade schmelzen, die abgekühlten Taler zur Hälfte eintauchen und auf Backpapier fest werden lassen.'],
  frage='Orange und Schokolade: Traumpaar oder nicht so deins?', tags='#orangentaler #plätzchen #weihnachtsplätzchen #weihnachtsbäckerei #fitmitkev',
  prompt=PLATE+"with round golden shortbread cookies, each about 5 cm, every cookie half dipped in glossy dark chocolate, a little fine orange zest on the chocolate, arranged in overlapping rows, seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, half a fresh orange beside the plate."+P_END),
 Tannenbaum=dict(key='Tannenbaum', suess=True, hook='Omas Klassiker:', titel=['TANNENBAUM-','PLÄTZCHEN'], portion='pro Plätzchen', anzahl=40, vs=70,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('90 g','Butter (weich)','butter','butter',90), Z('80 g','Skyr','skyr','skyr',80),
           Z('90 g','Erythrit (80 g Teig, 10 g zum Bestäuben)','erythrit','erythrit',90), Z('1 Stück','Ei','ei','ei',st=1), Z('½ TL','Backpulver','backpulver','backpulver',0),
           Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',0), Z('1 Stück','Bio-Zitrone (Abrieb)','zitrone','zitrone',0)],
  ex=['Prise Salz'], exnut=[],
  intro='Omas zarte Tannenbaum-Plätzchen: mürbe, buttrig und mit einem Hauch Zitrone, zum Schluss weiß bestäubt wie frischer Schnee. Mit Skyr statt der Hälfte der Butter: {k} kcal pro Plätzchen statt 70 für ein Butterplätzchen!',
  schritte=['Weiche Butter, Skyr und 80 g Erythrit cremig rühren, Ei, Vanille und Zitronenabrieb unterrühren. Mehl, Backpulver und Salz unterkneten und den Teig 30 Minuten kalt stellen.',
            'Den Teig auf etwas Mehl 4 mm dick ausrollen, Tannenbäume ausstechen und auf ein Blech mit Backpapier legen.',
            'Bei 180 °C Ober-/Unterhitze 8–10 Minuten hellgolden backen, abkühlen lassen und mit 10 g fein gemahlenem Erythrit bestäuben.'],
  frage='Welche Plätzchen backst du als Erstes?', tags='#plätzchen #weihnachtsplätzchen #ausstechplätzchen #wiebeioma #fitmitkev',
  prompt=PLATE+"with many pale golden buttery Christmas tree shaped shortbread cookies, each about 6 cm, lightly dusted with fine white powdered sugar like snow, piled up, seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, a few cookies lying flat in front showing the tree shape."+P_END),
 KokosKugeln=dict(key='KokosKugeln', suess=True, hook='Ohne Backen:', titel=['KOKOS-MANDEL-','KUGELN'], portion='pro Kugel', anzahl=20, vs=62,
  zutaten=[Z('150 g','Skyr','skyr','skyr',150), Z('80 g','Kokosraspeln (60 g Masse, 20 g zum Wälzen)','kokosraspel','kokosraspel',80),
           Z('30 g','Gemahlene Mandeln','gemahlene_mandeln','mandeln',30), Z('20 g','Puder-Erythrit','puderzucker','puderery',20), Z('20 Stück','Ganze Mandeln (blanchiert)','mandeln','mandeln',24)],
  ex=[], exnut=[],
  intro='Weiße Kokoskugeln mit einer ganzen Mandel im Herzen, die feine Praline zum Selbermachen und ganz ohne Backen. Mit Skyr statt Sahnecreme: {k} kcal pro Kugel statt 62 für eine Kokospraline aus der Packung!',
  schritte=['Skyr, 60 g Kokosraspeln, gemahlene Mandeln und Puder-Erythrit zu einer formbaren Masse verkneten und 30 Minuten kühlen.',
            'Mit feuchten Händen 20 Kugeln formen, in jede eine ganze Mandel drücken und wieder rund rollen.',
            'In den restlichen Kokosraspeln wälzen und mindestens 1 Stunde kühlen. Im Kühlschrank halten sie 3 Tage.'],
  frage='Pralinen: lieber Kokos oder Schoko?', tags='#kokoskugeln #pralinen #ohnebacken #weihnachten #fitmitkev',
  prompt=PLATE+"with round white coconut balls, each about 3 cm, completely rolled in fine white desiccated coconut flakes, piled up, seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, one ball in front cut in half showing a creamy white coconut filling with one whole blanched almond in the center."+P_END),
 ErdnussPlaetzchen=dict(key='ErdnussPlaetzchen', suess=True, hook='Nur 5 Zutaten:', titel=['ERDNUSS-','PLÄTZCHEN'], portion='pro Plätzchen', anzahl=24, vs=110,
  zutaten=[Z('150 g','Erdnussmus (100 % Erdnüsse)','erdnussmus','erdnussmus',150), Z('1 Stück','Ei','ei','ei',st=1), Z('50 g','Erythrit','erythrit','erythrit',50),
           Z('50 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',50), Z('20 g','Schokodrops','zartbitter_schokodrops','schokodrops',20)],
  ex=['½ TL Backpulver','Prise Salz'], exnut=[],
  intro='Erdnuss-Plätzchen aus nur 5 Zutaten, ohne Mehl und ohne Butter: außen knusprig, innen weich, mit Haferflocken und Schokotupfen. {k} kcal pro Plätzchen statt 110 für einen Erdnuss-Cookie vom Bäcker!',
  schritte=['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen. Erdnussmus, Ei und Erythrit glatt rühren, Haferflocken, Backpulver und Salz unterrühren.',
            'Mit einem Teelöffel 24 Häufchen auf ein Blech mit Backpapier setzen, mit einer Gabel kreuzweise flach drücken und die Schokodrops leicht eindrücken.',
            '9–11 Minuten backen und auf dem Blech abkühlen lassen, erst dann werden sie fest.'],
  frage='Erdnussbutter: Liebe oder Hass?', tags='#erdnussplätzchen #plätzchen #weihnachtsbäckerei #fitmitkev',
  prompt=PLATE+"with round golden brown peanut butter cookies, each about 5 cm, with a criss-cross fork pattern on top and a few small dark chocolate drops pressed in, piled up, seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, one cookie in front broken in half showing a soft oaty inside."+P_END),
 # ---------------- 20:15 BUCH-REZEPT (Festtagsküche, Buchfoto) ----------------
 CremeBruleeBuch=dict(key='CremeBruleeBuch', suess=True, hook='1 von 37 aus meinem Buch:', titel=['CRÈME BRÛLÉE','OHNE SAHNE'], portion='pro Förmchen', anzahl=4, vs=420,
  zutaten=[Z('300 ml','Milch (1,5 %)','milch','milch',300), Z('200 ml','Kochcreme (7 % Fett)','kochsahne','kochcreme7',200), Z('4 Stück','Eigelb','eigelb','eigelb',st=4),
           Z('40 g','Erythrit','erythrit','erythrit',40), Z('1 Stück','Vanilleschote','vanilleextrakt','vanille',0), Z('4 TL','Zucker (nur für die Kruste)','zucker','zucker',16)],
  ex=['heißes Wasser für das Wasserbad'], exnut=[],
  intro='Crème brûlée wie im Restaurant: unten cremige Vanille, oben eine knackige Karamellkruste, die beim Löffeln bricht. Ohne Sahne, mit Milch und Kochcreme: {k} kcal pro Förmchen statt 420 im Restaurant!',
  schritte=['Milch und Kochcreme mit dem Mark und der ausgekratzten Vanilleschote erhitzen (nicht kochen), 10 Minuten ziehen lassen und die Schote entfernen.',
            'Eigelb mit Erythrit verrühren (nicht schaumig schlagen) und die warme Milch langsam unterrühren.',
            'In 4 Förmchen füllen, in eine Auflaufform stellen und diese zur Hälfte mit heißem Wasser füllen. Bei 150 °C Ober-/Unterhitze 40–45 Minuten stocken lassen und mindestens 3 Stunden kalt stellen.',
            'Vor dem Servieren je 1 TL Zucker dünn darauf verteilen und mit einem Flambierbrenner (oder unter dem heißen Grill) karamellisieren.'],
  frage='Crème brûlée: Hast du dich schon mal rangetraut?', tags='#cremebrulee #dessert #weihnachtsessen #rezeptbuch #fitmitkev',
  prompt=''),
)
for _k,_r in NEU.items(): _r['kurz']=['–','–','–']
R=list(NEU.values())

def _rep(mod,key,hook,prompt):
    import importlib.util
    sp=importlib.util.spec_from_file_location(f'{mod}_data',f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'); m=importlib.util.module_from_spec(sp)
    sys.path.insert(0,f'/home/claude/fitmitkev-bilder/tools/{mod}'); sp.loader.exec_module(m)
    r=dict([x for x in m.R if x['key']==key][0]); r['hook']=hook; r['prompt']=prompt; r['rep']=mod; r.setdefault('kurz',['–','–','–'])
    return r
REP={
 'BrownieKaesekuchen':_rep('g96','BrownieKaesekuchen','Zwei Kuchen in einem:',
   "A round brownie cheesecake "+BOARD+"a creamy pale cheesecake top with dark chocolate swirls, one slice cut out and lying on a small white plate in front clearly showing a dark fudgy chocolate brownie base and a thick creamy pale cheesecake layer from the side."+P_END),
 'ZimtstreuselSkyr':_rep('g97','ZimtstreuselSkyr','Euer Liebling:',
   "A round cheesecake about 5 cm tall "+BOARD+"the top completely covered with coarse golden brown cinnamon crumble streusel, one slice cut out and lying on a small white plate in front showing the creamy white filling, a thin crumb base and the thick streusel layer from the side, two cinnamon sticks beside the board."+P_END),
 'SchwarzwaelderSkyr':_rep('g97','SchwarzwaelderSkyr','Wie aus der Konditorei:',
   "A round Black Forest cheesecake "+BOARD+"a smooth white cream top with dark chocolate shavings and glossy dark red sour cherries, one slice cut out and lying on a small white plate in front showing the layers from the side: a dark chocolate base, dark red sour cherries and a thick white creamy layer."+P_END),
 'KaeseSahne':_rep('g93','KaeseSahne','Wie vom Konditor:',
   "A tall round German Käsesahnetorte (cheese cream cake) "+BOARD+"a thin pale golden sponge layer on top dusted with fine white powdered sugar, one slice cut out and lying on a small white plate in front clearly showing from the side a thin sponge base, a thick layer of firm white quark cream with small orange mandarin segments inside and the thin sponge top, a few mandarin segments beside the board."+P_END),
 'Windbeutel':_rep('g93','Windbeutel','Wie vom Bäcker:',
   PLATE+"with six golden brown choux pastry cream puffs (German Windbeutel), seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, each cut in half horizontally and filled with thick white cream and dark red sour cherries, the golden lids placed on top and dusted with fine white powdered sugar, one cream puff in front clearly showing the white cream and cherry filling."+P_END),
 'ZitronenBowl':_rep('g96','ZitronenBowl','Nur für dich:',
   BOWL+"a golden yellow fluffy lemon sponge cake inside covered with a thick white lemon icing glaze and a little fine yellow lemon zest, one front corner spooned out showing a soft yellow crumb, exactly one plain teaspoon in the dish, half a lemon beside the dish."+P_END),
 'NusseckenBowl':_rep('g97','NusseckenBowl','Nur für dich:',
   BOWL+"a soft golden oat cake base inside topped with a thick crunchy golden baked layer of chopped hazelnuts and almond flakes, drizzled with dark chocolate, one front corner spooned out showing the soft base and the nut layer, exactly one plain teaspoon in the dish, a few hazelnuts beside the dish."+P_END),
 'KoenigsbergerKlopse':_rep('g89','KoenigsbergerKlopse','Omas Klassiker in leicht:',
   "A white deep plate with three tender pale boiled meatballs (German Königsberger Klopse, not browned) in a creamy white sauce with small green capers and a little chopped parsley, next to boiled peeled yellow potatoes, seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, one meatball in front cut in half showing a juicy tender inside."+P_END),
 'Kaesespaetzle':_rep('g97','Kaesespaetzle','Wie auf der Hütte:',
   "A black cast iron pan with German Käsespätzle: small soft irregular egg noodles in melted stretchy golden cheese, topped with golden brown crispy roasted onion rings and chopped green chives, seen from above at a 45 degree angle, the whole pan with handle fully visible with empty table space left and right of it, a portion lifted on a wooden spatula with long cheese strings."+P_END),
 'Langos':_rep('g91','Langos','Wie vom Weihnachtsmarkt:',
   PLATE+"with a round golden brown crispy Hungarian langos flatbread with puffy bubbly edges, spread with a thin layer of white garlic cream and generously topped with grated golden cheese, seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, one piece torn off in front showing a soft fluffy inside."+P_END),
 'Pastitsio':_rep('g92','Pastitsio','Wie in Griechenland:',
   "A rectangular white ceramic baking dish of Greek pastitsio seen from above at a 45 degree angle, both handles fully visible with empty table space left and right of it, a thick golden brown baked bechamel top with browned cheese, one square portion lifted out onto a white plate in front clearly showing the layers from the side: tube pasta at the bottom, a rich minced beef tomato sauce and a thick creamy white bechamel layer on top."+P_END),
}
ALLE={**NEU,**REP}

if __name__=='__main__':
    for r in R:
        k,p,c,f=macros4(r); assert r['vs']>k and len(r['zutaten'])<=8 and k<=500, (r['key'],k,r['vs'])
        txt=r['intro']+' '.join(r['schritte'])+r['frage']+r['tags']
        for w in ('abnehm','esn ','melly','gta','miracel','ohne zucker','#gesundbacken'): assert w not in txt.lower(), (r['key'],w)
        for z in r['zutaten']: assert os.path.exists(f"/home/claude/fitmitkev-bilder/tools/tiles_orig/{z['tile']}.png"), (r['key'],z['tile'])
        print(f"{r['key']:20s} {k:4d} kcal {p:3d}P {c:3d}K {f:2d}F {r['portion']} × {r['anzahl']} vs {r['vs']} | {r['hook']} {' '.join(r['titel'])}")
    for k,r in REP.items(): print('REP',k,r['hook'],macros4(r)[0], r.get('vs'), r['titel'])
    print('ok', len(R), len(REP))
